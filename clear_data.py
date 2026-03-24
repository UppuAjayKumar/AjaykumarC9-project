import os
import sys
import django

# Add the project directory to the path
sys.path.insert(0, 'd:/AjaykumarC9 project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_guide.settings')

# Setup Django
django.setup()

# Clear all seeded data
from core.models import Mentor, Investor, GovernmentScheme, BusinessIdea, Booking, Contact

print('=== Clearing Demo/Seed Data ===')
print('')

# Clear all data
mentors_count = Mentor.objects.count()
investors_count = Investor.objects.count()
schemes_count = GovernmentScheme.objects.count()
ideas_count = BusinessIdea.objects.count()
bookings_count = Booking.objects.count()
contacts_count = Contact.objects.count()

Mentor.objects.all().delete()
Investor.objects.all().delete()
GovernmentScheme.objects.all().delete()
BusinessIdea.objects.all().delete()
Booking.objects.all().delete()
Contact.objects.all().delete()

print(f'Removed {mentors_count} Mentors')
print(f'Removed {investors_count} Investors')
print(f'Removed {schemes_count} Government Schemes')
print(f'Removed {ideas_count} Business Ideas')
print(f'Removed {bookings_count} Bookings')
print(f'Removed {contacts_count} Contacts')
print('')
print('All demo data has been cleared!')
print('The admin page will now show empty tables.')

