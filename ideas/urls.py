from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('create/', views.create_idea, name='create_idea'),
    path('update/<int:idea_id>/', views.update_idea, name='update_idea'),
    path('delete/<int:idea_id>/', views.delete_idea, name='delete_idea'),
]
