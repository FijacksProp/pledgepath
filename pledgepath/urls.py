from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create_pledge, name='create_pledge'),
    path('delete/<int:pledge_id>/', views.delete_pledge, name='delete_pledge'),
    path('login/', views.PledgeLoginView.as_view(), name='login'),
    path('logout/', views.PledgeLogoutView.as_view(), name='logout'),
    path('signup/', views.signup, name='signup'),
]
