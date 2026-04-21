
from django.urls import path
from login import views
from django.views.generic import RedirectView

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', views.index),
    path('login/', views.login),
    path('add_user/', views.add_user),
    path('add_role/', views.add_role),
    path('users/', views.users),
    path('roles/', views.roles), 
    path('logout/', views.logout_view),
]
