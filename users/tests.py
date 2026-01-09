from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import UserProfile

User = get_user_model()

class UserSignalTest(TestCase):
    def test_profile_created_on_user_creation(self):
        """Test that a UserProfile is automatically created when a User is created."""
        user = User.objects.create_user(username='testuser', password='password123')
        self.assertTrue(hasattr(user, 'profile'))
        self.assertIsInstance(user.profile, UserProfile)
        self.assertEqual(user.profile.user, user)
        self.assertEqual(str(user.profile), 'testuser Profile')

    def test_default_profile_image(self):
        """Test that the default profile image is set."""
        user = User.objects.create_user(username='testimage', password='password123')
        self.assertEqual(user.profile.profile_picture.name, 'default.jpg')
