from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse, HttpResponse
from .forms import UserForm, CompanyForm, TransactionsForm
from .models import User, Company, Transactions
from openpyxl import Workbook
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib.auth.decorators import login_required
import random
import string
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Transactions
from .forms import TransactionsForm