from .import views 
from .import views as user_view
from .import views as auth_view
from django.urls import path


urlpatterns = [
    path('home',views.index,name='home'),
    path('staff',views.staff, name='staff'),
    path('staff/detail/<int:pk>/',views.staff_detail, name='staff_detail'),
    path('product',views.product, name='product'),
    path('order',views.order, name='order'),
      path('product/delete/<int:pk>/', views.product_delete,name='product-delete'),
  
    path('product/edit/<int:pk>/', views.product_edit, name='product-edit'),

    #    User Section
    
    path('register/',user_view.register, name='register'),
    path('',auth_view.LoginView, name='login'),
    path('logout/',auth_view.LogoutViews, name='logout'),
      path('profile/',user_view.profile, name='profile'),
      path('profile_update/',views.profile_update, name='profile_update'),
      
    
]