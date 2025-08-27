# Migration Guide: Marseille Immobilier

This document provides step-by-step instructions for migrating the Marseille Immobilier project from GitHub to Replit and avoiding common issues encountered during migration.

## Overview

The Marseille Immobilier project is a Flask-based multilingual real estate directory application with the following key features:
- Multi-language support (French, Spanish, English, Italian, Portuguese)
- Agency management with photo galleries
- Premium listing drag-and-drop reordering
- Responsive design for mobile and desktop
- Admin panel for content management
- Contact form with email notifications

## Prerequisites

Before starting the migration, ensure you have:
- Access to the original GitHub repository
- Replit account with appropriate permissions
- Understanding of the project architecture

## Migration Steps

### 1. Initial Project Setup

1. **Create New Replit Project**
   - Choose Python as the language
   - Import from GitHub repository or upload project files

2. **Install Dependencies**
   ```bash
   # The system will automatically detect pyproject.toml
   # Dependencies are installed automatically on Replit
   ```

### 2. Environment Configuration

1. **Database Setup**
   - The project uses PostgreSQL on Replit by default
   - SQLite is used as fallback for local development
   - No manual database configuration required

2. **Secret Keys Setup**
   ```bash
   # Add these secrets in Replit's Secrets tab:
   SESSION_SECRET=your-random-secret-key-here
   MAIL_SERVER=smtp.gmail.com
   MAIL_USERNAME=your-email@gmail.com
   MAIL_PASSWORD=your-app-password
   ```

### 3. Common Issues and Solutions

#### Issue 1: Unicode Encoding Errors
**Problem**: `'ascii' codec can't encode character` errors during startup
**Solution**: 
- Clean the `auto_setup.py` file of any problematic Unicode characters
- Use only ASCII characters in initial data setup
- Remove corrupted database records if they exist

**Example Fix**:
```python
# Instead of problematic Unicode characters, use ASCII equivalents
translations = {
    'fr': {
        'contact_title': 'Contactez-nous',  # Avoid: 'Contactez-nоus' (with non-ASCII chars)
        'hero_title': 'Trouvez votre agence immobiliere'  # Avoid accented characters in setup
    }
}
```

#### Issue 2: Session Secret Key Missing
**Problem**: `RuntimeError: The session is unavailable because no secret key was set`
**Solution**:
```python
# In app.py, ensure fallback secret key exists
app.secret_key = os.environ.get("SESSION_SECRET") or "dev-secret-key-change-in-production"
```

#### Issue 3: SQLAlchemy Session Rollback Errors
**Problem**: `PendingRollbackError` due to previous transaction failures
**Solution**:
```python
# In app.py, add error handling for database initialization
try:
    db.create_all()
except Exception as e:
    db.session.rollback()
    db.create_all()
```

#### Issue 4: Missing Database Tables
**Problem**: Tables not created on first run
**Solution**:
- Ensure all models are imported before `db.create_all()`
- Check that auto_setup initialization runs properly
- Clear any corrupted database files

### 4. Feature Verification

After migration, verify these features work correctly:

#### Multi-language Support
1. Test language switching via `/set-language/<lang>` routes
2. Verify French is set as default language
3. Check all translation files exist and are properly formatted

#### Agency Management
1. Test adding/editing agencies
2. Verify photo upload and gallery functionality
3. Test photo deletion and editing features
4. Check drag-and-drop reordering for premium listings

#### Responsive Design
1. Test mobile layout and responsive galleries
2. Verify touch interactions work on mobile devices
3. Check that agency cards display properly on all screen sizes

### 5. Application Structure

```
marseille-immobilier/
├── app.py                 # Flask application setup
├── main.py               # Application entry point
├── models.py             # Database models
├── routes.py             # Public routes
├── admin_routes.py       # Admin panel routes
├── utils.py              # Utility functions
├── auto_setup.py         # Automatic initialization
├── static/
│   ├── css/
│   ├── js/
│   └── images/
├── templates/
│   ├── admin/
│   └── *.html
├── translations/         # JSON translation files
├── uploads/             # User uploaded files
└── requirements.txt     # Python dependencies
```

### 6. Key Configuration Files

#### pyproject.toml
```toml
[project]
name = "marseille-immobilier"
version = "1.0.0"
dependencies = [
    "flask",
    "flask-sqlalchemy",
    "flask-login",
    "flask-mail",
    "pillow",
    "gunicorn",
    "psycopg2-binary"
]
```

#### .replit
```
modules = ["python-3.11"]
run = "gunicorn --bind 0.0.0.0:5000 --reuse-port --reload main:app"

[deployment]
run = ["sh", "-c", "gunicorn --bind 0.0.0.0:5000 main:app"]
```

### 7. Deployment Checklist

Before deploying, ensure:
- [ ] All dependencies are correctly listed in pyproject.toml
- [ ] Database initialization works without errors
- [ ] All secret keys are properly configured
- [ ] Multi-language functionality works
- [ ] Photo upload/management works
- [ ] Drag-and-drop reordering functions
- [ ] Contact form sends emails (if SMTP configured)
- [ ] Mobile responsive design displays correctly

### 8. Troubleshooting Tips

1. **Check Application Logs**
   ```bash
   # Look for error messages in the workflow console
   # Common issues: import errors, database connection problems, encoding issues
   ```

2. **Database Issues**
   ```bash
   # If database corruption occurs, clean and recreate:
   # Remove problematic data and restart the application
   ```

3. **File Upload Problems**
   ```bash
   # Ensure upload directories exist:
   mkdir -p uploads/{logos,covers,agencies,carousel}
   ```

4. **Translation Issues**
   ```bash
   # Verify all translation files exist and are valid JSON:
   # translations/{en,fr,es,it,pt}.json
   ```

### 9. Security Considerations

1. **Secret Keys**: Always use environment variables for sensitive data
2. **File Uploads**: Validate file types and sizes
3. **Database**: Use parameterized queries (SQLAlchemy handles this)
4. **Sessions**: Use secure session configuration

### 10. Performance Optimizations

1. **Database**: Use connection pooling (configured in app.py)
2. **Static Files**: Serve via CDN in production
3. **Images**: Implement image optimization for uploads
4. **Caching**: Consider implementing caching for frequently accessed data

## Common Migration Pitfalls to Avoid

1. **Character Encoding**: Always use UTF-8 encoding and handle Unicode properly
2. **Database Initialization**: Don't assume database state; always check and handle errors
3. **File Paths**: Use relative paths and proper directory structure
4. **Dependencies**: Ensure all required packages are in pyproject.toml
5. **Environment Variables**: Test with and without environment variables

## Post-Migration Testing

1. Test all major features systematically
2. Verify multi-language support works correctly
3. Test admin panel functionality thoroughly
4. Check mobile responsiveness
5. Verify email functionality (if configured)

## Support and Maintenance

For ongoing maintenance:
- Regularly update dependencies
- Monitor application logs for errors
- Backup database periodically
- Test major features after updates

This guide should help avoid the Unicode encoding issues and other problems encountered during the initial migration process.