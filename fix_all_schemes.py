import os
import sys
import django

# Add the project directory to the path
sys.path.insert(0, 'd:/AjaykumarC9 project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_guide.settings')

# Setup Django
django.setup()

# Update schemes with correct working URLs
from core.models import GovernmentScheme

print('=== Updating Government Scheme Links ===')
print('')

# PMKVY - Pradhan Mantri Kaushal Vikas Yojana - Current official portal
pmkvy = GovernmentScheme.objects.filter(name__icontains='PMKVY').first()
if pmkvy:
    pmkvy.application_link = 'https://www.msde.gov.in/en/schemes-initiatives/pmkvy'
    pmkvy.save()
    print(f'PMKVY Scheme updated to: {pmkvy.application_link}')

# PMEGP - Prime Minister's Employment Generation Programme
pmegp = GovernmentScheme.objects.filter(name__icontains='PMEGP').first()
if pmegp:
    pmegp.application_link = 'https://www.kviconline.gov.in/'
    pmegp.save()
    print(f'PMEGP Scheme updated to: {pmegp.application_link}')

# Mahila Coir Yojana
coir = GovernmentScheme.objects.filter(name__icontains='Coir').first()
if coir:
    coir.application_link = 'https://coirboard.in/mahila-coir-yojana/'
    coir.save()
    print(f'Mahila Coir Yojana updated to: {coir.application_link}')

# Credit Guarantee Fund Scheme
cgfs = GovernmentScheme.objects.filter(name__icontains='Credit Guarantee').first()
if cgfs:
    cgfs.application_link = 'https://www.cgtMSE.in/'
    cgfs.save()
    print(f'Credit Guarantee Fund Scheme updated to: {cgfs.application_link}')

# MUDRA Bank Yojana
mudra = GovernmentScheme.objects.filter(name__icontains='MUDRA').first()
if mudra:
    mudra.application_link = 'https://www.mudra.org.in/'
    mudra.save()
    print(f'MUDRA Bank Yojana updated to: {mudra.application_link}')

print('')
print('=== All Schemes with Updated Links ===')
for scheme in GovernmentScheme.objects.all():
    print(f'{scheme.name}:')
    print(f'  {scheme.application_link}')
    print()

