
from django.urls import path,include
from . import views

urlpatterns = [
path('',views.home,name='home'),
path('about/',views.about,name='about'),
path('index/', views.index, name='index'),
path('calculator/', views.calculator, name='calculator')
] 