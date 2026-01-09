from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm
from friends.models import FriendRequest

User = get_user_model()

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now login')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'users/register.html', {'form': form})

@login_required
def profile(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST,
                                   request.FILES,
                                   instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, f'Your account has been updated!')
            return redirect('profile')

    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }

    return render(request, 'users/profile.html', context)

@login_required
def search_users(request):
    if request.method == 'GET':
        query = request.GET.get('q')
        if query:
            results = User.objects.filter(username__icontains=query)
        else:
            results = []
        return render(request, 'users/search_results.html', {'results': results, 'query': query})
    return render(request, 'users/search_results.html', {})

@login_required
def public_profile(request, username):
    p_user = get_object_or_404(User, username=username)
    
    if p_user == request.user:
        return redirect('profile')

    friends = p_user.profile.friends.all()
    is_friend = request.user in friends
    
    sent_request = FriendRequest.objects.filter(from_user=request.user, to_user=p_user).first()
    received_request = FriendRequest.objects.filter(from_user=p_user, to_user=request.user).first()
    
    context = {
        'p_user': p_user,
        'friends': friends,
        'is_friend': is_friend,
        'sent_request': sent_request,
        'received_request': received_request,
    }
    return render(request, 'users/public_profile.html', context)
