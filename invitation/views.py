from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Sum
from django.db.models import F
from django.db import transaction

from .models import Table, Invitation, Invites
from .forms import TableForm, InvitationForm, InvitesForm

# ---------------------------------------------------------------------------
# Permissions utilisées (créées automatiquement par Django pour chaque modèle) :
#   <app>.view_<modèle>   -> consulter
#   <app>.add_<modèle>    -> créer
#   <app>.change_<modèle> -> modifier
#   <app>.delete_<modèle> -> supprimer
# Ici <app> = 'invitation' et les modèles sont : table, invitation, invites.
# Si vos modèles sont dans une autre app, remplacez 'invitation.' partout.
# ---------------------------------------------------------------------------


# ============================== DASHBOARD ==============================
@login_required(login_url='login_admin')
def dashboard(request):
    if not request.user.is_staff:
        return redirect('login_admin')

    context = {
        'tables': Table.objects.order_by('capacite')[:10],
        'invitations': Invitation.objects.select_related('idInvites', 'idTable').order_by('type_invitation')[:10],
        'invites': Invites.objects.order_by('categorie')[:10],
        'total_tables': Table.objects.count(),
        'total_invitations': Invitation.objects.count(),
        'total_invites': Invites.objects.count(),
        'total_places': Table.objects.aggregate(total=Sum('capacite'))['total'] or 0,
    }
    return render(request, 'admin/auth/dashboard.html', context)


# ================================ TABLES ================================
@login_required(login_url='login_admin')

def list_tables(request):
    if not request.user.is_staff:
        return redirect('login_admin')
    tables = Table.objects.all().order_by('capacite')
    return render(request, 'admin/auth/list_tables.html', {'tables': tables})


@login_required(login_url='login_admin')
def create_table(request):
    if not request.user.is_staff:
        return redirect('login_admin')
    if request.method == 'POST':
        form = TableForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'La table a été créée avec succès.')
            return redirect('list_tables')
        else:
            form.add_error(None, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = TableForm()
    return render(request, 'admin/auth/create_table.html', {'form': form})


@login_required(login_url='login_admin')
def modify_table(request, pk):
    if not request.user.is_staff:
        return redirect('login_admin')
    table = get_object_or_404(Table, pk=pk)
    if request.method == 'POST':
        form = TableForm(request.POST, instance=table)
        if form.is_valid():
            form.save()
            return redirect('list_tables')
    else:
        form = TableForm(instance=table)
    return render(request, 'admin/auth/modify_table.html', {'form': form})


@login_required(login_url='login_admin')
@require_POST
def delete_table(request, pk):
    if not request.user.is_staff:
        return redirect('login_admin')
    table = get_object_or_404(Table, pk=pk)
    table.delete()
    messages.success(request, 'La table a été supprimée avec succès.')
    return redirect('list_tables')


# ============================== INVITATIONS ==============================
@login_required(login_url='login_admin')
def list_invitations(request):
    if not request.user.is_staff:
        return redirect('login_admin')
    invitations = Invitation.objects.select_related('idInvites', 'idTable').order_by('type_invitation')
    return render(request, 'admin/auth/list_invitations.html', {'invitations': invitations})

@login_required(login_url='login_admin')
def create_invitation(request):
    if not request.user.is_staff:
        return redirect('login_admin')
    if request.method == 'POST':
        form = InvitationForm(request.POST)
        if form.is_valid():
            table = form.cleaned_data['idTable']
            besoin = 2 if form.cleaned_data['type_invitation'] == 'Couple' else 1
            if table.capacite < besoin:
                form.add_error('idTable', f"Table pleine : il reste {table.capacite} place(s), il en faut {besoin}.")
            else:
                form.save()
                table.capacite -= besoin
                table.save()
                messages.success(request, "L'invitation a été créée avec succès.")
                return redirect('list_invitations')
        else:
            form.add_error(None, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = InvitationForm()
    return render(request, 'admin/auth/create_invitation.html', {'form': form})
    
@login_required(login_url='login_admin')
def modify_invitation(request, pk):
    if not request.user.is_staff:
        return redirect('login_admin')
    invitation = get_object_or_404(Invitation, pk=pk)
    if request.method == 'POST':
        form = InvitationForm(request.POST, instance=invitation)
        if form.is_valid():
            form.save()
            return redirect('list_invitations')
    else:
        form = InvitationForm(instance=invitation)
    return render(request, 'admin/auth/modify_invitation.html', {'form': form})


@login_required(login_url='login_admin')
@require_POST
def delete_invitation(request, pk):
    if not request.user.is_staff:
        return redirect('login_admin')
    invitation = get_object_or_404(Invitation, pk=pk)

    # places à rendre : Couple = 2, Singleton = 1
    places = 2 if invitation.type_invitation == 'Couple' else 1

    with transaction.atomic():  # tout réussit ou rien n'est modifié
        Table.objects.filter(pk=invitation.idTable_id).update(capacite=F('capacite') + places)
        invitation.delete()

    messages.success(request, "L'invitation a été supprimée avec succès.")
    return redirect('list_invitations')
# ================================ INVITÉS ================================
@login_required(login_url='login_admin')
def list_invites(request):
    if not request.user.is_staff:
        return redirect('login_admin')
    invites = Invites.objects.all().order_by('categorie')
    return render(request, 'admin/auth/list_invites.html', {'invites': invites})


@login_required(login_url='login_admin')
def create_invite(request):
    if not request.user.is_staff:
        return redirect('login_admin')
    if request.method == 'POST':
        form = InvitesForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'La table a été créée avec succès.')
            return redirect('list_invites')
        else:
            form.add_error(None, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = InvitesForm()
    return render(request, 'admin/auth/create_invite.html', {'form': form})


@login_required(login_url='login_admin')
def modify_invite(request, pk):
    if not request.user.is_staff:
        return redirect('login_admin')
    invite = get_object_or_404(Invites, pk=pk)
    if request.method == 'POST':
        form = InvitesForm(request.POST, instance=invite)
        if form.is_valid():
            form.save()
            return redirect('list_invites')
    else:
        form = InvitesForm(instance=invite)
    return render(request, 'admin/auth/modify_invite.html', {'form': form})


@login_required(login_url='login_admin')
@require_POST
def delete_invite(request, pk):
    if not request.user.is_staff:
        return redirect('login_admin')
    invite = get_object_or_404(Invites, pk=pk)
    invite.delete()
    messages.success(request, "L'invité a été supprimé avec succès.")
    return redirect('list_invites')


# ============================== PAGES PUBLIQUES ==============================
def invitation(request, uuid):
    invitation = get_object_or_404(
        Invitation.objects.select_related('idInvites', 'idTable'),
        uuid=uuid,
    )
    return render(request, 'pages/invitation.html', {'invitation': invitation})


def handle_page_not_found(request, exception):
    return render(request, 'pages/404.html', status=404)


def home(request):
    return render(request, 'pages/index.html')

# def conversion_pdf(request):
# def conversion_pdf(request, uuid):
    
#     return