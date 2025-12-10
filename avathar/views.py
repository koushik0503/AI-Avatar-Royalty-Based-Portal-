from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .forms import AvatarForm
from .models import Avatar


# Create your views here.
def hello(request):
    return render(request, "index.html")

def dashboard(request):
    if request.method == 'POST':
        form = AvatarForm(request.POST, request.FILES)
        if form.is_valid():
            avatar = form.save(commit=False)
            avatar.creator = request.user
            avatar.save()
            return redirect('dashboard')
    else:
        form = AvatarForm()
    my_avatars = Avatar.objects.filter(creator=request.user)
    avatars = Avatar.objects.all()
    return render(request, 'dashboard.html', {
        'form': form,
        'my_avatars': my_avatars,
        'avatars': avatars,
    })

def showcase(request):
    avatars = Avatar.objects.all()
    return render(request, 'showcase.html', {'avatars': avatars})
def requests_marketplace(request):
    return render(request, "requests.html")

def community(request):
    return render(request, "community.html")

def ai_tools(request):
    return render(request, "ai-tools.html")

def login_view(request):
    return render(request, "login.html")

def register_view(request):
    error = None
    success = None
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if User.objects.filter(username=username).exists():
            error = 'Username already exists.'
        elif password1 != password2:
            error = 'Passwords do not match.'
        elif len(password1) < 6:
            error = 'Password must be at least 6 characters.'
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            user.save()
            return redirect('login')
    return render(request, "register.html", {'error': error, 'success': success})

def admin_dashboard_view(request):
    return render(request, "admin_dashboard.html")

from django.contrib.auth import logout
def logout_view(request):
    logout(request)
    return redirect('login')


def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        login_type = request.POST.get('login_type', 'user')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if login_type == 'admin' and not user.is_staff:
                error = 'Not an admin account.'
            else:
                login(request, user)
                if login_type == 'admin':
                    return redirect('admin_dashboard')
                else:
                    return redirect('dashboard')
        else:
            error = 'Invalid username or password.'
    return render(request, "login.html", {'error': error})



from django.contrib.auth.decorators import login_required

@login_required
def admin_dashboard_view(request):
    if not request.user.is_staff:
        return redirect('dashboard')
    users = User.objects.all()
    return render(request, "admin_dashboard.html", {'users': users})

def save_avathars_view(request):
    from .forms import AvatarForm
    if request.method == 'POST':
        form = AvatarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = AvatarForm()
    return render(request, 'save_avathars.html', {'form': form})