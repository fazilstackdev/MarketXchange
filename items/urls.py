from django.urls  import  path
from rest_framework.urls import app_name

from.import views

app_name='item'


urlpatterns=[
    path('item',views.item,name='item'),
path('new',views.new,name='new'),
path('<int:pk>/',views.detail,name='detail'),
path("<int:pk>/delete/",views.delete,name='delete'),
path('<int:pk>/edit/',views.edit,name='edit'),

]
