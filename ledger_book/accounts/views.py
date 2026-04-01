from .imports import *

# Utility Function
def generate_random_password(length=8):
    """Generate a random password with letters and digits."""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

"""
# Sign In View
def sign_in(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
	  print(" View executed!") 
        if username == "admin" and password == "Pass@123":
            # Admin login: Redirect to the users page
            print(f"Admin logged in: Username={username}")
            request.session['user_id'] = None  # Or set some specific admin id if necessary
            request.session['user_code'] = "admin_code"  # Or a predefined code for admin
            request.session['user_email'] = "admin@example.com"  # Or predefined email for admin

            # Redirect to the users management page (or any other admin-specific page)
            return redirect('users/')
        try:
            # Authenticate the user using email and password
            user = User.objects.get(email=username)
            if not user.activation_status:
                messages.error(request, "Account is not active. Please contact support.")
                return redirect('sign_in')  # Stay on the sign-in page if account is not active


            if user.password == password:
                # Store the user in the session
                request.session['user_id'] = user.id
                request.session['user_code'] = user.code
                request.session['user_email'] = user.email
                print(f"User logged in: ID={user.id}, Code={user.code}, Email={user.email}")
                

                # Redirect directly to payments.html
                return redirect('transactions/')

            else:
                messages.error(request, "Invalid username or password.")
        except User.DoesNotExist:
            messages.error(request, "Invalid username or password.")

        return redirect('sign_in')  # Stay on the sign-in page if authentication fails

    return render(request, 'sign_in.html')  # Render the sign-in page for GET requests

"""
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User  # Ensure you have imported your User model

def sign_in(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Admin Login
        if username == "a" and password == "a":
            
            request.session['user_id'] = None  
            request.session['user_code'] = "admin_code"
            request.session['user_email'] = "admin@example.com"

            return redirect('users/')  # Redirect admin to the users page

        try:
            user = User.objects.get(email=username)

            if user.password == password:
                # Store user details in session
                request.session['user_id'] = user.id
                request.session['user_code'] = user.code
                request.session['user_email'] = user.email
                request.session['user_active'] = user.activation_status  # Store activation status in session

                print(f"User logged in: ID={user.id}, Code={user.code}, Email={user.email}, Active={user.activation_status}")

                return redirect('transactions/')  # Redirect to transactions page

            else:
                messages.error(request, "Invalid username or password.")
        except User.DoesNotExist:
            messages.error(request, "Invalid username or password.")

        return redirect('sign_in')  # Stay on sign-in page if authentication fails

    return render(request, 'sign_in.html')  # Render sign-in page for GET requests

# Sign Out View

def sign_out(request):
    # Log out the user and clear the session data
    logout(request)
    request.session.flush()  # Clear all session data

    messages.success(request, "You have been logged out successfully.")
    return redirect('sign_in')  # Redirect to the sign-in page

# Add User View
def add_user(request):
    if request.method == 'POST':
        form = UserForm(request.POST)

        # Manually check for existing users with the same fields
        email = form.data.get('email')
        phone = form.data.get('phone')
        pan = form.data.get('pan')
        aadhar = form.data.get('aadhar')

        # Initialize a dictionary to store error messages for each field
        field_errors = {}

        # Check if user with the same email exists
        if User.objects.filter(email=email).exists():
            field_errors['email'] = 'A user with this email already exists.'

        # Check if user with the same phone number exists
        if User.objects.filter(phone=phone).exists():
            field_errors['phone'] = 'A user with this phone number already exists.'

        # Check if user with the same PAN number exists
        if User.objects.filter(pan=pan).exists():
            field_errors['pan'] = 'A user with this PAN number already exists.'

        # Check if user with the same Aadhar number exists
        if User.objects.filter(aadhar=aadhar).exists():
            field_errors['aadhar'] = 'A user with this Aadhar number already exists.'

        # If errors are found, add them to the form and do not proceed further
        if field_errors:
            for field, error_message in field_errors.items():
                form.add_error(field, error_message)

            messages.error(request, 'There are errors in the form. Please check the highlighted fields.')
            return render(request, 'adduser.html', {'form': form})

        # If no errors, proceed to save the new user
        if form.is_valid():
            user = form.save(commit=False)
            random_password = generate_random_password()
            user.password = random_password
            user.save()

            # Send the welcome email
            subject = 'Welcome to Our Platform'
            message = f"""
            Hi {user.name},

            Welcome to our platform! Below are your login credentials:

            Email: {user.email}
            Password: {random_password}

            Please change your password after logging in for the first time.

            Best regards,
            The Team
            """
            sender_email = 'your-email@example.com'  # Replace with your email
            recipient_list = [user.email]

            send_mail(subject, message, sender_email, recipient_list)

            messages.success(request, 'User added successfully, and email sent!')
            return redirect('add_user')  # Replace with your desired redirect

    else:
        form = UserForm()

    return render(request, 'adduser.html', {'form': form})




def transactions(request):
    user_code = request.session.get('user_code')

    # Handle Search functionality
    search_query = request.GET.get('search', '')

    if user_code:
        # Filter transactions based on user_code and search query
        transactions = Transactions.objects.filter(
            user_code=user_code
        ).filter(
            Q(from_person__icontains=search_query) | 
            Q(to_person__icontains=search_query) |
            Q(reason__icontains=search_query)
        ).order_by('-date')
    else:
        transactions = Transactions.objects.none()
    from_person_values = Transactions.objects.filter(user_code=user_code).values_list('from_person', flat=True).distinct()
    to_person_values = Transactions.objects.filter(user_code=user_code).values_list('to_person', flat=True).distinct()
    mode_values = Transactions.objects.filter(user_code=user_code).values_list('mode', flat=True).distinct()

    # Get unique "From" and "To" person values
    from_person_values = Transactions.objects.filter(user_code=user_code).values_list('from_person', flat=True).distinct()
    to_person_values = Transactions.objects.filter(user_code=user_code).values_list('to_person', flat=True).distinct()

    # Pagination
    
    # Form handling for adding transactions
    if request.method == 'POST':
        form = TransactionsForm(request.POST)
        if form.is_valid():
            receipt = form.save(commit=False)
            receipt.user_code = user_code  # Assign the logged-in user's code
            receipt.save()
            return JsonResponse({
                "message": "Receipt added successfully!",
                "receipt": {
                    "date": str(receipt.date),
                    "from_person": receipt.from_person,
                    "to_person": receipt.to_person,
                    "amount": str(receipt.amount),
                    "mode": receipt.mode,
                    "reason": receipt.reason,
                    "user_code": receipt.user_code
                }
            }, status=201)
        else:
            return JsonResponse({"errors": form.errors}, status=400)

    # Render the transactions with pagination and search query
    return render(request, 'transactions.html', {
        'form': TransactionsForm(),
        'mode_values': mode_values, 
        'transactions': transactions,  # Paginated transactions
        'search_query': search_query,  # Send search query back to template
        'from_person_values': from_person_values,
        'to_person_values': to_person_values,
    })


def export_transactions_to_excel(request):
    # Get all filters from the request
    search_query = request.GET.get('search', '')
    column_filter = request.GET.get('column', 'all')  # Default to 'all' column filter
    from_date = request.GET.get('from_date', '')
    to_date = request.GET.get('to_date', '')
    from_person_filter = request.GET.get('from_person', '')
    to_person_filter = request.GET.get('to_person', '')
    
    # Start with all transactions
    transactions = Transactions.objects.all()

    # Apply search query filter based on selected column filter
    if search_query and column_filter != 'all':
        if column_filter == 'from_person':
            transactions = transactions.filter(from_person__icontains=search_query)
        elif column_filter == 'to_person':
            transactions = transactions.filter(to_person__icontains=search_query)
        elif column_filter == 'amount':
            transactions = transactions.filter(amount__icontains=search_query)
        elif column_filter == 'mode':
            transactions = transactions.filter(mode__icontains=search_query)
        elif column_filter == 'reason':
            transactions = transactions.filter(reason__icontains=search_query)
    elif search_query:  # If search query is present but 'all' column is selected
        transactions = transactions.filter(
            Q(from_person__icontains=search_query) | 
            Q(to_person__icontains=search_query) |
            Q(reason__icontains=search_query)
        )

    # Apply date range filter
    if from_date:
        transactions = transactions.filter(date__gte=from_date)
    
    if to_date:
        transactions = transactions.filter(date__lte=to_date)
    
    # Apply From Person filter
    if from_person_filter:
        transactions = transactions.filter(from_person__icontains=from_person_filter)
    
    # Apply To Person filter
    if to_person_filter:
        transactions = transactions.filter(to_person__icontains=to_person_filter)

    # Create a new Excel workbook and worksheet
    wb = Workbook()
    ws = wb.active
    ws.title = "Transactions"

    # Set the header row
    ws.append(['Trans.Id', 'Date', 'From', 'To', 'Amount', 'Mode', 'Reason'])

    # Add filtered transaction data to the worksheet
    for transaction in transactions:
        ws.append([
            transaction.code, 
            transaction.date, 
            transaction.from_person, 
            transaction.to_person, 
            transaction.amount, 
            transaction.mode, 
            transaction.reason
        ])

    # Create HTTP response with Excel content
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="transactions.xlsx"'
    wb.save(response)
    
    return response


def user_list(request):
    """
    Fetch and display the list of users with all details.
    Supports pagination and optional JSON response.
    """
    search_query = request.GET.get('search', '')
    activation_status = request.GET.get('activation_status', '')

    # Filter users based on search query and activation status
    users = User.objects.all()

    if search_query:
        users = users.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query) |
            Q(pan__icontains=search_query) |
            Q(aadhar__icontains=search_query)
        )

    if activation_status:
        users = users.filter(activation_status=(activation_status.lower() == 'true'))

    users = users.order_by('id')  # Order by ID or another relevant field

    paginator = Paginator(users, 8)  # Display 10 users per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    if request.GET.get('format') == 'json':
        user_data = list(page_obj.object_list.values())
        return JsonResponse({
            'users': user_data,
            'pagination': {
                'current_page': page_obj.number,
                'total_pages': paginator.num_pages,
                'has_next': page_obj.has_next(),
                'has_previous': page_obj.has_previous(),
            }
        })

    return render(request, 'user_list.html', {
        'page_obj': page_obj,
        'search_query': search_query,
        'activation_status': activation_status,
    })


def toggle_activation_status(request, user_id):
    """
    Toggle the activation status of a user.
    """
    user = User.objects.get(id=user_id)
    user.activation_status = not user.activation_status
    user.save()
    
    return JsonResponse({'activation_status': user.activation_status})
from django.http import JsonResponse
from django.shortcuts import render
from .forms import TransactionsForm
from .models import Transactions

def update_transaction(request):
    if request.method == 'POST':
        try:
            # Fetch the form data from POST
            transaction_id = request.POST.get('transaction_id')
            date = request.POST.get('date')
            from_person = request.POST.get('from_person')
            to_person = request.POST.get('to_person')
            amount = request.POST.get('amount')
            mode = request.POST.get('mode')
            reason = request.POST.get('reason')
            category = request.POST.get('category', None)

            # Check if all required data is present
            if not all([transaction_id, date, from_person, to_person, amount, mode, reason]):
                return JsonResponse({'message': 'All fields are required.'}, status=400)

            # Retrieve the transaction instance by ID
            transaction = Transactions.objects.get(code=transaction_id)

            # Update the transaction fields
            transaction.date = date
            transaction.from_person = from_person
            transaction.to_person = to_person
            transaction.amount = amount
            transaction.mode = mode
            transaction.category = category
            transaction.reason = reason
            transaction.save()

            return JsonResponse({'message': 'Transaction updated successfully.'})

        except Transactions.DoesNotExist:
            return JsonResponse({'message': 'Transaction not found.'}, status=404)
        except Exception as e:
            return JsonResponse({'message': f'Error: {str(e)}'}, status=400)
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import Transactions

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Transactions
import json

@csrf_exempt
def delete_transaction(request):
    if request.method == 'POST':
        try:
            # Load the data from the JSON body
            data = json.loads(request.body)
            transaction_id = data.get('transaction_id')

            if not transaction_id:
                return JsonResponse({'message': 'Transaction ID is required.'}, status=400)

            # Retrieve the transaction instance by ID
            transaction = Transactions.objects.get(code=transaction_id)

            # Delete the transaction
            transaction.delete()

            return JsonResponse({'message': 'Transaction deleted successfully.'})

        except Transactions.DoesNotExist:
            return JsonResponse({'message': 'Transaction not found.'}, status=404)
        except Exception as e:
            return JsonResponse({'message': f'Error: {str(e)}'}, status=400)
from django.shortcuts import redirect

def set_user_code(request):
    if request.method == 'POST':
        user_code = request.POST.get('user_code')
        if user_code:
            request.session['user_code'] = user_code
            return redirect('atransactions')  # Redirect to the existing transactions view
    return redirect('user_list')  # Redirect back to the user list if no user_code is provided
def atransactions(request):
    user_code = request.session.get('user_code')

    # Handle Search functionality
    search_query = request.GET.get('search', '')

    if user_code:
        # Filter transactions based on user_code and search query
        transactions = Transactions.objects.filter(
            user_code=user_code
        ).filter(
            Q(from_person__icontains=search_query) | 
            Q(to_person__icontains=search_query) |
            Q(reason__icontains=search_query)
        ).order_by('-date')
    else:
        transactions = Transactions.objects.none()

    # Get unique "From" and "To" person values
    category_values = Transactions.objects.filter(user_code=user_code).values_list('category', flat=True).distinct()  # Fetch categories
    from_person_values = Transactions.objects.filter(user_code=user_code).values_list('from_person', flat=True).distinct()
    to_person_values = Transactions.objects.filter(user_code=user_code).values_list('to_person', flat=True).distinct()
    mode_values = Transactions.objects.filter(user_code=user_code).values_list('mode', flat=True).distinct()

    # Pagination
    
    # Form handling for adding transactions
    if request.method == 'POST':
        print("POST Data Received:", request.POST) 
        form = TransactionsForm(request.POST)
        if form.is_valid():
            receipt = form.save(commit=False)
            receipt.user_code = user_code  # Assign the logged-in user's code
            receipt.save()
            return JsonResponse({
                "message": "Receipt added successfully!",
                "receipt": {
                    "date": str(receipt.date),
                    "from_person": receipt.from_person,
                    "to_person": receipt.to_person,
                    "amount": str(receipt.amount),
                    "mode": receipt.mode,
                    "reason": receipt.reason,
                    "user_code": receipt.user_code,
                    
                }
            }, status=201)
        else:
            print("Form Errors:", form.errors)  # Print validation errors
            return JsonResponse({"errors": form.errors}, status=400)

    # Render the transactions with pagination and search query
    return render(request, 'atransactions.html', {
        'form': TransactionsForm(),
        'mode_values': mode_values, 
        'category_values': category_values,
        'transactions': transactions,  # Paginated transactions
        'search_query': search_query,  # Send search query back to template
        'from_person_values': from_person_values,
        'to_person_values': to_person_values,
    })
