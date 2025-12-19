from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
   path('',views.index),
   path('reg_view',views.reg_view,name='reg_view'),
   path('login_view',views.login_view,name='login_view'),
   path('admin_home',views.admin_home,name='admin_home'),
   path('users', views.view_total_users, name='view_total_users'),
   path('medicines', views.view_total_medicines, name='view_total_medicines'),
   path('manage-medicines', views.manage_medicines, name='manage_medicines'),
   path('medicines/add/', views.add_medicine, name='add_medicine'),
   path('medicines/edit/<int:pk>/', views.edit_medicine, name='edit_medicine'),
   path('medicines/delete/<int:pk>/', views.delete_medicine, name='delete_medicine'),
   path('prescriptions/pending/', views.view_pending_prescriptions, name='view_pending_prescriptions'),
   path('prescriptions/approve/<int:pk>/', views.approve_prescription, name='approve_prescription'),
   path('prescriptions/reject/<int:pk>/', views.reject_prescription, name='reject_prescription'),
   path('orders', views.view_total_orders, name='view_total_orders'),
   path('prescriptions', views.verify_prescriptions, name='verify_prescriptions'),
   path('prescriptions/approve/<int:pk>/', views.approve_prescription, name='approve_prescription'),
   path('prescriptions/reject/<int:pk>/', views.reject_prescription, name='reject_prescription'),
   path('orders', views.view_orders, name='view_orders'),
   path('orders/update/<int:order_id>/', views.update_order_status, name='update_order_status'),
   path('user_home',views.user_home,name='user_home'),
   path('medicines/', views.display_medicines, name='display_medicines'),
   path('medicines/search/', views.search_medicines, name='search_medicines'),
   path('view_cart/', views.view_cart, name='view_cart'),
   path('cart/add/<int:med_id>/', views.add_to_cart, name='add_to_cart'),
   path('cart/update/<int:cart_id>/', views.update_cart_quantity, name='update_cart_quantity'),
   path('cart/remove/<int:cart_id>/', views.remove_from_cart, name='remove_from_cart'),
   path('order/place/', views.place_order, name='place_order'),
   path('prescription/upload/', views.upload_prescription, name='upload_prescription'),
   path('place_order/', views.place_order, name='place_order'),
   path('order_history/', views.order_history, name='order_history'),
   path('update_order_status/<int:order_id>/<str:status>/', views.update_order_status, name='update_order_status'),
   path('make_payment/<int:order_id>/', views.make_payment, name='make_payment'),

   
  
   

  
]