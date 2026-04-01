from django.urls import path
from .views import *

urlpatterns = [
     path('', sign_in, name='sign_in'),
    path('adduser/', add_user, name='add_user'),
    path('sign_out/', sign_out, name='sign_out'),
      path('export/', export_transactions_to_excel, name='export_transactions'),
     path('users/', user_list, name='user_list'),
     path('set-user-code/', set_user_code, name='set_user_code'),
    path('transactions/', transactions, name='transactions'),
    path('atransactions/', atransactions, name='atransactions'),
     path('update_transaction/', update_transaction, name='update_transaction'),
    path('toggle-activation-status/<int:user_id>/', toggle_activation_status, name='toggle_activation_status'),
     path('delete_transaction/', delete_transaction, name='delete_transaction'),
    
    
]
