from django.contrib.auth import views as auth_views
from django.contrib import admin
from django.urls import path
from services import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('register/', views.register, name='register'),
    path('add/<int:provider_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('remove/<int:provider_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('home/', views.home, name='home'),
    path('services/<int:service_id>/', views.providers_by_service, name='providers_by_service'),
    path('confirm/', views.confirm_address, name='confirm_address'),  
    path('confirm-details/', views.confirm_details, name='confirm_details'),
    path('submit-confirmation/', views.submit_confirmation, name='submit_confirmation'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

]
