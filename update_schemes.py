import os
import sys
import django

# Add the project directory to the path
sys.path.insert(0, 'd:/AjaykumarC9 project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_guide.settings')

# Setup Django
django.setup()

# Update schemes
from core.models import GovernmentScheme

print('=== Updating PMEGP and PMKVY Scheme Links ===')
print('')

# Update PMEGP
pmegp = GovernmentScheme.objects.filter(name__icontains='PMEGP').first()
if pmegp:
    pmegp.application_link = 'https://www.kviconline.gov.in/pmegp/'
    pmegp.save()
    print(f'PMEGP Scheme updated to: {pmegp.application_link}')
else:
    print('PMEGP Scheme not found!')

print('')

# Update PMKVY
pmkvy = GovernmentScheme.objects.filter(name__icontains='PMKVY').first()
if pmkvy:
    pmkvy.application_link = 'https://www.pmkvyofficial.org/'
    pmkvy.save()
    print(f'PMKVY Scheme updated to: {pmkvy.application_link}')
else:
    print('PMKVY Scheme not found!')

print('')
print('=== All Schemes with Updated Links ===')
for scheme in GovernmentScheme.objects.all():
    print(f'{scheme.name}: {scheme.application_link}')

