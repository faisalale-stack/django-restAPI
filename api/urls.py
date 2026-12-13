from django.urls import path
from . import views

urlpatterns = [

    path('products/',views.ProductListAPIView.as_view()),
    #path('products/',views.product_list),

    path('products/<int:product_id>/', views.ProductDetailAPIView.as_view()),
    #path('products/<int:pk>/',views.product_detail),

    path('products/info/',views.product_info),
    path('orders/',views.OrderListAPIView.as_view()),  
]
