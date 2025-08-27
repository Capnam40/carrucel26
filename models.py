"""
Database models for the Marseille Immobilier application
"""

from app import db
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    """Admin user model"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        """Set password hash"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check password against hash"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'

class Plan(db.Model):
    """Subscription plan model"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    price = db.Column(db.Float, nullable=False)
    billing_period = db.Column(db.String(10), default='monthly')  # 'monthly' or 'yearly'
    description = db.Column(db.Text)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Plan {self.name}>'

class Agency(db.Model):
    """Real estate agency model"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    website = db.Column(db.String(200), nullable=True)
    logo_filename = db.Column(db.String(200))
    description = db.Column(db.Text)
    plan_id = db.Column(db.Integer, db.ForeignKey('plan.id'), nullable=True)
    is_active = db.Column(db.Boolean, default=True)
    sort_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    plan = db.relationship('Plan', backref='plan_agencies')
    images = db.relationship('AgencyImage', backref='agency', lazy='dynamic', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Agency {self.name}>'

class ContactMessage(db.Model):
    """Contact form messages"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20))
    subject = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_read = db.Column(db.Boolean, default=False)
    
    def __repr__(self):
        return f'<ContactMessage {self.name}: {self.subject}>'


class AgencyImage(db.Model):
    """Agency image gallery model"""
    id = db.Column(db.Integer, primary_key=True)
    agency_id = db.Column(db.Integer, db.ForeignKey('agency.id'), nullable=False)
    image_filename = db.Column(db.String(200), nullable=False)
    alt_text = db.Column(db.String(200))
    sort_order = db.Column(db.Integer, default=0)
    is_primary = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<AgencyImage {self.image_filename}>'

class Translation(db.Model):
    """Multi-language translations"""
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(100), nullable=False)
    language = db.Column(db.String(5), nullable=False)
    value = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('key', 'language'),)
    
    def __repr__(self):
        return f'<Translation {self.key} ({self.language})>'

class CarouselSettings(db.Model):
    """Carousel configuration settings"""
    id = db.Column(db.Integer, primary_key=True)
    is_active = db.Column(db.Boolean, default=True)
    interval_seconds = db.Column(db.Integer, default=5)
    video_filename = db.Column(db.String(200))
    show_video = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<CarouselSettings {self.id}>'

class CarouselItem(db.Model):
    """Carousel items (images with optional links)"""
    id = db.Column(db.Integer, primary_key=True)
    image_filename = db.Column(db.String(200), nullable=False)
    link_url = db.Column(db.String(500))
    alt_text = db.Column(db.String(200))
    is_active = db.Column(db.Boolean, default=True)
    sort_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<CarouselItem {self.id}>'

class SiteSettings(db.Model):
    """Site-wide editable settings and texts"""
    id = db.Column(db.Integer, primary_key=True)
    site_title = db.Column(db.String(200), default='Marseille Immobilier')
    site_subtitle = db.Column(db.String(500), default='Tous les portails en un seul endroit - Annuaire Immobilier')
    hero_title = db.Column(db.String(200), default='Découvrez les meilleures agences immobilières de Marseille')
    hero_subtitle = db.Column(db.String(500), default='Trouvez l\'agence parfaite pour vos projets immobiliers')
    agencies_title = db.Column(db.String(200), default='Nos Agences Partenaires')
    pricing_title = db.Column(db.String(200), default='Nos Tarifs')
    pricing_subtitle = db.Column(db.String(500), default='Choisissez le plan qui vous convient')
    contact_email = db.Column(db.String(120), default='contact@marseilleimmobilier.com')
    contact_phone = db.Column(db.String(50), default='+33 4 XX XX XX XX')
    contact_address = db.Column(db.String(200), default='Marseille, France')
    footer_copyright = db.Column(db.String(200), default='© 2024 Marseille Immobilier. Tous droits réservés.')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<SiteSettings {self.id}>'