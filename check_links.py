import os
import sys
import django
import urllib.request
import urllib.error

# Add the project directory to the path
sys.path.insert(0, 'd:/AjaykumarC9 project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_guide.settings')

# Setup Django
django.setup()

# Check specific schemes
from core.models import GovernmentScheme

print('=== Checking Application Links ===')
print('')

# PMEGP
pmegp = GovernmentScheme.objects.filter(name__icontains='PMEGP').first()
if pmegp:
    print(f'PMEGP Scheme Link: {pmegp.application_link}')
    try:
        response = urllib.request.urlopen(pmegp.application_link, timeout=10)
        print(f'  Status: {response.status} - OK')
    except urllib.error.HTTPError as e:
        print(f'  Status: HTTP Error {e.code}')
    except urllib.error.URLError as e:
        print(f'  Status: URL Error - {e.reason}')
    except Exception as e:
        print(f'  Status: Error - {str(e)}')

print('')

# PMKVY
pmkvy = GovernmentScheme.objects.filter(name__icontains='PMKVY').first()
if pmkvy:
    print(f'PMKVY Scheme Link: {pmkvy.application_link}')
    try:
        response = urllib.request.urlopen(pmkvy.application_link, timeout=10)
        print(f'  Status: {response.status} - OK')
    except urllib.error.HTTPError as e:
        print(f'  Status: HTTP Error {e.code}')
    except urllib.error.URLError as e:
        print(f'  Status: URL Error - {e.reason}')
    except Exception as e:
        print(f'  Status: Error - {str(e)}')

print('')
print('=== Checking All Scheme Links ===')
for scheme in GovernmentScheme.objects.all():
    print(f'{scheme.name}: ', end='')
    try:
        response = urllib.request.urlopen(scheme.application_link, timeout=5)
        print(f'OK ({response.status})')
    except urllib.error.HTTPError as e:
        print(f'HTTP Error {e.code}')
    except urllib.error.URLError as e:
        print(f'URL Error')
    except Exception as e:
        print(f'Error')

