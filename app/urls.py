"""project URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('',views.home),
    path('login',views.login),
    path('s_log',views.login),
    path('admin',views.admin),
    path('register',views.register),
    path('admin_view_users',views.users),
    path('complaints',views.complaints),
    path('branch_reg',views.branch_reg),
    path('notifications',views.notification),
    path('branch_update/<id>',views.branch_update),
    path('branch_delete/<id>',views.branch_delete),
    path('bank',views.bank),
    path('bank_user',views.bank_user),
    path('noti_delete/<id>',views.noti_delete),
    path('user_home',views.user_home),
    path('view_user',views.view_user),
    path('user_complaint',views.user_complaint),
    path('send_reply/<id>',views.send_reply),
    path('transaction_history',views.trans_history),
    path('admin_trans_history/<id>',views.admin_trans_history),
    path('bank_view_noti',views.bank_view_noti),
    path('user_balance',views.user_balance),
    path('bank_deposit/<id>',views.bank_deposit),
    path('bank_withdrawal/<id>',views.bank_withdrawal),
    path('bank_account/<id>',views.bank_account),
    path('requests/',views.data),
    path('s_log/',views.s_log)


    

]
