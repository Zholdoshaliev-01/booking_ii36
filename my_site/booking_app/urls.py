from rest_framework import routers
from .views import (UserProfileListAPIView, UserProfileDetailAPIView, CityListAPIView, CityDetailAPIView, HotelListAPIView, HotelDetailAPIView, RegisterView, LoginView, LogoutView,
                    RoomListAPIView, RoomDetailAPIView, BookingViewSet, ReviewListAPIView, ReviewDetailAPIView, ReviewCreateAPIView, HotelCreateAPIView, HotelEditAPIView, RoomCreateAPIView, RoomEditAPIView)
from django.urls import path, include


router = routers.SimpleRouter()

router.register(r'booking', BookingViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='user_register'),
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='user_logout'),

    path('cities/', CityListAPIView.as_view(), name='city-list'),
    path('cities/<int:pk>/', CityDetailAPIView.as_view(), name='city-detail'),
    path('hotel/', HotelListAPIView.as_view(), name='hotel-list'),
    path('hotel/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel-detail'),
    path('room/', RoomListAPIView.as_view(), name='room-list'),
    path('room/<int:pk>/', RoomDetailAPIView.as_view(), name='room-detail'),
    path('review/', ReviewListAPIView.as_view(), name='review-list'),
    path('review/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail'),
    path('review/create/', ReviewCreateAPIView.as_view(), name='review-create'),
    path('review/<int:pk>/edit/', RoomEditAPIView.as_view(), name='room-edit'),

    path('user/', UserProfileListAPIView.as_view(), name='user-list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user-detail'),

    path('hotel/create/', HotelCreateAPIView.as_view(), name='hotel-create'),
    path('hotel/<int:pk>/edit/', HotelEditAPIView.as_view(), name='hotel-edit'),
    path('room/create/', RoomCreateAPIView.as_view(), name='room-create'),
    path('room/<int:pk>/edit/', RoomEditAPIView.as_view(), name='room-edit'),
]