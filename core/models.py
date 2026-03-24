from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import post_save


class UserProfile(models.Model):
    """Extended user profile for different user types"""
    USER_TYPE_CHOICES = [
        ('entrepreneur', 'Entrepreneur'),
        ('mentor', 'Mentor'),
        ('investor', 'Investor'),
        ('admin', 'Admin'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='entrepreneur')
    phone = models.CharField(max_length=20, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    profile_image = models.ImageField(upload_to='profiles/', null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    verification_token = models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.user_type}"


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()


class BusinessIdea(models.Model):
    """Model for storing business idea submissions"""
    INDUSTRY_CHOICES = [
        ('technology', 'Technology'),
        ('healthcare', 'Healthcare'),
        ('education', 'Education'),
        ('finance', 'Finance'),
        ('retail', 'Retail'),
        ('manufacturing', 'Manufacturing'),
        ('food', 'Food & Beverage'),
        ('real_estate', 'Real Estate'),
        ('entertainment', 'Entertainment'),
        ('other', 'Other'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    idea_description = models.TextField()
    industry = models.CharField(max_length=50, choices=INDUSTRY_CHOICES)
    validation_score = models.IntegerField(null=True, blank=True)
    market_potential = models.IntegerField(null=True, blank=True)
    feasibility_score = models.IntegerField(null=True, blank=True)
    risk_level = models.CharField(max_length=20, null=True, blank=True)
    feedback = models.TextField(null=True, blank=True)
    recommendations = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Business Idea - {self.industry} ({self.created_at.date()})"


class Mentor(models.Model):
    """Model for mentor profiles"""
    name = models.CharField(max_length=100)
    email = models.EmailField(null=True, blank=True)
    photo = models.ImageField(upload_to='mentors/', null=True, blank=True)
    designation = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    expertise = models.CharField(max_length=200)
    experience_years = models.IntegerField()
    rating = models.FloatField(default=0.0)
    sessions_completed = models.IntegerField(default=0)
    bio = models.TextField()
    is_available = models.BooleanField(default=True)
    linkedin_url = models.URLField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.designation} at {self.company}"


class Investor(models.Model):
    """Model for investor profiles"""
    name = models.CharField(max_length=100)
    email = models.EmailField(null=True, blank=True)
    photo = models.ImageField(upload_to='investors/', null=True, blank=True)
    company = models.CharField(max_length=100)
    investment_focus = models.CharField(max_length=200)
    investment_range_min = models.IntegerField(default=0)
    investment_range_max = models.IntegerField(default=0)
    portfolio = models.TextField()
    bio = models.TextField()
    website = models.URLField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.company}"


class GovernmentScheme(models.Model):
    """Model for government schemes"""
    CATEGORY_CHOICES = [
        ('startup', 'Startup'),
        ('women', 'Women Entrepreneurship'),
        ('rural', 'Rural Development'),
        ('tech', 'Technology'),
        ('msme', 'MSME'),
        ('agriculture', 'Agriculture'),
        ('skill', 'Skill Development'),
        ('health', 'Healthcare'),
    ]
    
    name = models.CharField(max_length=200)
    provider = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    benefits = models.TextField()
    eligibility = models.TextField()
    funding_range = models.CharField(max_length=100)
    application_link = models.URLField()
    documentation = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.provider}"


class Booking(models.Model):
    """Model for mentor/investor booking sessions"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    BOOKING_TYPE_CHOICES = [
        ('mentor', 'Mentor Session'),
        ('investor', 'Investor Meeting'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    booking_type = models.CharField(max_length=20, choices=BOOKING_TYPE_CHOICES, default='mentor')
    mentor = models.ForeignKey(Mentor, on_delete=models.CASCADE, null=True, blank=True)
    investor = models.ForeignKey(Investor, on_delete=models.CASCADE, null=True, blank=True)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(null=True, blank=True)
    
    # Google Meet Integration Fields
    google_meet_link = models.URLField(null=True, blank=True)
    meeting_id = models.CharField(max_length=50, null=True, blank=True)
    meeting_host_link = models.URLField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        person = self.mentor.name if self.mentor else (self.investor.name if self.investor else 'Unknown')
        return f"Booking - {person} on {self.date}"
    
    def generate_google_meet_link(self):
        """Generate Google Meet link for the booking"""
        import uuid
        # Generate unique meeting code (similar to Google's format)
        meeting_code = uuid.uuid4().hex[:3] + '-' + uuid.uuid4().hex[:4] + '-' + uuid.uuid4().hex[:3]
        self.meeting_id = meeting_code
        self.google_meet_link = f"https://meet.google.com/{meeting_code}"
        self.meeting_host_link = f"https://meet.google.com/{meeting_code}?authuser=0"
        return self.google_meet_link


class Contact(models.Model):
    """Model for contact form submissions"""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Contact - {self.name} - {self.subject}"

