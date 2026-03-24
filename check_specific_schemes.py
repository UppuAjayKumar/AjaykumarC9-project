import os
import sys
import django

# Add the project directory to the path
sys.path.insert(0, 'd:/AjaykumarC9 project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_guide.settings')

# Setup Django
django.setup()

# Check specific schemes
from core.models import GovernmentScheme

print('=== PMEGP and PMKVY Scheme Details ===')
print('')

pmegp = GovernmentScheme.objects.filter(name__icontains='PMEGP').first()
if pmegp:
    print(f'PMEGP Scheme:')
    print(f'  Name: {pmegp.name}')
    print(f'  Provider: {pmegp.provider}')
    print(f'  Category: {pmegp.category}')
    print(f'  Benefits: {pmegp.benefits}')
    print(f'  Eligibility: {pmegp.eligibility}')
    print(f'  Funding Range: {pmegp.funding_range}')
    print(f'  Application Link: {pmegp.application_link}')
    print(f'  Is Active: {pmegp.is_active}')
else:
    print('PMEGP Scheme not found in database!')

print('')

pmkvy = GovernmentScheme.objects.filter(name__icontains='PMKVY').first()
if pmkvy:
    print(f'PMKVY Scheme:')
    print(f'  Name: {pmkvy.name}')
    print(f'  Provider: {pmkvy.provider}')
    print(f'  Category: {pmkvy.category}')
    print(f'  Benefits: {pmkvy.benefits}')
    print(f'  Eligibility: {pmkvy.eligibility}')
    print(f'  Funding Range: {pmkvy.funding_range}')
    print(f'  Application Link: {pmkvy.application_link}')
    print(f'  Is Active: {pmkvy.is_active}')
else:
    print('PMKVY Scheme not found in database!')

print('')
print('=== All Schemes with Application Links ===')
for scheme in GovernmentScheme.objects.all():
    print(f'{scheme.name}: {scheme.application_link}')

