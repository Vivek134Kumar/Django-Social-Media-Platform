from django.db.models.signals import post_save, m2m_changed
from django.dispatch import receiver
from django.conf import settings
from .models import Notification
from posts.models import Post, Comment
from friends.models import FriendRequest
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

# Notify on Comment
@receiver(post_save, sender=Comment)
def comment_notification(sender, instance, created, **kwargs):
    if created:
        # Avoid notification if commenting on own post
        if instance.author != instance.post.author:
            Notification.objects.create(
                sender=instance.author,
                receiver=instance.post.author,
                notification_type='comment',
                post=instance.post,
                text_preview=f'commented on your post: {instance.content[:30]}...'
            )
            
            # Send Real-time notification
            try:
                channel_layer = get_channel_layer()
                async_to_sync(channel_layer.group_send)(
                    f'notifications_{instance.post.author.id}',
                    {
                        'type': 'send_notification',
                        'message': f'{instance.author.username} commented on your post'
                    }
                )
            except Exception as e:
                print(f"Failed to send comment notification: {e}")

# Notify on Friend Request
@receiver(post_save, sender=FriendRequest)
def friend_request_notification(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            sender=instance.from_user,
            receiver=instance.to_user,
            notification_type='friend_request',
            text_preview='sent you a friend request'
        )
        
        # Send Real-time notification
        try:
            channel_layer = get_channel_layer()
            async_to_sync(channel_layer.group_send)(
                f'notifications_{instance.to_user.id}',
                {
                    'type': 'send_notification',
                    'message': f'{instance.from_user.username} sent you a friend request'
                }
            )
        except Exception as e:
            print(f"Failed to send friend request notification: {e}")

# Notify on Like (using m2m_changed)
@receiver(m2m_changed, sender=Post.likes.through)
def like_notification(sender, instance, action, pk_set, **kwargs):
    # instance is the Post object
    # pk_set is the set of user IDs that were added/removed
    if action == 'post_add':
        for user_id in pk_set:
            # We need the user instance who liked the post. pk_set has IDs.
            from django.contrib.auth import get_user_model
            User = get_user_model()
            try:
                liker = User.objects.get(pk=user_id)
            except User.DoesNotExist:
                continue
            
            if liker != instance.author:
                Notification.objects.create(
                    sender=liker,
                    receiver=instance.author,
                    notification_type='like',
                    post=instance,
                    text_preview='liked your post'
                )

                # Send Real-time notification
                try:
                    channel_layer = get_channel_layer()
                    async_to_sync(channel_layer.group_send)(
                        f'notifications_{instance.author.id}',
                        {
                            'type': 'send_notification',
                            'message': f'{liker.username} liked your post'
                        }
                    )
                except Exception as e:
                    print(f"Failed to send real-time notification: {e}")
