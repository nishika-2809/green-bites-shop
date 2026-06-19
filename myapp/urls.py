from django.urls import path
from myapp import views

urlpatterns=[
    path('home/',views.home,name='home'),
    path('contact/',views.contact,name='contact'),
    path('savedata/',views.savedata,name='savedata'),
    path('cart/',views.cart,name='cart'),
    path('cartdata/',views.cartdata,name='cartdata'),
    path('shop/',views.shop,name='shop'),
    path('singlepage/',views.singlepage,name='singlepage'),
    path('singlepage/<int:dataid>/',views.singlepage,name='singlepage'),
    path('',views.login,name='login'),
    path('signup/',views.signup,name='signup'),
    path('userlogin/',views.userlogin,name='userlogin'),
    path('logout/',views.logout,name='logout'),
    path('checkout/',views.checkout,name='checkout'),
    path('checkoutdata/',views.checkoutdata,name='checkoutdata'),
    path('carttable/',views.carttable,name='carttable'),
    path('Cartdelete/<int:dataid>/',views.Cartdelete,name='Cartdelete'),
    path('bill/', views.bill, name='bill'),
    path('aboutus/', views.aboutus, name='aboutus'),
   


]