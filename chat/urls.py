from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_index, name='chat-index'),
    path('<int:room_id>/', views.chat_room, name='chat-room'),
    path('start/<str:username>/', views.start_chat, name='start-chat'),
]
