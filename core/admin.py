from django.contrib import admin
from django.contrib.admin import AdminSite
from .models import Mentor, Investor, GovernmentScheme, BusinessIdea, Booking, Contact, UserProfile


class Idea2StartupAdminSite(AdminSite):
    site_header = "Idea2Startup Administration"
    site_title = "Idea2Startup Admin"
    index_title = "Manage Your Platform"


admin_site = Idea2StartupAdminSite(name='idea2startup_admin')

@admin.register(Mentor)
class MentorAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'designation', 'company', 'experience_years', 'rating', 'is_available']
    list_filter = ['is_available', 'expertise']
    search_fields = ['name', 'email', 'company', 'expertise']

@admin.register(Investor)
class InvestorAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'company', 'investment_focus']
    list_filter = ['investment_focus']
    search_fields = ['name', 'email', 'company', 'investment_focus']

@admin.register(GovernmentScheme)
class GovernmentSchemeAdmin(admin.ModelAdmin):
    list_display = ['name', 'provider', 'category', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['name', 'provider']
    list_editable = ['is_active']

@admin.register(BusinessIdea)
class BusinessIdeaAdmin(admin.ModelAdmin):
    list_display = ['idea_description', 'industry', 'validation_score', 'market_potential', 'created_at']
    list_filter = ['industry', 'created_at']
    search_fields = ['idea_description']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['mentor', 'date', 'time', 'status']
    list_filter = ['status', 'date']
    search_fields = ['mentor__name']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'email', 'message']
    readonly_fields = ['created_at']

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'user_type', 'phone', 'is_verified', 'created_at']
    list_filter = ['user_type', 'is_verified']
    search_fields = ['user__username', 'user__email', 'user_type']
