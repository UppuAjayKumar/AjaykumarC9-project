import os
import sys
import django

# Add the project directory to the path
sys.path.insert(0, 'd:/AjaykumarC9 project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_guide.settings')

# Setup Django
django.setup()

# Check schemes
from core.models import GovernmentScheme

print('=== Government Schemes Check ===')
print('Total schemes:', GovernmentScheme.objects.count())
print('Active schemes:', GovernmentScheme.objects.filter(is_active=True).count())
print('')
print('All schemes:')
for scheme in GovernmentScheme.objects.all():
    print(f'  - {scheme.name} (Category: {scheme.category}, Active: {scheme.is_active})')

