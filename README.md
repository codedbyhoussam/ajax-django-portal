# Django AJAX Portal - Upgraded Version

A modern, secure Django web application with AJAX functionality, CRUD operations, file uploads, and user management.

## 🚀 Features

### Core Functionality
- **User Authentication & Management**: Secure login, registration, and password management
- **CRUD Operations**: Full Create, Read, Update, Delete functionality for members
- **AJAX Integration**: Dynamic data submission and retrieval without page refresh
- **File Upload System**: Secure file uploads with validation and preview
- **CSV Processing**: Advanced CSV upload with drag-and-drop and data validation
- **Responsive Design**: Modern Bootstrap 5 UI with mobile-friendly interface

### Security Features
- **CSRF Protection**: Built-in Django CSRF protection
- **Form Validation**: Comprehensive client and server-side validation
- **File Type Validation**: Secure file uploads with type and size restrictions
- **SQL Injection Protection**: Django ORM with parameterized queries
- **XSS Protection**: Automatic HTML escaping and sanitization

### Modern Django Practices
- **Class-Based Views**: Modern Django view patterns
- **Form Handling**: Django forms with proper validation
- **Model Methods**: Enhanced models with helper methods
- **Error Handling**: Comprehensive exception handling and user feedback
- **URL Namespacing**: Proper URL naming and reverse lookups

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ajax-django-portal
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment setup**
   ```bash
   # Copy environment template
   cp .env.example .env
   
   # Edit .env with your settings
   # SECRET_KEY=your-secret-key
   # DEBUG=True
   # DATABASE_URL=your-database-url
   ```

5. **Database setup**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the application**
   ```bash
   python manage.py runserver
   ```

## 📁 Project Structure

```
ajax-django-portal/
├── crud/                    # Main application
│   ├── models.py           # Database models
│   ├── views.py            # View logic
│   ├── forms.py            # Form definitions
│   ├── urls.py             # URL routing
│   └── admin.py            # Admin interface
├── mysite/                  # Project settings
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py             # WSGI configuration
├── templates/               # HTML templates
│   ├── layout/             # Base templates
│   ├── elements/           # Reusable components
│   └── includes/           # Template includes
├── static/                  # Static files
│   ├── css/                # Stylesheets
│   ├── js/                 # JavaScript files
│   └── assets/             # Images and other assets
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### Database Configuration
The project supports multiple database backends:
- **SQLite** (default, development)
- **PostgreSQL** (production recommended)
- **MySQL** (if needed)

## 🚀 Usage

### Starting the Application
```bash
python manage.py runserver
```

Access the application at `http://127.0.0.1:8000/`

### Default Login Credentials
- **Username**: `admin`
- **Password**: `admin123` (change this in production!)

## 📱 Features Walkthrough

### 1. Dashboard
- Overview of system statistics
- Quick access to all features
- Responsive card-based layout

### 2. Member Management
- **Add Members**: Form with validation
- **List Members**: Paginated table view
- **Edit Members**: In-place editing
- **Delete Members**: Confirmation-based deletion

### 3. AJAX Operations
- **Dynamic Form Submission**: No page refresh
- **Real-time Updates**: Instant data display
- **Error Handling**: User-friendly error messages

### 4. File Management
- **Upload Files**: Drag-and-drop interface
- **File Validation**: Type and size restrictions
- **File Preview**: View uploaded files
- **Secure Storage**: Organized file structure

### 5. CSV Processing
- **Drag & Drop**: Modern upload interface
- **Data Preview**: See CSV content before upload
- **Validation**: Header and data validation
- **Error Handling**: Detailed error messages

## 🔒 Security Features

### Authentication
- Django's built-in authentication system
- Password hashing and validation
- Session management
- CSRF protection

### File Upload Security
- File type validation
- Size restrictions (5MB max)
- Secure file storage
- Path traversal protection

### Data Validation
- Server-side form validation
- Client-side validation
- SQL injection protection
- XSS prevention

## 🧪 Testing

### Running Tests
```bash
python manage.py test
```

### Test Coverage
```bash
pip install coverage
coverage run --source='.' manage.py test
coverage report
```

## 🚀 Deployment

### Production Checklist
- [ ] Set `DEBUG=False`
- [ ] Configure production database
- [ ] Set secure `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up static file serving
- [ ] Configure logging
- [ ] Set up SSL/HTTPS
- [ ] Configure backup strategy

### Deployment Options
- **Heroku**: Use Procfile and requirements.txt
- **Vercel**: Use vercel.json configuration
- **Docker**: Use provided Dockerfile
- **Traditional**: Apache/Nginx with WSGI

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

### Common Issues
- **Database errors**: Run migrations with `python manage.py migrate`
- **Static files not loading**: Run `python manage.py collectstatic`
- **Import errors**: Ensure virtual environment is activated

### Getting Help
- Check the Django documentation
- Review Django error logs
- Search existing issues
- Create a new issue with detailed information

## 🔄 Changelog

### Version 2.0.0 (Current)
- **Major Security Updates**: Enhanced form validation and CSRF protection
- **Modern Django Patterns**: Updated to use latest Django best practices
- **Improved UI/UX**: Better responsive design and user feedback
- **Enhanced File Handling**: Secure file uploads with validation
- **Better Error Handling**: Comprehensive error messages and logging

### Version 1.0.0 (Previous)
- Basic CRUD functionality
- Simple AJAX operations
- Basic file uploads
- User authentication

---

**Built with ❤️ using Django and modern web technologies**
