# Business Starter and Mentor Guidance System - Specification

## 1. Project Overview
- **Project Name**: Business Starter and Mentor Guidance System
- **Type**: Full-stack Web Application (Django + HTML/CSS/JS + MySQL)
- **Core Functionality**: A comprehensive platform that helps entrepreneurs validate business ideas, generate business plans, connect with mentors/investors, and discover government schemes
- **Target Users**: Aspiring entrepreneurs, startup founders, small business owners

## 2. Technology Stack
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Backend**: Python with Django 4.x
- **Database**: SQLite
- **Architecture**: MVC (Model-View-Controller)

## 3. UI/UX Specification

### Color Palette
- **Primary**: #1a1a2e (Deep Navy)
- **Secondary**: #16213e (Dark Blue)
- **Accent**: #e94560 (Coral Red)
- **Success**: #00d9a5 (Mint Green)
- **Warning**: #ffc107 (Amber)
- **Background**: #0f0f1a (Near Black)
- **Card Background**: #1f1f38 (Dark Purple)
- **Text Primary**: #ffffff
- **Text Secondary**: #a0a0b0

### Typography
- **Headings**: 'Poppins', sans-serif (weights: 600, 700)
- **Body**: 'Inter', sans-serif (weights: 400, 500)
- **Sizes**: H1: 3rem, H2: 2rem, H3: 1.5rem, Body: 1rem, Small: 0.875rem

### Layout Structure
- **Navigation**: Fixed top navbar with logo and menu links
- **Hero Section**: Full-width with animated background and CTA buttons
- **Features Grid**: 3-column responsive grid
- **Sections**: 
  1. Hero/Home
  2. AI Idea Validation
  3. Business Plan Generator
  4. Mentor Connection
  5. Investor Connection
  6. Government Schemes
  7. Contact

### Components
- **Buttons**: Rounded corners (8px), hover effects with scale and glow
- **Cards**: Dark gradient backgrounds, subtle shadows, hover lift effect
- **Forms**: Floating labels, validation states, smooth transitions
- **Modals**: Centered with backdrop blur
- **Animations**: Fade-in on scroll, smooth hover transitions

### Responsive Breakpoints
- **Mobile**: < 768px (single column)
- **Tablet**: 768px - 1024px (2 columns)
- **Desktop**: > 1024px (3-4 columns)

## 4. Functionality Specification

### 4.1 Home Page
- Animated hero section with tagline
- Quick access cards to all features
- Statistics counters (users served, mentors, investors, schemes)
- Testimonials carousel

### 4.2 AI Idea Validation
- Input form for business idea description
- Industry selection dropdown
- AI-powered analysis output:
  - Market potential score
  - Feasibility score
  - Risk assessment
  - Recommendations

### 4.3 Business Plan Generator
- Multi-step form wizard:
  - Step 1: Business Overview (name, description, industry)
  - Step 2: Target Market Analysis
  - Step 3: Products/Services Details
  - Step 4: Marketing Strategy
  - Step 5: Financial Projections
- Auto-generated business plan download (PDF)

### 4.4 Mentor Connection
- Searchable mentor directory
- Filter by expertise, industry, experience
- Mentor profile cards with:
  - Photo, name, designation
  - Company, expertise areas
  - Rating, sessions completed
  - Book Session button
- Mentor booking form

### 4.5 Investor Connection
- Investor directory with filters
- Investor profiles showing:
  - Investment focus areas
  - Portfolio companies
  - Investment range
  - Contact/Apply button

### 4.6 Government Schemes
- Searchable scheme database
- Filter by:
  - Category (Startup, Women, Rural, Tech)
  - Funding range
  - Eligibility
- Scheme details:
  - Name, provider
  - Benefits
  - Eligibility criteria
  - Application link

### 4.7 Contact/Support
- Contact form with validation
- FAQ section
- Support ticket system

## 5. Database Models (Django)

### UserProfile
- id, user (OneToOneField to User), user_type (entrepreneur/mentor/investor/admin), phone, address, bio, profile_image, is_verified, created_at, updated_at

### BusinessIdea
- id, user (ForeignKey to User), idea_description, industry, validation_score, market_potential, feasibility_score, risk_level, feedback, recommendations, created_at, updated_at

### Mentor
- id, name, photo, designation, company, expertise, experience_years, rating, sessions_completed, bio, is_available, linkedin_url, created_at

### Investor
- id, name, photo, company, investment_focus, investment_range_min, investment_range_max, portfolio, bio, website, created_at

### GovernmentScheme
- id, name, provider, category, benefits, eligibility, funding_range, application_link, documentation, is_active, created_at

### Booking
- id, user (ForeignKey to User), booking_type (mentor/investor), mentor (ForeignKey), investor (ForeignKey), date, time, status (pending/confirmed/completed/cancelled), notes, google_meet_link, meeting_id, meeting_host_link, created_at

### Contact
- id, name, email, subject, message, is_resolved, created_at

## 6. API Endpoints

### Authentication APIs
- `/api/login/` - POST: User login
- `/api/register/` - POST: User registration

### Core Functionality APIs
- `/validate-idea/` - POST: Submit idea for AI validation
- `/generate-plan/` - POST: Generate business plan
- `/book-mentor/` - POST: Book a mentor or investor session
- `/api/update-booking/` - POST: Update booking status (requires login)
- `/api/generate-meet-link/` - POST: Generate Google Meet link for booking (requires login)

### Data Retrieval APIs (via Views)
- `/mentors/` - GET: List mentors (with filters for expertise/industry)
- `/investors/` - GET: List investors (with filters for focus)
- `/schemes/` - GET: List government schemes (with filters for category)

## 7. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with coral accents is consistently applied
- [ ] All animations are smooth (60fps)
- [ ] Responsive design works on all breakpoints
- [ ] All interactive elements have hover states
- [ ] Forms have proper validation feedback

### Functional Checkpoints
- [ ] Navigation between all sections works
- [ ] AI idea validation returns mock analysis
- [ ] Business plan generator creates downloadable content
- [ ] Mentor/Investor search and filter works
- [ ] Government scheme search returns filtered results
- [ ] Contact form submits successfully

### Technical Checkpoints
- [ ] Django server starts without errors
- [ ] Database migrations run successfully
- [ ] All static files load correctly
- [ ] No console errors in browser
