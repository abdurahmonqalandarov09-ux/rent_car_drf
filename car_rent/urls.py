from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import *

urlpatterns = [
    path('registration/', RegisterationAPIView.as_view(), name='reg'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # path('cars/', CarReadAPIView.as_view(), name='cars'),
    path('create_read/', CarCreateReadAPIView.as_view(), name='car_create'),
    path('cars/<int:id>/', CarUpdateDeleteAPIView.as_view(), name='car_update_delete'),
    path('rentals/', RentalCreateGetAPIView.as_view(), name='rentals'),
    path('rentals/<int:pk>/', RentalDetailAPIView.as_view(), name='rental_detail'),
]