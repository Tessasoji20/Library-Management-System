"""
URL configuration for library project.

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
from books import views
app_name = 'books'
urlpatterns = [
    # path('', views.home, name='home'),
    path('',views.Home.as_view(),name='home'),
    #path('addbooks',views.Add_books, name='add_books'),
    path('addbooks',views.Addbooks.as_view(),name='add_books'),
    # path('viewbooks',views.View_books, name='view_books'),
    path('viewbooks',views.Viewbooks.as_view(),name='view_books'),
    # path('details/<int:i>',views.details, name='details'),
    path('details/<int:i>', views.Details.as_view(), name='details'),
    # path('delete/<int:i>', views.delete, name='delete'),
    path('delete/<int:i>', views.Delete.as_view(), name='delete'),
    #path('edit/<int:i>', views.edit, name='edit'),
    path('edit/<int:i>', views.Edit.as_view(), name='edit'),
    # path('search', views.search, name='search'),
    path('search',views.Search.as_view(),name='search'),
]
