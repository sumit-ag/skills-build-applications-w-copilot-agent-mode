from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from octofit_tracker.models import UserProfile, Team, Activity, LeaderboardEntry
from datetime import datetime, timedelta
import random

class Command(BaseCommand):
    help = 'Populate the database with test data'

    def handle(self, *args, **options):
        # Create test users
        users_data = [
            {'username': 'alice', 'email': 'alice@octofit.com', 'first_name': 'Alice'},
            {'username': 'bob', 'email': 'bob@octofit.com', 'first_name': 'Bob'},
            {'username': 'charlie', 'email': 'charlie@octofit.com', 'first_name': 'Charlie'},
            {'username': 'diana', 'email': 'diana@octofit.com', 'first_name': 'Diana'},
        ]

        users = []
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': user_data['email'],
                    'first_name': user_data['first_name'],
                }
            )
            users.append(user)
            if created:
                self.stdout.write(f'Created user: {user.username}')

        # Create user profiles
        for user in users:
            UserProfile.objects.get_or_create(user=user)

        # Create teams
        teams_data = [
            {'name': 'Python Warriors', 'description': 'Team dedicated to Python fitness'},
            {'name': 'Code Crushers', 'description': 'Crushing code and fitness goals'},
        ]

        teams = []
        for team_data in teams_data:
            team, created = Team.objects.get_or_create(
                name=team_data['name'],
                defaults={
                    'description': team_data['description'],
                    'created_by': users[0],
                }
            )
            team.members.set(users[:2])
            teams.append(team)
            if created:
                self.stdout.write(f'Created team: {team.name}')

        # Create activities
        activity_types = ['Running', 'Cycling', 'Swimming', 'Gym', 'Yoga']
        for user in users:
            for i in range(5):
                activity_date = datetime.now() - timedelta(days=random.randint(1, 30))
                Activity.objects.get_or_create(
                    user=user,
                    activity_type=random.choice(activity_types),
                    duration_minutes=random.randint(30, 120),
                    calories_burned=random.randint(200, 800),
                    date=activity_date,
                )
        
        self.stdout.write(self.style.SUCCESS('Database populated successfully!'))