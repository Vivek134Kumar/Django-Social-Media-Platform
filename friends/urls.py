from django.urls import path
from .views import (
    friend_list,
    friend_requests,
    send_friend_request,
    accept_friend_request,
    reject_friend_request,
    cancel_friend_request,
    remove_friend
)

urlpatterns = [
    path('list/<str:username>/', friend_list, name='friend-list'),
    path('requests/', friend_requests, name='friend-requests'),
    path('send/<str:username>/', send_friend_request, name='send-friend-request'),
    path('accept/<int:request_id>/', accept_friend_request, name='accept-friend-request'),
    path('reject/<int:request_id>/', reject_friend_request, name='reject-friend-request'),
    path('cancel/<int:request_id>/', cancel_friend_request, name='cancel-friend-request'),
    path('remove/<str:username>/', remove_friend, name='remove-friend'),
]
