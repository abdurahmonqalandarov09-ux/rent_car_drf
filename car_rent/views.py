from datetime import datetime
from decimal import Decimal, InvalidOperation
from django.contrib.auth import authenticate
from django.db.models import Q
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.exceptions import ValidationError
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from .models import *
# from .permissions import *
from .serializer import *






class RegisterationAPIView(APIView):
    serializer_class = RegisterSerializer

    def post(self, request):
        username = request.data.get('username')
        phone = request.data.get('phone')
        password = request.data.get('password')
        password2 = request.data.get('password2')

        if not username or not phone or not password:
            return Response({'error': 'Fill all the fields'}, status=status.HTTP_400_BAD_REQUEST)
        if password != password2:
            return Response({'error': 'Password is unmatching'}, status=status.HTTP_400_BAD_REQUEST)
        if CustomUser.objects.filter(phone=phone).exists():
            return Response({'error': 'This phone already taken'}, status=status.HTTP_400_BAD_REQUEST)
        if CustomUser.objects.filter(username=username).exists():
            return Response({'error': 'This username already taken'}, status=status.HTTP_400_BAD_REQUEST)

        user = CustomUser.objects.create_user(username=username, phone=phone, password=password)
        Profile.objects.create(user=user)
        return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)


class LoginAPIView(APIView):
    serializer_class = LoginSerializer

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({'error': 'Fill all the fields'}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(request, username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            }, status=status.HTTP_200_OK)
        return Response({'error': 'Invalid username or password'}, status=status.HTTP_401_UNAUTHORIZED)


class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = LogoutSerializer

    def post(self, request):
        refresh = request.data.get('refresh')
        if not refresh:
            return Response({'error': 'Refresh token is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh)
            token.blacklist()
        except TokenError:
            return Response({'error': 'Invalid token'}, status=status.HTTP_400_BAD_REQUEST)
        return Response({'message': 'User logout successfully'}, status=status.HTTP_200_OK)




class CarCreateReadAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]
    def post(self, request):
        serializer = CarSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def get(self, request):
                car = Car.objects.all()
                if not car:
                    return Response({'error': 'Cars not found'}, status=status.HTTP_400_BAD_REQUEST)
                serializer = CarSerializer(car, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
                
    
     

class CarUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]
    def put(self, request, id):
        car = Car.objects.filter(id=id).first()
        if not car:
                return Response({'error': 'Cars not found'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = CarSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, id):
        car = Car.objects.filter(id=id)
        if not car:
                    return Response({'error': 'Cars not found'}, status=status.HTTP_400_BAD_REQUEST)
        car.delete()
        return Response({'message': 'Car deleted'}, status=status.HTTP_200_OK)













class RentalCreateGetAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        serializer = RentalSerializer(data=request.data)
        if serializer.is_valid():
            car = serializer.validated_data['car']
            start_date = serializer.validated_data['start_date']
            end_date = serializer.validated_data['end_date']

            if not car.is_available:
                return Response({'error': 'This car is already rented'}, status=status.HTTP_400_BAD_REQUEST)
            if start_date <= timezone.now().date() or end_date <= timezone.now().date():
                return Response({'error': 'Start date or End date cannnot be in the past'}, status=status.HTTP_400_BAD_REQUEST)
            if end_date <= start_date:
                 return Response({'error': 'End date must have to be later than start'}, status=status.HTTP_400_BAD_REQUEST)

            days = (end_date - start_date).days
            total_price = days*car.price
            car.is_available = False
            car.save()
            serializer.save(user=request.user, total_price=total_price)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def get(self, request):
        rent = Rental.objects.all()
        serializer = RentalSerializer(rent, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
        


class RentalDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def put(self, request, id):
        rent = Rental.objects.filter(id=id, user=request.user).first()
        if not rent:
            return Response({'error': 'Rental not found'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = RentalSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, id):
        rent = Rental.objects.filter(id=id, user=request.user).first()
        if not rent:
            return Response({'error': 'Rental not found'}, status=status.HTTP_400_BAD_REQUEST)
        rent.delete()
        return Response({'message': 'Rental deleted successefully'}, status=status.HTTP_200_OK)
        





    

