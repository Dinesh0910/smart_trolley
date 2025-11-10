from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_page, name='login'),
    path('register/', views.register_page, name='register'),
    path('home/', views.home_page, name='home'),

    # 🌟 New pages
    path('guide/', views.guide_choice, name='guide_choice'),
    path('guide/steps/', views.guide_steps, name='guide_steps'),
]
