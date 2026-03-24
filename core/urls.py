from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('api/login/', views.login_api, name='login_api'),
    path('api/register/', views.register_api, name='register_api'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('update-profile/', views.update_profile, name='update_profile'),
    
    # Main pages
    path('', views.home, name='home'),
    path('idea-validation/', views.idea_validation, name='idea_validation'),
    path('validate-idea/', views.validate_idea, name='validate_idea'),
    path('business-plan/', views.business_plan, name='business_plan'),
    path('generate-plan/', views.generate_plan, name='generate_plan'),
    path('mentors/', views.mentors, name='mentors'),
    path('investors/', views.investors, name='investors'),
    path('schemes/', views.schemes, name='schemes'),
    path('book-mentor/', views.book_mentor, name='book_mentor'),
    path('contact/', views.contact, name='contact'),
    path('api/update-booking/', views.update_booking, name='update_booking'),
    path('api/generate-meet-link/', views.generate_meet_link, name='generate_meet_link'),
]

