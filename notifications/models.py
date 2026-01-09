from django.db import models
from django.conf import settings
from django.utils import timezone

class Notification(models.Model):
    NOTIFICATION_TYPES = (
        ('like', 'Like'),
        ('comment', 'Comment'),
        ('friend_request', 'Friend Request'),
        ('accept_friend_request', 'Accept Friend Request'),
    )

    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='sent_notifications')
    receiver = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=30, choices=NOTIFICATION_TYPES)
    text_preview = models.CharField(max_length=90, blank=True)
    date = models.DateTimeField(default=timezone.now)
    is_seen = models.BooleanField(default=False)
    
    # Optional filtering/linking fields
    post = models.ForeignKey('posts.Post', on_delete=models.CASCADE, null=True, blank=True)
    
    def __str__(self):
        return f'{self.sender} -> {self.receiver} : {self.notification_type}'

    class Meta:
        ordering = ['-date']
