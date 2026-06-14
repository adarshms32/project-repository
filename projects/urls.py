from django.urls import path
from . import views

urlpatterns = [
    # Your existing URLs (unchanged)
    path('', views.project_list, name='project_list'),
    path('add/', views.project_create, name='project_create'),
    path('starred/', views.starred_projects, name='starred_projects'),
    path('<int:id>/toggle-star/', views.toggle_star, name='toggle_star'),
    # ----------------------------------------------------
    path('<int:id>/', views.project_detail, name='project_detail'),
    path('<int:id>/edit/', views.project_update, name='project_update'),
    path('<int:id>/delete/', views.project_delete, name='project_delete'),
    
    # --- THIS IS THE NEW LINE YOU NEED ---
    path('my-projects/', views.my_contributions, name='my_contributions'),
]
