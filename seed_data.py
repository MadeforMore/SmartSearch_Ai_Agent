"""
Seed script to populate database with sample company data
Run this script to initialize your database with example companies
"""
from database import Database

# Sample company data
SAMPLE_COMPANIES = [
    {
        "company_name": "TechNova",
        "services_provided": ["Web Development", "AI Development", "Mobile Apps"],
        "rating": 4.8,
        "experience_years": 6,
        "description": "Innovative tech company specializing in cutting-edge web and AI solutions",
        "best_for": "Startup websites and AI integration",
        "location": "San Francisco, CA"
    },
    {
        "company_name": "WebCraft Studios",
        "services_provided": ["Web Development", "UI/UX Design", "E-commerce"],
        "rating": 4.9,
        "experience_years": 8,
        "description": "Premium web development agency focused on beautiful, functional websites",
        "best_for": "Enterprise web applications",
        "location": "New York, NY"
    },
    {
        "company_name": "AI Solutions Inc",
        "services_provided": ["AI Development", "Machine Learning", "Data Analytics"],
        "rating": 4.7,
        "experience_years": 10,
        "description": "Leading AI consultancy providing machine learning and data science solutions",
        "best_for": "AI-powered business solutions",
        "location": "Boston, MA"
    },
    {
        "company_name": "MobileFirst Dev",
        "services_provided": ["Mobile Apps", "iOS Development", "Android Development"],
        "rating": 4.6,
        "experience_years": 5,
        "description": "Mobile-first development company creating native and cross-platform apps",
        "best_for": "Mobile application development",
        "location": "Austin, TX"
    },
    {
        "company_name": "CloudTech Systems",
        "services_provided": ["Cloud Services", "DevOps", "Infrastructure"],
        "rating": 4.5,
        "experience_years": 12,
        "description": "Cloud infrastructure experts specializing in AWS, Azure, and GCP",
        "best_for": "Cloud migration and DevOps",
        "location": "Seattle, WA"
    },
    {
        "company_name": "DesignHub Agency",
        "services_provided": ["UI/UX Design", "Web Development", "Branding"],
        "rating": 4.8,
        "experience_years": 7,
        "description": "Creative agency combining stunning design with technical excellence",
        "best_for": "Design-focused web projects",
        "location": "Los Angeles, CA"
    },
    {
        "company_name": "DataDrive Analytics",
        "services_provided": ["Data Analytics", "Business Intelligence", "Machine Learning"],
        "rating": 4.4,
        "experience_years": 9,
        "description": "Data-driven insights company helping businesses make informed decisions",
        "best_for": "Business intelligence and analytics",
        "location": "Chicago, IL"
    },
    {
        "company_name": "SecureWeb Solutions",
        "services_provided": ["Web Development", "Cybersecurity", "Security Audits"],
        "rating": 4.7,
        "experience_years": 11,
        "description": "Security-first web development with comprehensive cybersecurity services",
        "best_for": "Secure web applications",
        "location": "Washington, DC"
    },
    {
        "company_name": "StartupLaunch",
        "services_provided": ["Web Development", "Mobile Apps", "MVP Development"],
        "rating": 4.5,
        "experience_years": 4,
        "description": "Fast-paced development team specializing in startup MVPs and rapid prototyping",
        "best_for": "Startup MVPs and prototypes",
        "location": "Denver, CO"
    },
    {
        "company_name": "Enterprise Solutions Group",
        "services_provided": ["Web Development", "Enterprise Software", "System Integration"],
        "rating": 4.6,
        "experience_years": 15,
        "description": "Enterprise-grade software solutions for large organizations",
        "best_for": "Large-scale enterprise systems",
        "location": "Atlanta, GA"
    },
    {
        "company_name": "EcommerceExperts",
        "services_provided": ["E-commerce", "Web Development", "Payment Integration"],
        "rating": 4.8,
        "experience_years": 6,
        "description": "E-commerce specialists building high-converting online stores",
        "best_for": "Online retail and e-commerce",
        "location": "Miami, FL"
    },
    {
        "company_name": "FullStack Innovators",
        "services_provided": ["Web Development", "Mobile Apps", "API Development"],
        "rating": 4.7,
        "experience_years": 7,
        "description": "Full-stack development team building end-to-end digital solutions",
        "best_for": "Full-stack web and mobile solutions",
        "location": "Portland, OR"
    },
    {
        "company_name": "AI Vision Labs",
        "services_provided": ["AI Development", "Computer Vision", "Deep Learning"],
        "rating": 4.9,
        "experience_years": 8,
        "description": "Cutting-edge AI research lab specializing in computer vision applications",
        "best_for": "Computer vision and image recognition",
        "location": "Palo Alto, CA"
    },
    {
        "company_name": "WebSpeed Optimizers",
        "services_provided": ["Web Development", "Performance Optimization", "SEO"],
        "rating": 4.5,
        "experience_years": 5,
        "description": "Performance-focused web development with emphasis on speed and SEO",
        "best_for": "High-performance websites",
        "location": "Phoenix, AZ"
    },
    {
        "company_name": "BlockChain Builders",
        "services_provided": ["Blockchain Development", "Smart Contracts", "Web3"],
        "rating": 4.6,
        "experience_years": 4,
        "description": "Blockchain development company building decentralized applications",
        "best_for": "Blockchain and Web3 projects",
        "location": "San Diego, CA"
    }
]


def seed_database():
    """Populate database with sample data"""
    print("Connecting to database...")
    db = Database()
    
    # Clear existing data (optional - comment out if you want to keep existing data)
    print("Clearing existing data...")
    db.clear_collection()
    
    # Insert sample companies
    print(f"Inserting {len(SAMPLE_COMPANIES)} sample companies...")
    success = db.insert_many_companies(SAMPLE_COMPANIES)
    
    if success:
        print("✓ Database seeded successfully!")
        print(f"✓ Added {len(SAMPLE_COMPANIES)} companies")
        
        # Verify
        companies = db.get_all_companies()
        print(f"✓ Verified: {len(companies)} companies in database")
    else:
        print("✗ Failed to seed database")
    
    db.close()


if __name__ == "__main__":
    seed_database()
