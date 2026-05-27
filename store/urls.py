from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.login),
    path('home/',views.home),
    path('register/',views.register),
    path('login/',views.login),
    path('add_product/',views.add_product),
    path('seller_products/',views.seller_products),
    path('delete_product/<int:id>/',views.delete_product),   
    path('edit_product/<int:id>/', views.edit_product),
    path('user_view_pro/',views.user_view_pro),
    path('user_product_details/<int:id>/',views.user_product_details),
    path('add_to_cart/<int:id>/', views.add_to_cart),   
    path('view_cart/',views.view_cart),
    path('order_items/',views.order_items),
    path('seller_orders/',views.seller_orders),
    path('payment/',views.payment),
    path('seller_dashboard/',views.seller_dashboard),
    path('admin_dashboard/',views.admin_dashboard),
    path('admin_user/',views.admin_user),
    path('review/',views.review),
    path('admin_review/',views.admin_review),
    path('logout/',views.logout)
    ]