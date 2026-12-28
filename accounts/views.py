from django.shortcuts import render ,redirect
from django.contrib.auth import authenticate, login , logout 
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.decorators.http import require_POST
from django.views.decorators.debug import sensitive_post_parameters, sensitive_variables
from django.views.decorators.cache import never_cache



@sensitive_post_parameters('password')
@sensitive_variables('password')
@never_cache
def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    error = None

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            error = 'Username or password is incorrect.'

    return render(request, 'accounts/login.html', {'error': error})

@require_POST
@login_required
def logout_view(request):
   
    logout(request)

    return redirect('/')    

def signup_view(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = UserCreationForm(request.POST)

            if form.is_valid():
                form.save()

                username = form.cleaned_data['username']
                password = form.cleaned_data['password1']

                user = authenticate(
                    request,
                    username=username,
                    password=password
                )

                if user is not None:
                    login(request, user)
                    return redirect('/')

        else:
            form = UserCreationForm()

        context = {'form': form}
        return render(request, 'accounts/signup.html', context)

    else:
        return redirect('/')
