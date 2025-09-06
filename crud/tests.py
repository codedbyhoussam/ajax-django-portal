from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Member, Document, Ajax, CsvUpload
from .forms import MemberForm, DocumentForm, AjaxForm, RegistrationForm
import tempfile
import os
from django.core.files.uploadedfile import SimpleUploadedFile
import time


class MemberModelTest(TestCase):
    def setUp(self):
        self.member = Member.objects.create(
            firstname='John',
            lastname='Doe',
            mobile_number='1234567890',
            description='Test member',
            location='Test City',
            date='2023-01-01'
        )

    def test_member_creation(self):
        self.assertEqual(self.member.firstname, 'John')
        self.assertEqual(self.member.lastname, 'Doe')
        self.assertEqual(self.member.get_full_name(), 'John Doe')

    def test_member_str_method(self):
        self.assertEqual(str(self.member), 'John Doe')


class MemberFormTest(TestCase):
    def test_valid_member_form(self):
        form_data = {
            'firstname': 'Jane',
            'lastname': 'Smith',
            'mobile_number': '0987654321',
            'description': 'Test description',
            'location': 'Test Location',
            'date': '2023-01-01'
        }
        form = MemberForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_invalid_member_form(self):
        form_data = {
            'firstname': '',  # Required field
            'lastname': 'Smith',
            'mobile_number': '0987654321',
            'description': 'Test description',
            'location': 'Test Location',
            'date': '2023-01-01'
        }
        form = MemberForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('firstname', form.errors)


class DocumentFormTest(TestCase):
    def test_valid_document_form(self):
        # Create a temporary file
        tmp_file = tempfile.NamedTemporaryFile(suffix='.txt', delete=False)
        tmp_file.write(b'test content')
        tmp_file.close()
        
        try:
            with open(tmp_file.name, 'rb') as file:
                uploaded_file = SimpleUploadedFile(
                    'test.txt',
                    file.read(),
                    content_type='text/plain'
                )
                
                form_data = {'description': 'Test document'}
                file_data = {'document': uploaded_file}
                form = DocumentForm(data=form_data, files=file_data)
                
                self.assertTrue(form.is_valid())
        finally:
            # Clean up with retry mechanism
            for _ in range(3):
                try:
                    os.unlink(tmp_file.name)
                    break
                except PermissionError:
                    time.sleep(0.1)

    def test_invalid_file_type(self):
        # Create a temporary file with invalid extension
        tmp_file = tempfile.NamedTemporaryFile(suffix='.exe', delete=False)
        tmp_file.write(b'test content')
        tmp_file.close()
        
        try:
            with open(tmp_file.name, 'rb') as file:
                uploaded_file = SimpleUploadedFile(
                    'test.exe',
                    file.read(),
                    content_type='application/octet-stream'
                )
                
                form_data = {'description': 'Test document'}
                file_data = {'document': uploaded_file}
                form = DocumentForm(data=form_data, files=file_data)
                
                self.assertFalse(form.is_valid())
                self.assertIn('document', form.errors)
        finally:
            # Clean up with retry mechanism
            for _ in range(3):
                try:
                    os.unlink(tmp_file.name)
                    break
                except PermissionError:
                    time.sleep(0.1)


class AjaxFormTest(TestCase):
    def test_valid_ajax_form(self):
        form_data = {
            'text': 'Test text',
            'search': 'Test search',
            'email': 'test@example.com',
            'telephone': '1234567890'
        }
        form = AjaxForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_invalid_email(self):
        form_data = {
            'text': 'Test text',
            'search': 'Test search',
            'email': 'invalid-email',
            'telephone': '1234567890'
        }
        form = AjaxForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)


class RegistrationFormTest(TestCase):
    def test_valid_registration_form(self):
        form_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'first_name': 'Test',
            'last_name': 'User',
            'password1': 'testpass123',
            'password2': 'testpass123'
        }
        form = RegistrationForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_password_mismatch(self):
        form_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'first_name': 'Test',
            'last_name': 'User',
            'password1': 'testpass123',
            'password2': 'differentpass'
        }
        form = RegistrationForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('password2', form.errors)


class ViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com'
        )
        self.member = Member.objects.create(
            firstname='John',
            lastname='Doe',
            mobile_number='1234567890',
            description='Test member',
            location='Test City',
            date='2023-01-01'
        )

    def test_index_view_authenticated(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)

    def test_index_view_unauthenticated(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_list_view_authenticated(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('list'))
        self.assertEqual(response.status_code, 200)
        # Check for the member data in the table
        self.assertContains(response, 'John')
        self.assertContains(response, 'Doe')

    def test_create_view_authenticated(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('create'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Add CRUD')

    def test_edit_view_authenticated(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('edit', args=[self.member.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Edit CRUD')

    def test_delete_view_authenticated(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('delete', args=[self.member.id]))
        self.assertEqual(response.status_code, 302)  # Redirect after delete
        self.assertFalse(Member.objects.filter(id=self.member.id).exists())


class URLTest(TestCase):
    def test_url_patterns(self):
        """Test that all URL patterns resolve correctly"""
        urls_to_test = [
            'index',
            'create',
            'list',
            'fileupload',
            'ajax',
            'register',
            'users',
            'upload_csv',
            'changePassword'
        ]
        
        for url_name in urls_to_test:
            try:
                reverse(url_name)
            except Exception as e:
                self.fail(f"URL '{url_name}' failed to resolve: {e}")

    def test_url_with_parameters(self):
        """Test URLs that require parameters"""
        # Test edit URL with ID parameter
        try:
            reverse('edit', args=[1])
        except Exception as e:
            self.fail(f"Edit URL with parameter failed: {e}")
        
        # Test delete URL with ID parameter
        try:
            reverse('delete', args=[1])
        except Exception as e:
            self.fail(f"Delete URL with parameter failed: {e}")


class ModelValidationTest(TestCase):
    def test_member_validation(self):
        """Test that Member model validation works correctly"""
        member = Member(
            firstname='',  # Invalid: empty required field
            lastname='Doe',
            mobile_number='1234567890',
            description='Test description',
            location='Test City',
            date='2023-01-01'
        )
        
        with self.assertRaises(Exception):
            member.full_clean()

    def test_csv_upload_creation(self):
        """Test CsvUpload model creation"""
        csv_upload = CsvUpload.objects.create(
            name='Test CSV',
            description='Test description',
            end_date='2023-01-01',
            notes='Test notes'
        )
        
        self.assertEqual(csv_upload.name, 'Test CSV')
        self.assertEqual(str(csv_upload), 'Test CSV')
