from django.urls import path
from .import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('', views.dashboard, name='dashboard'),

    # activate link create
    path('activate/<uidb64>/<token>', views.activate, name='activate'),
    #  forget password
    path('forgetPassword/', views.forgetPassword, name='forgetPassword'),
    # resetpassword_validate
    path('resetPassword_validate/<uidb64>/<token>/', views.resetPassword_validate, name='resetPassword_validate'),
    # reset password
    path('resetPassword/', views.resetPassword, name='resetPassword'),
]
