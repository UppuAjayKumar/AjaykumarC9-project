import os
import sys
import django

# Add the project directory to the path
sys.path.insert(0, 'd:/AjaykumarC9 project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_guide.settings')

# Setup Django
django.setup()

# Run check
from django.core.management import call_command
from io import StringIO

output = StringIO()
try:
    call_command('check', stdout=output)
    print("System check passed!")
    print(output.getvalue())
except Exception as e:
    print(f"System check found issues: {e}")
    print(output.getvalue())
