from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from .forms import CreateUserForm,ProfileUpdateForm,UserUpdateForm,ProductForm,OrderForm
from .models import Product,Order
from django.contrib.auth.decorators import login_required
from .models import Profile
from django.contrib.auth.models import User
from django.contrib import messages
# Home Pages


@login_required

def index(request):

    order = Order.objects.filter(staff=request.user)
    product = Product.objects.all()
    items_count = Product.objects.all().count()
    workers_count = User.objects.all().count()
    order_count = Order.objects.all().count()
    
    
    if request.method == 'POST':
        form = OrderForm(request.POST)

        if form.is_valid():
            instance = form.save(commit=False)
            instance.staff = request.user
            instance.save()
            return redirect('home')

    else:
        form = OrderForm()

    context = {
        'order': order,
        'form': form,
        'product': product,
        'order_count': order_count,
        'workers_count':workers_count,
        'items_count':items_count,
    }

    return render(request, 'index.html', context)

@login_required
def staff(request):
    
    workers = User.objects.all()
    items_count = Product.objects.all().count()
    workers_count = User.objects.all().count()
    order_count = Order.objects.all().count()
   
    
    context = {
        'workers':workers,
        'workers_count':workers_count,
        'order_count':order_count,
        'items_count':items_count,
    }
    
    
    return render(request, 'staff.html',context)

@login_required
def staff_detail(request, pk):
    staff = User.objects.get(id=pk)

    context = {
        'staff': staff
    }

    return render(request, 'staff_detail.html', context)

@login_required
def product(request):
    
     
     if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            product_name = form.cleaned_data.get('name')
            messages.success(request, f'{product_name} has been added')
            return redirect('product')

     else:
        form = ProductForm()
        
        
     # items = Product.objects.raw('SELECT * FROM dashboard_product')

     items = Product.objects.all()
     items_count = items.count()
     workers_count = User.objects.all().count()
     order_count = Order.objects.all().count()
     context = {
        'items': items,
        'items_count': items_count,
        'form': form,
        'workers_count': workers_count,
        'order_count': order_count,
    }

     return render(request, 'product.html', context)
 
@login_required
def order(request):
    
    order =Order.objects.all()
    order_count = order.count()
    workers_count = User.objects.all().count()
    items_count = Product.objects.all().count()
    context = {
        'order': order,
        'order_count': order_count,
        'workers_count':workers_count,
        'items_count':items_count,
    }
    
    return render(request, 'order.html',context)


# Register

def register(request):

    if request.method == 'POST':
        form = CreateUserForm(request.POST)

        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f' Account has been created for{username}. Contionue to login')
            return redirect('login')

    else:
        form = CreateUserForm()

    context = {
        'form': form
    }

    return render(request, 'register.html', context)


# Login

def LoginView(request):

    form = AuthenticationForm()

    if request.method == 'POST':

        form = AuthenticationForm(data=request.POST)

        if form.is_valid():

            user = form.get_user()
            login(request, user)

            return redirect('home')

    context = {
        'form': form
    }

    return render(request, 'login.html', context)


# Logout

def LogoutViews(request):

    logout(request)

    return redirect('login')


# Profile 

def profile(request):
    return render(request, 'profile.html')

def profile_update(request):

    profile, created = Profile.objects.get_or_create(
        staff=request.user
    )

    if request.method == 'POST':

        u_form = UserUpdateForm(
            request.POST,
            instance=request.user
        )

        p_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()

            return redirect('profile')

    else:

        u_form = UserUpdateForm(instance=request.user)

        p_form = ProfileUpdateForm(instance=profile)

    context = {
        'u_form': u_form,
        'p_form': p_form,
    }

    return render(request, 'profile_update.html', context)



@login_required(login_url='user-login')

def product_edit(request, pk):
    item = Product.objects.get(id=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('product')
    else:
        form = ProductForm(instance=item)
    context = {
        'form': form,
    }
    return render(request, 'products_edit.html', context)


@login_required(login_url='user-login')

def product_delete(request, pk):
    item = Product.objects.get(id=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('product')
    context = {
        'item': item
    }
    return render(request, 'products_delete.html', context)



