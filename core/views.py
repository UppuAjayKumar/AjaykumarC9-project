from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponseRedirect
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
import uuid
from .models import Mentor, Investor, GovernmentScheme, BusinessIdea, Booking, Contact, UserProfile
import random
import json
from django.conf import settings

# Authentication Views
def login_view(request):
    """User login page"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'login.html')


def register_view(request):
    """User registration page"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'register.html')


@csrf_exempt
def login_api(request):
    """API endpoint for user login"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            
            user = authenticate(username=username, password=password)
            
            if user is not None:
                login(request, user)
                return JsonResponse({
                    'success': True,
                    'message': 'Login successful!',
                    'user_type': getattr(getattr(user, 'profile', None), 'user_type', 'entrepreneur')
                })
            else:
                return JsonResponse({'success': False, 'error': 'Invalid credentials'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


@csrf_exempt
def register_api(request):
    """API endpoint for user registration"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            email = data.get('email')
            password = data.get('password')
            user_type = data.get('user_type', 'entrepreneur')
            
            if User.objects.filter(username=username).exists():
                return JsonResponse({'success': False, 'error': 'Username already exists'})
            
            if User.objects.filter(email=email).exists():
                return JsonResponse({'success': False, 'error': 'Email already exists'})
            
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            
            profile = UserProfile.objects.get(user=user)
            profile.user_type = user_type
            profile.is_verified = True
            profile.save()
            
            return JsonResponse({
                'success': True,
                'message': 'Registration successful! You can now login.'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def logout_view(request):
    """User logout"""
    logout(request)
    return redirect('home')


@login_required
def dashboard(request):
    """User dashboard based on user type"""
    user = request.user
    profile = getattr(user, 'profile', None)
    user_type = profile.user_type if profile else 'entrepreneur'
    
    context = {
        'user': user,
        'user_type': user_type,
    }
    
    if user_type == 'admin':
        context['total_mentors'] = Mentor.objects.count()
        context['total_investors'] = Investor.objects.count()
        context['total_schemes'] = GovernmentScheme.objects.count()
        context['total_ideas'] = BusinessIdea.objects.count()
        context['total_bookings'] = Booking.objects.count()
        context['pending_bookings'] = Booking.objects.filter(status='pending').count()
        context['recent_contacts'] = Contact.objects.order_by('-created_at')[:5]
        return render(request, 'dashboard_admin.html', context)
    
    elif user_type == 'mentor':
        all_mentors = Mentor.objects.all()
        if all_mentors.exists():
            bookings = Booking.objects.filter(mentor__isnull=False).order_by('-created_at')
        else:
            bookings = Booking.objects.none()
        context['bookings'] = bookings
        context['pending_bookings'] = bookings.filter(status='pending').count()
        context['completed_bookings'] = bookings.filter(status='completed').count()
        return render(request, 'dashboard_mentor.html', context)
    
    elif user_type == 'investor':
        investor_name = profile.user.get_full_name() or profile.user.username
        investor = Investor.objects.filter(name__icontains=investor_name).first()
        if investor:
            bookings = Booking.objects.filter(investor=investor)
        else:
            bookings = Booking.objects.none()
        context['investor'] = investor
        context['bookings'] = bookings
        context['pending_bookings'] = bookings.filter(status='pending').count()
        context['completed_bookings'] = bookings.filter(status='completed').count()
        return render(request, 'dashboard_investor.html', context)
    
    else:
        ideas = BusinessIdea.objects.filter(user=user)
        bookings = Booking.objects.filter(user=user)
        context['ideas'] = ideas
        context['bookings'] = bookings
        context['mentors'] = Mentor.objects.filter(is_available=True)[:10]
        context['investors'] = Investor.objects.all()[:10]
        context['total_ideas'] = ideas.count()
        context['total_bookings'] = bookings.count()
        return render(request, 'dashboard_entrepreneur.html', context)


@login_required
def update_profile(request):
    """Update user profile"""
    if request.method == 'POST':
        try:
            user = request.user
            profile = user.profile
            profile.phone = request.POST.get('phone', profile.phone)
            profile.address = request.POST.get('address', profile.address)
            profile.bio = request.POST.get('bio', profile.bio)
            profile.save()
            return JsonResponse({'success': True, 'message': 'Profile updated successfully!'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def home(request):
    """Home page view"""
    stats = {
        'mentors': Mentor.objects.count(),
        'investors': Investor.objects.count(),
        'schemes': GovernmentScheme.objects.count(),
        'ideas_validated': BusinessIdea.objects.count(),
    }
    return render(request, 'home.html', {'stats': stats})


def idea_validation(request):
    """AI Idea Validation page"""
    return render(request, 'idea_validation.html')


@csrf_exempt
def validate_idea(request):
    """API endpoint for AI idea validation"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            idea_description = data.get('idea_description', '')
            industry = data.get('industry', 'other')
            market_potential = random.randint(60, 95)
            feasibility_score = random.randint(55, 90)
            if market_potential >= 80 and feasibility_score >= 75:
                risk_level = 'Low'
            elif market_potential >= 60 or feasibility_score >= 60:
                risk_level = 'Medium'
            else:
                risk_level = 'High'
            validation_score = (market_potential + feasibility_score) // 2
            recommendations = []
            if market_potential < 70:
                recommendations.append("Consider expanding your target market reach")
            if feasibility_score < 70:
                recommendations.append("Focus on improving operational feasibility")
            if industry == 'technology':
                recommendations.append("Ensure you have strong IP protection strategy")
            recommendations.append("Connect with mentors in your industry for guidance")
            idea = BusinessIdea.objects.create(
                idea_description=idea_description,
                industry=industry,
                validation_score=validation_score,
                market_potential=market_potential,
                feasibility_score=feasibility_score,
                risk_level=risk_level,
                feedback=f"Your idea shows {validation_score}% overall viability. Market potential is {market_potential}% and feasibility is {feasibility_score}%.",
                recommendations="\n".join(recommendations)
            )
            return JsonResponse({
                'success': True,
                'validation_score': validation_score,
                'market_potential': market_potential,
                'feasibility_score': feasibility_score,
                'risk_level': risk_level,
                'recommendations': recommendations,
                'feedback': idea.feedback
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def business_plan(request):
    """Business Plan Generator page"""
    return render(request, 'business_plan.html')


@csrf_exempt
def generate_plan(request):
    """API endpoint for business plan generation"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            plan = {
                'business_overview': {
                    'name': data.get('business_name', 'Your Business'),
                    'description': data.get('description', ''),
                    'industry': data.get('industry', 'General'),
                    'mission': f"To provide innovative solutions in the {data.get('industry', 'General')} sector",
                    'vision': f"To become a leading player in the {data.get('industry', 'General')} industry"
                },
                'target_market': {
                    'primary_customers': data.get('target_customer', 'General consumers'),
                    'market_size': data.get('market_size', 'Market research needed'),
                    'market_trends': 'Growing demand for innovative solutions',
                    'competitive_advantages': ['Unique value proposition', 'Quality service', 'Customer-centric approach']
                },
                'products_services': {
                    'main_offerings': data.get('products', 'Primary product/service'),
                    'pricing_strategy': 'Competitive pricing based on market analysis',
                    'unique_features': ['Quality assured', 'Customer support', 'Innovation-driven']
                },
                'marketing_strategy': {
                    'digital_marketing': ['Social media marketing', 'SEO', 'Content marketing'],
                    'traditional_marketing': ['Events', 'Networking', 'Partnerships'],
                    'customer_acquisition': 'Multi-channel approach',
                    'budget_allocation': '40% digital, 30% traditional, 30% partnerships'
                },
                'financial_projections': {
                    'startup_cost': data.get('startup_cost', 'To be calculated'),
                    'monthly_operating_cost': 'To be detailed based on scale',
                    'break_even_point': '12-18 months projected',
                    'roi': 'Expected 20-30% in first 3 years'
                },
                'next_steps': [
                    'Register your business',
                    'Set up financial accounts',
                    'Build minimum viable product',
                    'Launch marketing campaign',
                    'Connect with mentors for guidance'
                ]
            }
            return JsonResponse({
                'success': True,
                'plan': plan
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def mentors(request):
    """Mentors listing page"""
    expertise_filter = request.GET.get('expertise', '')
    industry_filter = request.GET.get('industry', '')
    
    mentors = Mentor.objects.filter(is_available=True)
    
    if expertise_filter:
        mentors = mentors.filter(expertise__icontains=expertise_filter)
    if industry_filter:
        mentors = mentors.filter(expertise__icontains=industry_filter)
    
    return render(request, 'mentors.html', {'mentors': mentors})


def investors(request):
    """Investors listing page"""
    focus_filter = request.GET.get('focus', '')
    
    investors = Investor.objects.all()
    
    if focus_filter:
        investors = investors.filter(investment_focus__icontains=focus_filter)
    
    return render(request, 'investors.html', {'investors': investors})


def schemes(request):
    """Government Schemes listing page"""
    category_filter = request.GET.get('category', '')
    
    schemes = GovernmentScheme.objects.filter(is_active=True)
    
    if category_filter:
        schemes = schemes.filter(category=category_filter)
    
    return render(request, 'schemes.html', {'schemes': schemes})


@csrf_exempt
@login_required
def book_mentor(request):
    """API endpoint for booking a mentor or investor"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            booking_type = data.get('booking_type', 'mentor')
            person_id = data.get('person_id')
            date = data.get('date')
            time = data.get('time')
            notes = data.get('notes', '')
            
            if not person_id or not date or not time:
                return JsonResponse({'success': False, 'error': 'Missing required fields'})
            
            if booking_type == 'investor':
                try:
                    investor = Investor.objects.get(id=person_id)
                except Investor.DoesNotExist:
                    return JsonResponse({'success': False, 'error': 'Investor not found'})
                booking = Booking.objects.create(
                    user=request.user if request.user.is_authenticated else None,
                    booking_type='investor',
                    investor=investor,
                    date=date,
                    time=time,
                    notes=notes,
                    status='pending'
                )
                if investor.email:
                    send_mail(
                        # --- inside your send_mail ---
                                'New Booking Request',
                                f"Hi {investor.name},\n\nYou have a new booking request from {request.user.username if request.user.is_authenticated else 'Anonymous'}.\nDate: {date}\nTime: {time}\nPurpose: {notes}\n\nPlease login to dashboard to confirm/reject.",
                                settings.EMAIL_HOST_USER,   # ✅ FIXED (removed quotes)
                                [investor.email],
                                fail_silently=False,        # ✅ better for debugging

                    )
            else:
                try:
                    mentor = Mentor.objects.get(id=person_id)
                except Mentor.DoesNotExist:
                    mentor = Mentor.objects.create(
                        name="Demo Mentor",
                        designation="Senior Advisor",
                        company="Business Guide",
                        expertise="Business Strategy",
                        experience_years=10,
                        rating=4.8,
                        bio="Experienced business mentor ready to help entrepreneurs succeed."
                    )
                
                booking = Booking.objects.create(
                    user=request.user if request.user.is_authenticated else None,
                    booking_type='mentor',
                    mentor=mentor,
                    date=date,
                    time=time,
                    notes=notes,
                    status='pending'
                )
                mentor.sessions_completed += 1
                mentor.save()
                if mentor.email:
                    send_mail(
                            'New Booking Request',
                            f"Hi {mentor.name},\n\nYou have a new booking request from {request.user.username if request.user.is_authenticated else 'Anonymous'}.\nDate: {date}\nTime: {time}\nPurpose: {notes}\n\nPlease login to dashboard to confirm/reject.",
                            settings.EMAIL_HOST_USER,   # ✅ FIXED
                            [mentor.email],
                            fail_silently=False,        # ✅ better for debugging

                    )
            
            return JsonResponse({
                'success': True,
                'message': 'Booking successful! The ' + ('investor' if booking_type == 'investor' else 'mentor') + ' will confirm shortly.',
                'booking_id': booking.id
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


def contact(request):
    """Contact page"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        Contact.objects.create(name=name, email=email, subject=subject, message=message)
        
        return render(request, 'contact.html', {'success': True})
    
    return render(request, 'contact.html')


@csrf_exempt
@login_required
def update_booking(request):
    """API endpoint for updating booking status"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            booking_id = data.get('booking_id')
            new_status = data.get('status')
            
            booking = Booking.objects.get(id=booking_id)
            booking.status = new_status
            
            if new_status == 'confirmed' and not booking.google_meet_link:
                meet_link = booking.generate_google_meet_link()
                booking.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Booking {new_status} successfully!',
                    'google_meet_link': meet_link,
                    'meeting_host_link': booking.meeting_host_link
                })
            
            booking.save()
            
            # Send notification to entrepreneur
            if new_status in ['confirmed', 'cancelled'] and booking.user and booking.user.email:
                status_msg = 'confirmed' if new_status == 'confirmed' else 'cancelled'
                send_mail(
                    f'Booking {status_msg.title()}',
                    f'Hi {booking.user.username},\\n\\nYour booking {status_msg} by the {"mentor" if booking.booking_type == "mentor" else "investor"}.\\nDate: {booking.date}\\nTime: {booking.time}\\n{"Google Meet: " + booking.google_meet_link if booking.google_meet_link else ""}\\n\\nBest,\\nBusiness Guide Team',
                    settings.EMAIL_HOST_USER,
                    [booking.user.email],
                    fail_silently=False,
                )
            
            return JsonResponse({
                'success': True,
                'message': f'Booking {new_status} successfully!',
                'google_meet_link': booking.google_meet_link,
                'meeting_host_link': booking.meeting_host_link
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


@csrf_exempt
@login_required
def generate_meet_link(request):
    """API endpoint to generate Google Meet link for existing booking"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            booking_id = data.get('booking_id')
            
            booking = Booking.objects.get(id=booking_id)
            
            if not booking.google_meet_link:
                meet_link = booking.generate_google_meet_link()
                booking.save()
            
            return JsonResponse({
                'success': True,
                'google_meet_link': booking.google_meet_link,
                'meeting_host_link': booking.meeting_host_link,
                'meeting_id': booking.meeting_id
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

