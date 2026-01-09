from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Notification

@login_required
def notification_list(request):
    notifications = Notification.objects.filter(receiver=request.user).order_by('-date')
    
    # Mark all as seen when visiting the page (simple approach)
    # Or we can mark them as seen individually. Let's mark all as seen for now.
    unseen = notifications.filter(is_seen=False)
    unseen.update(is_seen=True)
    
    context = {
        'notifications': notifications
    }
    return render(request, 'notifications/notification_list.html', context)
