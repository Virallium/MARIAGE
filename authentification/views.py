from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.http import require_POST
from .forms import LoginForm

def loginAdmin(request):
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if not user:
                form.add_error(None, 'Nom d\'utilisateur ou mot de passe incorrect.')
            elif not user.is_staff:
                form.add_error(None, 'Vous n\'avez pas la permission d\'accéder à cette page.')
            else:
                login(request, user)
                return redirect('admin_dashboard')
            
    else:
        form = LoginForm()    
    return render(request, 'admin/auth/login.html',{'form': form})



@require_POST
def logoutAdmin(request):
    logout(request)
    return redirect('login_admin')