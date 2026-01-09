from django.db import models
from django.conf import settings
from django.utils import timezone

class ChatRoom(models.Model):
    # For now, let's implement 1-on-1 private chats.
    # A simple way is to having a room with participants.
    
    participants = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='chat_rooms')
    name = models.CharField(max_length=255, blank=True, null=True) # Optional, can be auto-generated or used for group chats
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"ChatRoom {self.id}"

class Message(models.Model):
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='sent_messages')
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        return f"{self.sender} in {self.room}: {self.content[:20]}"
