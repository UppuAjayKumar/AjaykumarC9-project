from django.core.management.base import BaseCommand
from core.models import Mentor, Investor, GovernmentScheme


class Command(BaseCommand):
    help = 'Seeds the database with initial data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')
        
        # Create Mentors
        mentors_data = [
            {
                'name': 'Sarah Johnson',
                'designation': 'CEO & Founder',
                'company': 'TechStart Inc.',
                'expertise': 'Technology,Strategy,Leadership',
                'experience_years': 15,
                'rating': 4.9,
                'sessions_completed': 250,
                'bio': 'Experienced tech entrepreneur with 15+ years in building successful startups from idea to exit.',
                'is_available': True
            },
            {
                'name': 'Michael Chen',
                'designation': 'Venture Partner',
                'company': 'Capital Ventures',
                'expertise': 'Finance,Strategy,Operations',
                'experience_years': 12,
                'rating': 4.8,
                'sessions_completed': 180,
                'bio': 'Former investment banker with deep expertise in fundraising, financial modeling, and business scaling.',
                'is_available': True
            },
            {
                'name': 'Priya Patel',
                'designation': 'Marketing Director',
                'company': 'GrowthLabs',
                'expertise': 'Marketing,Digital Strategy,Branding',
                'experience_years': 10,
                'rating': 4.7,
                'sessions_completed': 320,
                'bio': 'Digital marketing expert specializing in growth hacking, user acquisition, and brand building for startups.',
                'is_available': True
            },
            {
                'name': 'David Williams',
                'designation': 'CTO',
                'company': 'CloudTech Solutions',
                'expertise': 'Technology,Product Development,AI',
                'experience_years': 18,
                'rating': 4.9,
                'sessions_completed': 150,
                'bio': 'Tech veteran with expertise in building scalable products and leading engineering teams.',
                'is_available': True
            },
            {
                'name': 'Emma Davis',
                'designation': 'HR Director',
                'company': 'PeopleFirst HR',
                'expertise': 'Leadership,HR,Culture Building',
                'experience_years': 14,
                'rating': 4.8,
                'sessions_completed': 200,
                'bio': 'HR expert specializing in building high-performing teams and organizational culture.',
                'is_available': True
            },
            {
                'name': 'Robert Kim',
                'designation': 'Operations Manager',
                'company': 'Efficiency Partners',
                'expertise': 'Operations,Supply Chain,Process Improvement',
                'experience_years': 16,
                'rating': 4.6,
                'sessions_completed': 120,
                'bio': 'Operations expert helping startups optimize their processes and scale efficiently.',
                'is_available': True
            }
        ]
        
        for mentor_data in mentors_data:
            Mentor.objects.get_or_create(
                name=mentor_data['name'],
                defaults=mentor_data
            )
        
        self.stdout.write(self.style.SUCCESS(f'Created {len(mentors_data)} mentors'))
        
        # Create Investors
        investors_data = [
            {
                'name': 'James Wilson',
                'company': 'Venture Capital Partners',
                'investment_focus': 'Technology,AI & ML,SaaS',
                'investment_range_min': 500,
                'investment_range_max': 5000,
                'portfolio': '50+ companies funded',
                'bio': 'Early-stage investor focusing on B2B SaaS, AI startups, and enterprise technology.'
            },
            {
                'name': 'Amanda Lee',
                'company': 'Greenfield Investments',
                'investment_focus': 'Sustainability,Healthcare,E-commerce',
                'investment_range_min': 250,
                'investment_range_max': 2000,
                'portfolio': '30+ companies funded',
                'bio': 'Passionate about sustainable businesses and impact investing.'
            },
            {
                'name': 'Robert Martinez',
                'company': 'Tech Angels Network',
                'investment_focus': 'FinTech,Blockchain,Cybersecurity',
                'investment_range_min': 100,
                'investment_range_max': 1000,
                'portfolio': '40+ companies funded',
                'bio': 'Former tech entrepreneur turned investor specializing in fintech and cybersecurity.'
            },
            {
                'name': 'Lisa Thompson',
                'company': 'Horizon Ventures',
                'investment_focus': 'Education,Healthcare,Consumer Tech',
                'investment_range_min': 300,
                'investment_range_max': 3000,
                'portfolio': '35+ companies funded',
                'bio': 'Focused on companies making positive impact in education and healthcare.'
            }
        ]
        
        for investor_data in investors_data:
            Investor.objects.get_or_create(
                name=investor_data['name'],
                defaults=investor_data
            )
        
        self.stdout.write(self.style.SUCCESS(f'Created {len(investors_data)} investors'))
        
        # Create Government Schemes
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
        
        self.stdout.write(self.style.SUCCESS(f'Created {len(schemes_data)} government schemes'))
        
        self.stdout.write(self.style.SUCCESS('Database seeding completed successfully!'))
