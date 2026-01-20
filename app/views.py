from django.shortcuts import render, redirect, get_object_or_404
from .models import Recipe
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

@login_required(login_url='login')
def recipes(request):
    if request.method == 'POST':
        Recipe.objects.create(
            user=request.user,
            day=request.POST.get('day'),
            name=request.POST.get('name'),
            description=request.POST.get('description'),
        )
        return redirect('recipes')

    recipes = Recipe.objects.filter(user=request.user)

    search = request.GET.get('search')
    if search:
        recipes = recipes.filter(day__icontains=search)

    return render(request, 'recipe.html', {'recipes': recipes})

@login_required(login_url='login')
def update_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id, user=request.user)

    if request.method == 'POST':
        recipe.day = request.POST.get('day')
        recipe.name = request.POST.get('name')
        recipe.description = request.POST.get('description')
        recipe.save()
        return redirect('recipes')

    return render(request, 'update_recipe.html', {'recipe': recipe})

@login_required(login_url='login')
def delete_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id, user=request.user)
    recipe.delete()
    return redirect('recipes')

def login_page(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        if user:
            login(request, user)
            return redirect('recipes')
        messages.error(request, "Invalid credentials")

    return render(request, "login.html")

def register_page(request):
    if request.method == "POST":
        if User.objects.filter(username=request.POST.get('username')).exists():
            messages.error(request, "Username already exists")
        else:
            user = User.objects.create_user(
                username=request.POST.get('username'),
                password=request.POST.get('password')
            )
            messages.success(request, "Account created")
            return redirect('login')

    return render(request, "register.html")

def custom_logout(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def pdf(request):
    recipes = Recipe.objects.filter(user=request.user)
    return render(request, 'pdf.html', {'recipes': recipes})
