from django import forms
from .models import Table, Invitation, Invites

class TableForm(forms.ModelForm):
    class Meta:
        model = Table
        fields = ['description', 'capacite']
        widgets = {
            'description': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Nom de la table",
            }),
            'capacite': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': "Capacité de la table",
            }),
        }
        
class InvitationForm(forms.ModelForm):
    class Meta:
        model = Invitation
        fields = ['type_invitation', 'idInvites', 'idTable']
        widgets = {
            'type_invitation': forms.Select(attrs={
                'class': 'form-control',
            }),
            'idInvites': forms.Select(attrs={
                'class': 'form-control',
            }),
            'idTable': forms.Select(attrs={
                'class': 'form-control',
            }),
        }
        
class InvitesForm(forms.ModelForm):
    class Meta:
        model = Invites
        fields = ['nom', 'postnom', 'prenom', 'categorie']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Nom",
            }),
            'postnom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Postnom",
            }),
            'prenom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Prénom",
            }),
            'categorie': forms.Select(attrs={
                'class': 'form-control',
            }),
        }