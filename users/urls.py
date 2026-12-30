from django.urls import path, re_path
from users import views  # Asegúrate de importar tus vistas

urlpatterns = [
    path('login/', views.LoginView.as_view(), name='login'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('users/create/', views.UserCreate.as_view()),
]