from django.test import TestCase
from .models import User, Team, Activity, Leaderboard, Workout
from datetime import date

class UserModelTest(TestCase):
    def test_create_user(self):
        team = Team.objects.create(name='marvel', description='Marvel Team')
        user = User.objects.create(email='test@example.com', name='Test User', team=team)
        self.assertEqual(user.email, 'test@example.com')
        self.assertEqual(user.team.name, 'marvel')

class TeamModelTest(TestCase):
    def test_create_team(self):
        team = Team.objects.create(name='dc', description='DC Team')
        self.assertEqual(team.name, 'dc')

class ActivityModelTest(TestCase):
    def test_create_activity(self):
        team = Team.objects.create(name='marvel', description='Marvel Team')
        user = User.objects.create(email='test2@example.com', name='Test2 User', team=team)
        activity = Activity.objects.create(user=user, activity_type='run', duration=30, date=date(2024, 1, 1))
        self.assertEqual(activity.activity_type, 'run')

class LeaderboardModelTest(TestCase):
    def test_create_leaderboard(self):
        team = Team.objects.create(name='dc', description='DC Team')
        leaderboard = Leaderboard.objects.create(team=team, points=100)
        self.assertEqual(leaderboard.points, 100)

class WorkoutModelTest(TestCase):
    def test_create_workout(self):
        workout = Workout.objects.create(name='Pushups', description='Do pushups', difficulty='easy')
        self.assertEqual(workout.name, 'Pushups')
