import os
import sys
import django

# Add the project directory to the path
sys.path.insert(0, 'd:/AjaykumarC9 project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_guide.settings')

# Setup Django
django.setup()

# Update PMKVY scheme with user's provided URL
from core.models import GovernmentScheme

print('=== Updating PMKVY Scheme URL ===')
print('')

pmkvy = GovernmentScheme.objects.filter(name__icontains='PMKVY').first()
if pmkvy:
    pmkvy.application_link = 'https://share.google/olWq5l7g8Ug5u5yNu'
    pmkvy.save()
    print(f'PMKVY Scheme updated to: {pmkvy.application_link}')
else:
    print('PMKVY Scheme not found!')

