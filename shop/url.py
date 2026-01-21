from django.urls import path
from . import views
urlpatterns = [
         path('category/',views.index),
         path('products/',views.products),
         path("product/<int:id>/",views.product_list),
         path("product-details/<int:id>/",views.product_details),
         path("fav-add/",views.add_fav),
         path("fav/",views.get_fav),
         path("fav-delete/<int:id>/",views.del_fav),
         path("cart-add/",views.add_cart),
         path("carts/",views.get_cart),
         path("cart-delete/<int:id>/",views.del_cart),


]