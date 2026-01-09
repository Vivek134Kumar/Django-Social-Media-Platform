from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Post, Comment

User = get_user_model()

class PostModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.post = Post.objects.create(author=self.user, content='Test Content')

    def test_post_creation(self):
        self.assertEqual(self.post.content, 'Test Content')
        self.assertEqual(self.post.author.username, 'testuser')

    def test_absolute_url(self):
        self.assertEqual(self.post.get_absolute_url(), f'/post/{self.post.pk}/')

    def test_comment_creation(self):
        comment = Comment.objects.create(post=self.post, author=self.user, content='Nice post')
        self.assertEqual(comment.post, self.post)
        self.assertEqual(comment.content, 'Nice post')

    def test_like_functionality(self):
        self.post.likes.add(self.user)
        self.assertEqual(self.post.likes.count(), 1)
        self.post.likes.remove(self.user)
        self.assertEqual(self.post.likes.count(), 0)

class PostViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.client.login(username='testuser', password='password123')
        self.post = Post.objects.create(author=self.user, content='View Test Post')

    def test_post_list_view(self):
        response = self.client.get(reverse('post-home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'View Test Post')

    def test_post_detail_view(self):
        response = self.client.get(reverse('post-detail', kwargs={'pk': self.post.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'View Test Post')

    def test_post_create_view(self):
        response = self.client.post(reverse('post-create'), {
            'content': 'New Post Create'
        })
        self.assertEqual(response.status_code, 302) # Redirects after success
        self.assertTrue(Post.objects.filter(content='New Post Create').exists())

    def test_post_update_view(self):
        response = self.client.post(reverse('post-update', kwargs={'pk': self.post.pk}), {
            'content': 'Updated Content'
        })
        self.assertEqual(response.status_code, 302)
        self.post.refresh_from_db()
        self.assertEqual(self.post.content, 'Updated Content')

    def test_post_delete_view(self):
        response = self.client.post(reverse('post-delete', kwargs={'pk': self.post.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())

    def test_like_other_user_post(self):
        # Create another user
        other_user = User.objects.create_user(username='otheruser', password='password123')
        # Create a post by other user
        other_post = Post.objects.create(author=other_user, content='Other User Post')
        
        # Like the post (simulate clicking the link)
        # Note: HTTP_REFERER is not set, so it should redirect to 'post-home' or safe backup
        response = self.client.get(reverse('like-post', kwargs={'pk': other_post.pk}), follow=True)
        
        # Check if we were redirected successfully and no errors
        self.assertEqual(response.status_code, 200) 
        
        # Verify like count
        self.assertEqual(other_post.likes.count(), 1)
        self.assertTrue(other_post.likes.filter(pk=self.user.pk).exists())
        
        # Unlike the post
        response = self.client.get(reverse('like-post', kwargs={'pk': other_post.pk}), follow=True)
        self.assertEqual(other_post.likes.count(), 0)
