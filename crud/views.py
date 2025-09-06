from django.shortcuts import render, redirect, get_object_or_404
from .models import Member, Document, Ajax, CsvUpload
import datetime
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from crud.forms import *
from django.views.decorators.csrf import csrf_protect
from django.http import HttpResponseRedirect
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib.auth.models import User
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.urls import reverse
from django.db import transaction
import csv
import io


# Create your views here.
@login_required
def index(request):
    return render(request, 'index.html')


@login_required
def list(request):
    members_list = Member.objects.all().order_by('-created_at')
    paginator = Paginator(members_list, 10)  # Increased from 5 to 10
    page = request.GET.get('page')
    try:
        members = paginator.page(page)
    except PageNotAnInteger:
        members = paginator.page(1)
    except EmptyPage:
        members = paginator.page(paginator.num_pages)
    return render(request, 'list.html', {'members': members})

@login_required
def create(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            try:
                member = form.save(commit=False)
                member.created_at = datetime.datetime.now()
                member.updated_at = datetime.datetime.now()
                member.save()
                messages.success(request, 'Member was created successfully!')
                return redirect('list')
            except Exception as e:
                messages.error(request, f'Error creating member: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = MemberForm()
    
    return render(request, 'add.html', {'form': form})

@login_required
def edit(request, id):
    member = get_object_or_404(Member, id=id)
    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            try:
                member = form.save(commit=False)
                member.updated_at = datetime.datetime.now()
                member.save()
                messages.success(request, 'Member was updated successfully!')
                return redirect('list')
            except Exception as e:
                messages.error(request, f'Error updating member: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = MemberForm(instance=member)
    
    context = {'form': form, 'member': member}
    return render(request, 'edit.html', context)


@login_required
def update(request, id):
    member = get_object_or_404(Member, id=id)
    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            try:
                member = form.save(commit=False)
                member.updated_at = datetime.datetime.now()
                member.save()
                messages.success(request, 'Member was updated successfully!')
                return redirect('list')
            except Exception as e:
                messages.error(request, f'Error updating member: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
            return render(request, 'edit.html', {'form': form, 'member': member})
    
    return redirect('edit', id=id)

@login_required
def delete(request, id):
    member = get_object_or_404(Member, id=id)
    try:
        member.delete()
        messages.success(request, 'Member was deleted successfully!')
    except Exception as e:
        messages.error(request, f'Error deleting member: {str(e)}')
    return redirect('list')


@login_required
def fileupload(request):
    if request.method == 'POST' and request.FILES.get('myfile'):
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                document = form.save(commit=False)
                document.uploaded_at = datetime.datetime.now()
                document.save()
                messages.success(request, 'File uploaded successfully!')
                return redirect('fileupload')
            except Exception as e:
                messages.error(request, f'Error uploading file: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = DocumentForm()
    
    documents = Document.objects.order_by('-uploaded_at')[:10]  # Increased from 3 to 10
    context = {'documents': documents, 'form': form}
    return render(request, 'fileupload.html', context)

def is_ajax(request):
    return request.headers.get('X-Requested-With') == 'XMLHttpRequest'

@login_required
def ajax(request):
    if request.method == 'POST':
        if is_ajax(request):
            form = AjaxForm(request.POST)
            if form.is_valid():
                try:
                    data = form.save(commit=False)
                    data.created_at = datetime.datetime.now()
                    data.updated_at = datetime.datetime.now()
                    data.save()
                    return JsonResponse({'data': 'success'})
                except Exception as e:
                    return JsonResponse({'data': 'error', 'message': str(e)})
            else:
                return JsonResponse({'data': 'error', 'message': 'Invalid form data'})
    
    ajax_list = Ajax.objects.order_by('-created_at')
    context = {'ajax_list': ajax_list}
    return render(request, 'ajax.html', context)


@csrf_protect
def getajax(request):
    if request.method == 'GET':
        if is_ajax(request):
            try:
                data = Ajax.objects.order_by('-created_at').first()
                if data:
                    created = data.created_at.strftime('%m-%d-%Y %H:%M:%S')
                    datas = {
                        "id": data.id, 
                        "text": data.text, 
                        "search": data.search, 
                        "email": data.email,
                        "telephone": data.telephone, 
                        "created_at": created
                    }
                    return JsonResponse(datas)
                else:
                    return JsonResponse({'data': 'no_records'})
            except Exception as e:
                return JsonResponse({'data': 'error', 'message': str(e)})
    
    return JsonResponse({'data': 'failure'})


@csrf_protect
@login_required
def ajax_delete(request):
    if request.method == 'GET':
        if is_ajax(request):
            try:
                id = request.GET.get('id')
                if id:
                    ajax = get_object_or_404(Ajax, id=id)
                    ajax.delete()
                    return JsonResponse({'data': 'success'})
                else:
                    return JsonResponse({'data': 'error', 'message': 'ID is required'})
            except Exception as e:
                return JsonResponse({'data': 'error', 'message': str(e)})
    
    return JsonResponse({'data': 'failure'})


@csrf_protect
def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    user = form.save(commit=False)
                    user.is_staff = True
                    user.is_active = True
                    user.is_superuser = True
                    user.save()
                messages.success(request, 'Account created successfully! Please login.')
                return HttpResponseRedirect(reverse('register_success'))
            except Exception as e:
                messages.error(request, f'Error creating account: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = RegistrationForm()
    
    return render(request, 'register.html', {'form': form})

def register_success(request):
    return render(request, 'success.html')

@login_required
def users(request):
    users_list = User.objects.all().order_by('-date_joined')
    paginator = Paginator(users_list, 10)  # Increased from 5 to 10
    page = request.GET.get('page')
    try:
        users = paginator.page(page)
    except PageNotAnInteger:
        users = paginator.page(1)
    except EmptyPage:
        users = paginator.page(paginator.num_pages)
    return render(request, 'users.html', {'users': users})

@login_required
def user_delete(request, id):
    user = get_object_or_404(User, id=id)
    try:
        user.delete()
        messages.success(request, 'User was deleted successfully!')
    except Exception as e:
        messages.error(request, f'Error deleting user: {str(e)}')
    return redirect('users')

@login_required
def upload_csv(request):
    if request.method == 'GET':
        csvdata = CsvUpload.objects.all().order_by('-created_at')
        context = {'csvdata': csvdata}
        return render(request, 'upload_csv.html', context)
    
    if request.method == 'POST':
        if 'csv_file' not in request.FILES:
            messages.error(request, 'Please select a CSV file')
            return redirect('upload_csv')
        
        csv_file = request.FILES["csv_file"]
        
        if csv_file.size == 0:
            messages.error(request, 'Empty file')
            return redirect('upload_csv')

        if not csv_file.name.endswith('.csv'):
            messages.error(request, 'File must be CSV type')
            return redirect('upload_csv')

        if csv_file.size > 5 * 1024 * 1024:  # 5MB limit
            messages.error(request, 'File size too large (max 5MB)')
            return redirect('upload_csv')

        try:
            # Decode the file content
            decoded_file = csv_file.read().decode('utf-8')
            csv_data = csv.reader(io.StringIO(decoded_file))
            
            # Validate headers
            headers = next(csv_data)
            expected_headers = ['name', 'description', 'end_date', 'notes']
            if headers != expected_headers:
                messages.error(request, f'Invalid CSV headers. Expected: {", ".join(expected_headers)}')
                return redirect('upload_csv')
            
            # Process data rows
            with transaction.atomic():
                for index, row in enumerate(csv_data, start=2):  # Start from 2 to account for header row
                    if len(row) >= 4 and all(field.strip() for field in row[:4]):
                        try:
                            CsvUpload.objects.create(
                                name=row[0].strip(),
                                description=row[1].strip(),
                                end_date=datetime.datetime.now(),
                                notes=row[3].strip()
                            )
                        except Exception as e:
                            messages.error(request, f'Error processing row {index}: {str(e)}')
                            return redirect('upload_csv')
                    else:
                        messages.warning(request, f'Skipping row {index}: incomplete data')
            
            messages.success(request, "CSV file uploaded and processed successfully")
            
        except UnicodeDecodeError:
            messages.error(request, 'File encoding error. Please use UTF-8 encoding.')
        except Exception as e:
            messages.error(request, f"Error processing CSV file: {str(e)}")
        
        return redirect('upload_csv')


@login_required
def changePassword(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            try:
                user = form.save()
                update_session_auth_hash(request, user)
                messages.success(request, 'Password changed successfully!')
                return redirect('index')
            except Exception as e:
                messages.error(request, f'Error changing password: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PasswordChangeForm(request.user)
    
    return render(request, 'change_password.html', {'form': form})


@login_required
def deleteFiles(request, id):
    file = get_object_or_404(Document, id=id)
    try:
        file.delete()
        messages.success(request, 'File was deleted successfully!')
    except Exception as e:
        messages.error(request, f'Error deleting file: {str(e)}')
    return redirect('fileupload')