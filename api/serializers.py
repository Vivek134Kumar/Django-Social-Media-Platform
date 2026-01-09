from rest_framework import serializers
from django.contrib.auth import get_user_model
from posts.models import Post, Comment
from users.models import UserProfile

User = get_user_model()

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['profile_picture', 'bio']

class UserSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'profile']

class CommentSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Comment
        fields = ['id', 'post', 'author', 'content', 'date_posted']

class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')
    # comments = CommentSerializer(many=True, read_only=True) # Optional: include comments inline

    class Meta:
        model = Post
        fields = ['id', 'author', 'content', 'image', 'date_posted', 'count_likes']
