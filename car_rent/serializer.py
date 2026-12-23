from rest_framework import serializers
from rest_framework.serializers import ModelSerializer, ReadOnlyField
from .models import *





class CarSerializer(ModelSerializer):
    category_name = ReadOnlyField(source='category.name')

    class Meta:
        model = Car
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


class ProfileSerializer(ModelSerializer):
    username = ReadOnlyField(source='user.username')
    email = ReadOnlyField(source='user.email')
    phone = ReadOnlyField(source='user.phone')

    class Meta:
        model = Profile
        fields = ['id', 'username', 'email', 'phone', 'address']
        read_only_fields = ['id']


class RentalSerializer(ModelSerializer):
    username = ReadOnlyField(source='user.username')
    car_brand = ReadOnlyField(source='car.brand')
    car_model = ReadOnlyField(source='car.model')

    class Meta:
        model = Rental
        fields = '__all__'
        read_only_fields = ['id', 'user', 'total_price', 'status', 'created_at']


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    phone = serializers.CharField(required=False)
    birth_date = serializers.DateField(required=False)
    password = serializers.CharField()
    password2 = serializers.CharField()


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()


class RentalCreateSerializer(serializers.Serializer):
    car = serializers.IntegerField()
    start_date = serializers.DateField()
    end_date = serializers.DateField()