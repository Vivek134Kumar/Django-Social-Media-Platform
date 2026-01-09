from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib import messages
from .models import FriendRequest

User = get_user_model()

@login_required
def friend_list(request, username):
    p_user = get_object_or_404(User, username=username)
    # Access friends via the profile related_name or the simple M2M if it was on User.
    # We added it to UserProfile.
    # So it is p_user.profile.friends.all()
    friends = p_user.profile.friends.all()
    context = {
        'p_user': p_user,
        'friends': friends
    }
    return render(request, 'friends/friend_list.html', context)

@login_required
def friend_requests(request):
    # Incoming requests
    received_requests = FriendRequest.objects.filter(to_user=request.user)
    # Sent requests (optional, but good to show)
    sent_requests = FriendRequest.objects.filter(from_user=request.user)
    
    context = {
        'received_requests': received_requests,
        'sent_requests': sent_requests
    }
    return render(request, 'friends/friend_requests.html', context)

@login_required
def send_friend_request(request, username):
    to_user = get_object_or_404(User, username=username)
    if request.user == to_user:
        messages.warning(request, "You cannot send a friend request to yourself.")
        return redirect('profile', username=username)

    # Check if already friends
    if to_user in request.user.profile.friends.all():
         messages.info(request, "You are already friends.")
         return redirect('profile', username=username)

    # Check if request already sent
    friend_request, created = FriendRequest.objects.get_or_create(
        from_user=request.user,
        to_user=to_user
    )
    if created:
        messages.success(request, "Friend request sent!")
    else:
        messages.info(request, "Friend request was already sent.")
    
    return redirect('profile', username=username)

@login_required
def accept_friend_request(request, request_id):
    friend_request = get_object_or_404(FriendRequest, pk=request_id)
    if friend_request.to_user != request.user:
        messages.error(request, "You cannot accept this request.")
        return redirect('friend-requests')
    
    # Add to friends list (both ways)
    friend_request.to_user.profile.friends.add(friend_request.from_user)
    friend_request.from_user.profile.friends.add(friend_request.to_user)
    
    friend_request.delete()
    messages.success(request, f"You are now friends with {friend_request.from_user.username}")
    return redirect('friend-requests')

@login_required
def reject_friend_request(request, request_id):
    friend_request = get_object_or_404(FriendRequest, pk=request_id)
    if friend_request.to_user != request.user:
         messages.error(request, "You cannot reject this request.")
         return redirect('friend-requests')
         
    friend_request.delete()
    messages.info(request, "Friend request rejected.")
    return redirect('friend-requests')

@login_required
def cancel_friend_request(request, request_id):
    friend_request = get_object_or_404(FriendRequest, pk=request_id)
    if friend_request.from_user != request.user:
         messages.error(request, "You cannot cancel this request.")
    else:
        friend_request.delete()
        messages.info(request, "Friend request cancelled.")
    
    # Redirect back to the profile of the user we sent it to, or friend requests page
    # If we came from the profile page, we might want to go back there.
    # For now, let's go to friend requests or back to referrer
    return redirect(request.META.get('HTTP_REFERER', 'friend-requests'))

@login_required
def remove_friend(request, username):
    friend_to_remove = get_object_or_404(User, username=username)
    
    if friend_to_remove in request.user.profile.friends.all():
        request.user.profile.friends.remove(friend_to_remove)
        friend_to_remove.profile.friends.remove(request.user)
        messages.success(request, f"Removed {username} from friends.")
    else:
        messages.warning(request, "You are not friends with this user.")
        
    return redirect('profile', username=username)
