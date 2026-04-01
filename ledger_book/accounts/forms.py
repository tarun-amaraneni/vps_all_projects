from django import forms
from .models import User

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name', 'email', 'phone', 'pan', 'aadhar']

        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your address'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Enter your phone number'}),
            'pan': forms.TextInput(attrs={'placeholder': 'Enter your PAN number'}),
            'aadhar': forms.TextInput(attrs={'placeholder': 'Enter your Aadhar number'}),
        }
from django import forms
from .models import Company

from django import forms
from .models import Company, User

class CompanyForm(forms.ModelForm):
    user_code = forms.ModelChoiceField(
        queryset=User.objects.all(),
        label="User Code",
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Company
        fields = ['user_code', 'company_name', 'address', 'phone_no', 'gst_no', 'email']
# forms.py
# forms.py
from django import forms
from .models import Transactions

# forms.py
from django import forms
from .models import *

class TransactionsForm(forms.ModelForm):
    mode = forms.CharField(required=True) 
    class Meta:
        model = Transactions
        fields = ['date', 'from_person', 'to_person', 'amount', 'mode', 'reason']
