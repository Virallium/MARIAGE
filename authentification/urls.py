from django.urls import path
from . import views
urlpatterns = [
    path('login/', views.loginAdmin, name='login_admin'),
    path('logout/', views.logoutAdmin, name='logout_admin'),
]
