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
    def clean(self):
        cleaned= super().clean()
        description =(cleaned.get(k) for k in ('description'))
        if description:
            doublons = Table.objects.filter(description__iexact=description)
            if self.instance.pk:
                doublons = doublons.exclude(pk=self.instance.pk)
            if doublons.exists():
                raise forms.ValidationError("Une table avec la même description existe déjà.")
        return cleaned
        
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
    def clean(self):
        cleaned= super().clean()
        nom, postnom,prenom =(cleaned.get(k) for k in ('nom', 'postnom', 'prenom'))
        if nom and postnom and prenom:
            doublons = Invites.objects.filter(nom__iexact=nom, postnom__iexact=postnom, prenom__iexact=prenom)
            if self.instance.pk:
                doublons = doublons.exclude(pk=self.instance.pk)
            if doublons.exists():
                raise forms.ValidationError("Un invité avec le même nom, postnom et prénom existe déjà.")
        return cleaned