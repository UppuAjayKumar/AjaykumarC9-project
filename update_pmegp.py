import os
import sys
import django

# Add the project directory to the path
sys.path.insert(0, 'd:/AjaykumarC9 project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_guide.settings')

# Setup Django
django.setup()

# Update PMEGP scheme with correct URL
from core.models import GovernmentScheme

print('=== Updating PMEGP Scheme URL ===')
print('')

pmegp = GovernmentScheme.objects.filter(name__icontains='PMEGP').first()
if pmegp:
    pmegp.application_link = 'https://sbi.bank.in/web/business/sme/sme-government-schemes/pmegp'
    pmegp.save()
    print(f'PMEGP Scheme updated to: {pmegp.application_link}')
else:
    print('PMEGP Scheme not found!')

print('')
print('=== All Schemes with Updated Links ===')
for scheme in GovernmentScheme.objects.all():
    print(f'{scheme.name}:')
    print(f'  {scheme.application_link}')
    print()

