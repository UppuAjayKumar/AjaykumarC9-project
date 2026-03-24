import os
import sys
import django

# Add the project directory to the path
sys.path.insert(0, 'd:/AjaykumarC9 project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'business_guide.settings')

# Setup Django
django.setup()

# Add government schemes only
from core.models import GovernmentScheme

print('=== Adding Government Schemes ===')
print('')

schemes_data = [
    {
        'name': 'Startup India Seed Fund Scheme',
        'provider': 'Government of India',
        'category': 'startup',
        'benefits': 'Financial assistance upto Rs. 20 lakhs for proof of concept, prototype development, and market entry.',
        'eligibility': 'Registered startups with innovative business ideas, less than 2 years old.',
        'funding_range': 'Upto Rs. 20 Lakhs',
        'application_link': 'https://seedfund.startupindia.gov.in/',
        'is_active': True
    },
    {
        'name': 'PM Vishwakarma Scheme',
        'provider': 'Ministry of MSME',
        'category': 'msme',
        'benefits': 'Skill training, toolkit incentive, credit support, and marketing assistance for traditional artisans and craftspeople.',
        'eligibility': 'Traditional artisans and craftspeople including weavers, potters, carpenters, blacksmiths, tailors, etc.',
        'funding_range': 'Upto Rs. 15 Lakhs',
        'application_link': 'https://pmvishwakarma.gov.in/',
        'is_active': True
    },
    {
        'name': 'Credit Guarantee Fund Scheme',
        'provider': 'Ministry of MSME',
        'category': 'msme',
        'benefits': 'Credit guarantee cover for collateral-free loans upto Rs. 2 crores.',
        'eligibility': 'Micro, Small and Medium Enterprises without collateral security.',
        'funding_range': 'Upto Rs. 2 Crores',
        'application_link': 'https://www.cgtMSE.in/',
        'is_active': True
    },
    {
        'name': 'STPI Scheme for Tech Startups',
        'provider': 'STPI',
        'category': 'tech',
        'benefits': 'Infrastructure support, mentorship, and funding opportunities for tech startups.',
        'eligibility': 'Technology-driven startups registered with STPI.',
        'funding_range': 'Varies',
        'application_link': 'https://stpi.in',
        'is_active': True
    },
    {
        'name': 'PMEGP Scheme',
        'provider': 'Ministry of Rural Development',
        'category': 'rural',
        'benefits': 'Credit-linked subsidy for setting up new micro enterprises in rural areas.',
        'eligibility': 'Any entrepreneur above 18 years for setting up project in rural area.',
        'funding_range': 'Upto Rs. 25 Lakhs',
        'application_link': 'https://sbi.bank.in/web/business/sme/sme-government-schemes/pmegp',
        'is_active': True
    },
    {
        'name': 'PMKVY Scheme',
        'provider': 'Ministry of Skill Development',
        'category': 'skill',
        'benefits': 'Free skill training and certification for various trades with placement assistance.',
        'eligibility': 'Indian citizens with minimum education as per trade requirements.',
        'funding_range': 'Free Training',
        'application_link': 'https://www.msde.gov.in/en/schemes-initiatives/pmkvy',
        'is_active': True
    },
    {
        'name': 'MUDRA Bank Yojana',
        'provider': 'MUDRA Bank',
        'category': 'msme',
        'benefits': 'Loans upto Rs. 10 lakhs for small business and manufacturing units.',
        'eligibility': 'Any Indian citizen with business plan for non-farm sector.',
        'funding_range': 'Upto Rs. 10 Lakhs',
        'application_link': 'https://www.mudra.org.in/',
        'is_active': True
    },
    {
        'name': 'Atal Innovation Mission',
        'provider': 'NITI Aayog',
        'category': 'startup',
        'benefits': 'Mentorship, infrastructure, and funding support for startups and innovators.',
        'eligibility': 'Students, researchers, and early-stage startups.',
        'funding_range': 'Upto Rs. 50 Lakhs',
        'application_link': 'https://aim.gov.in',
        'is_active': True
    }
]

for scheme_data in schemes_data:
    GovernmentScheme.objects.get_or_create(
        name=scheme_data['name'],
        defaults=scheme_data
    )

print(f'Added {len(schemes_data)} Government Schemes')
print('')
print('Government Schemes are now available with working links!')

