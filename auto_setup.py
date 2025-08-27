"""
Auto-setup script for zero-configuration deployment
This module handles automatic initialization of the application
"""

import os
import json
import logging
from models import User, Agency, Translation, Plan
from app import db
from utils import create_directories

def initialize_application():
    """Initialize application with default data"""
    logger = logging.getLogger(__name__)
    logger.info("Starting application auto-setup...")
    
    try:
        # Create required directories
        create_directories()
        
        # Create database tables
        db.create_all()
        logger.info("Database tables created")
        
        # Create default admin user if none exists
        create_default_admin()
        
        # Create default plans if none exist
        create_default_plans()
        
        # Create sample agencies if none exist
        create_sample_agencies()
        
        # Initialize translations if none exist
        initialize_translations()
        
        logger.info("Application auto-setup completed successfully")
        
    except Exception as e:
        logger.error(f"Error during auto-setup: {e}")
        raise

def create_default_admin():
    """Create default admin user"""
    logger = logging.getLogger(__name__)
    
    # Check if admin user already exists
    admin_user = User.query.filter_by(username='admin').first()
    
    if not admin_user:
        admin_user = User()
        admin_user.username = 'admin'
        admin_user.email = 'admin@marseilleimmobilier.com'
        admin_user.set_password('ChangeMe123!')
        
        db.session.add(admin_user)
        db.session.commit()
        
        logger.info("Default admin user created (admin/ChangeMe123!)")
    else:
        logger.info("Admin user already exists")

def create_default_plans():
    """Create default subscription plans if none exist"""
    logger = logging.getLogger(__name__)
    
    # Check if plans already exist
    plan_count = Plan.query.count()
    
    if plan_count == 0:
        default_plans = [
            {
                'name': 'Basique',
                'price': 9.0,
                'billing_period': 'monthly',
                'description': 'Profil d\'agence standard\nLien vers votre site web\nSupport par email'
            },
            {
                'name': 'Premium',
                'price': 19.0,
                'billing_period': 'monthly',
                'description': 'Profil d\'agence mis en avant\nLogo et images personnalises\nSupport prioritaire\nStatistiques de visite'
            }
        ]
        
        for plan_data in default_plans:
            plan = Plan()
            plan.name = plan_data['name']
            plan.price = plan_data['price']
            plan.billing_period = plan_data['billing_period']
            plan.description = plan_data['description']
            db.session.add(plan)
        
        db.session.commit()
        logger.info(f"Created {len(default_plans)} default plans")
    else:
        # Update existing plans to French content
        basic_plan = Plan.query.filter(Plan.name.in_(['Basic', 'Basique'])).first()
        if basic_plan and 'Standard agency profile' in (basic_plan.description or ''):
            basic_plan.name = 'Basique'
            basic_plan.description = 'Profil d\'agence standard\nLien vers votre site web\nSupport par email'
            
        premium_plan = Plan.query.filter(Plan.name == 'Premium').first()
        if premium_plan and 'Featured agency profile' in (premium_plan.description or ''):
            premium_plan.description = 'Profil d\'agence mis en avant\nLogo et images personnalises\nSupport prioritaire\nStatistiques de visite'
            
        db.session.commit()
        logger.info(f"Plans already exist ({plan_count} found) - updated to French")

def create_sample_agencies():
    """Create sample agencies if none exist"""
    logger = logging.getLogger(__name__)
    
    # Check if agencies already exist
    agency_count = Agency.query.count()
    
    if agency_count == 0:
        # Get plans for assignment
        basic_plan = Plan.query.filter_by(name='Basique').first()
        premium_plan = Plan.query.filter_by(name='Premium').first()
        
        sample_agencies = [
            {
                'name': 'Marseille Real Estate',
                'city': 'Marseille',
                'website': 'https://example-agency1.com',
                'description': 'Specializing in downtown Marseille properties',
                'plan_id': premium_plan.id if premium_plan else None,
                'sort_order': 1
            },
            {
                'name': 'Old Port Agency',
                'city': 'Marseille',
                'website': 'https://example-agency2.com',
                'description': 'Your real estate partner near the Old Port',
                'plan_id': basic_plan.id if basic_plan else None,
                'sort_order': 2
            },
            {
                'name': 'Provence Properties',
                'city': 'Aix-en-Provence',
                'website': 'https://example-agency3.com',
                'description': 'Luxury real estate in Provence',
                'plan_id': premium_plan.id if premium_plan else None,
                'sort_order': 3
            },
            {
                'name': 'Blue Coast Realty',
                'city': 'Martigues',
                'website': 'https://example-agency4.com',
                'description': 'Specialists of the Blue Coast region',
                'plan_id': basic_plan.id if basic_plan else None,
                'sort_order': 4
            }
        ]
        
        for agency_data in sample_agencies:
            agency = Agency()
            agency.name = agency_data['name']
            agency.city = agency_data['city']
            agency.website = agency_data['website']
            agency.description = agency_data['description']
            agency.plan_id = agency_data['plan_id']
            agency.sort_order = agency_data['sort_order']
            db.session.add(agency)
        
        db.session.commit()
        logger.info(f"Created {len(sample_agencies)} sample agencies")
    else:
        logger.info(f"Agencies already exist ({agency_count} found)")

def initialize_translations():
    """Initialize translation files if they don't exist"""
    logger = logging.getLogger(__name__)
    
    translations_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'translations')
    os.makedirs(translations_dir, exist_ok=True)
    
    # Basic translations in ASCII only to avoid encoding issues
    languages = ['en', 'fr', 'es', 'it', 'pt']
    
    basic_translations = {
        'nav_home': 'Home',
        'nav_contact': 'Contact',
        'nav_admin': 'Admin',
        'site_title': 'Marseille Real Estate',
        'hero_title': 'Find your real estate agency in Marseille',
        'agencies_title': 'Our Partner Agencies',
        'contact_title': 'Contact Us'
    }
    
    for lang_code in languages:
        translation_file = os.path.join(translations_dir, f'{lang_code}.json')
        
        if not os.path.exists(translation_file):
            with open(translation_file, 'w', encoding='utf-8') as f:
                json.dump(basic_translations, f, ensure_ascii=True, indent=2)
            
            logger.info(f"Created translation file: {lang_code}.json")
        else:
            logger.info(f"Translation file already exists: {lang_code}.json")