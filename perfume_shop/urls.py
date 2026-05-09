"""
URL configuration for perfume_shop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from store import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Customer pages
    path('', views.home, name='home'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('cart/add/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('cart/remove/<int:pk>/', views.remove_from_cart, name='remove_from_cart'),

    # Owner login
    path('login/', views.owner_login, name='owner_login'),
    path('logout/', views.owner_logout, name='owner_logout'),

    # Owner dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/add/', views.add_product, name='add_product'),
    path('dashboard/edit/<int:pk>/', views.edit_product, name='edit_product'),
    path('dashboard/delete/<int:pk>/', views.delete_product, name='delete_product'),
    path('dashboard/category/add/', views.add_category, name='add_category'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
