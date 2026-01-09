from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib.auth import get_user_model
from .models import ChatRoom

User = get_user_model()

@login_required
def chat_index(request):
    # List all rooms user is part of
    rooms = request.user.chat_rooms.all()
    context = {'rooms': rooms}
    return render(request, 'chat/index.html', context)

@login_required
def chat_room(request, room_id):
    room = get_object_or_404(ChatRoom, id=room_id)
    
    # Check if user is participant
    if request.user not in room.participants.all():
        # Ideally handle permission denied or auto-join if public
        return redirect('chat-index')
        
    messages = room.messages.all()
    context = {
        'room': room,
        'messages': messages
    }
    return render(request, 'chat/room.html', context)

@login_required
def start_chat(request, username):
    other_user = get_object_or_404(User, username=username)
    if other_user == request.user:
        return redirect('profile')

    # Check if a 1-on-1 room already exists
    # This logic is a bit complex with M2M. A simple way is to check rooms with exactly these 2 participants.
    
    # Simple approach: find rooms where user is participant, then filter where other_user is also participant
    # And count = 2
    my_rooms = request.user.chat_rooms.all()
    existing_room = None
    for room in my_rooms:
        if other_user in room.participants.all() and room.participants.count() == 2:
            existing_room = room
            break
            
    if existing_room:
        return redirect('chat-room', room_id=existing_room.id)
    
    # Create new room
    new_room = ChatRoom.objects.create()
    new_room.participants.add(request.user, other_user)
    new_room.name = f"Chat with {other_user.username}" # Optional name
    new_room.save()
    
    return redirect('chat-room', room_id=new_room.id)
