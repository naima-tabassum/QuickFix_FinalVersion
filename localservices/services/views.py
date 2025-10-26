from django.shortcuts import render, redirect
from .models import Provider, Service
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from django.shortcuts import redirect
from django.shortcuts import render
from .models import Provider  

@login_required
def home(request):
    services = Service.objects.all()  # Get all services
    return render(request, 'home.html', {'services': services})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

@login_required
def add_to_cart(request, provider_id):
    provider_ids = request.session.get('cart', [])
    if str(provider_id) not in provider_ids:
        provider_ids.append(str(provider_id))
        request.session['cart'] = provider_ids
    return redirect('home')



@login_required
def cart(request):
    provider_ids = request.session.get('cart', [])
    providers = Provider.objects.filter(id__in=provider_ids)
    total = sum(p.price for p in providers)

    return render(request, 'cart.html', {
        'cart_items': providers,
        'total': total
    })


@login_required
def cart_view(request):
    cart = request.session.get('cart', [])
    providers = Provider.objects.filter(id__in=cart)

    total_cost = sum(provider.price for provider in providers)

    return render(request, 'cart.html', {
        'cart_items': providers,
        'total_cost': total_cost
    })

@login_required
def remove_from_cart(request, provider_id):
    if request.method == "POST":
        cart = request.session.get('cart', [])
        provider_id = str(provider_id)  
        if provider_id in cart:
            cart.remove(provider_id)
            request.session['cart'] = cart
    return redirect('cart')


@login_required
def service_list(request):
    services = Provider.objects.values_list('service', flat=True).distinct()
    return render(request, 'service_list.html', {'services': services})

@login_required
def providers_by_service(request, service_id):
    service = Service.objects.get(id=service_id)
    providers = Provider.objects.filter(service=service)

    # Get list of provider IDs in the cart
    cart_ids = request.session.get('cart', [])
    cart_ids = [int(id) for id in cart_ids]

    # Mark each provider as available or not based on cart
    for provider in providers:
        if provider.id in cart_ids:
            provider.available = False 
        else:
            provider.available = True

    return render(request, 'providers.html', {
        'providers': providers,
        'selected_service': service.name
    })

@login_required
def confirm_address(request):
    return render(request, 'confirm_address.html')

from django.shortcuts import render, redirect
from .models import Provider
from django.contrib.auth.decorators import login_required


@login_required
def confirm_details(request):
    cart = request.session.get('cart', [])
    providers = Provider.objects.filter(id__in=cart)

    if request.method == 'POST':
        bookings = []

        for provider in providers:
            day = request.POST.get(f'day_{provider.id}')
            time = request.POST.get(f'time_{provider.id}')
            bookings.append({
                'name': provider.name,
                'service': provider.service.name,
                'day': day,
                'time': time
            })

        # Clear the cart after confirming
        request.session['cart'] = []

        return render(request, 'confirmation_success.html', {
            'bookings': bookings
        })

    return render(request, 'confirm_details.html', {
        'cart_items': providers
    })


@login_required
def submit_confirmation(request):
    if request.method == 'POST':
        address = request.POST.get('user_address')
        cart_ids = request.session.get('cart', [])
        providers = Provider.objects.filter(id__in=cart_ids)

        for provider in providers:
            day = request.POST.get(f'day_{provider.id}')
            time = request.POST.get(f'time_{provider.id}')
            print(f"For {provider.name}, Date: {day}, Time: {time}")

        # You can save this data in a model later if you want
        return render(request, 'confirmation_success.html', {'address': address})

    return redirect('home')

@login_required
def about(request):
    return render(request, 'about.html')

@login_required
def contact(request):
    return render(request, 'contact.html')

