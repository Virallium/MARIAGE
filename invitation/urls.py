from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('dashboard/', views.dashboard, name='admin_dashboard'),

    # Tables
    path('admin/tables/', views.list_tables, name='list_tables'),
    path('admin/tables/creer/', views.create_table, name='create_table'),
    path('admin/tables/<int:pk>/modifier/', views.modify_table, name='modify_table'),
    path('admin/tables/<int:pk>/supprimer/', views.delete_table, name='delete_table'),

    # Invitations
    path('admin/invitations/', views.list_invitations, name='list_invitations'),
    path('admin/admin/invitations/creer/', views.create_invitation, name='create_invitation'),
    path('admin/invitations/<int:pk>/modifier/', views.modify_invitation, name='modify_invitation'),
    path('admin/invitations/<int:pk>/supprimer/', views.delete_invitation, name='delete_invitation'),
    path('invitations/<uuid:uuid>/', views.invitation, name='invitation'),
    # path('invitations/pdf/<uuid:uuid>/', views.conversion_pdf, name='conversion_pdf'),

    # Invités
    path('admin/invites/', views.list_invites, name='list_invites'),
    path('admin/invites/creer/', views.create_invite, name='create_invite'),
    path('admin/invites/<int:pk>/modifier/', views.modify_invite, name='modify_invite'),
    path('admin/invites/<int:pk>/supprimer/', views.delete_invite, name='delete_invite'),

    path('', views.home, name="home")
]