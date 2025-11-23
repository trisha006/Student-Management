from rest_framework import serializers 
from .models import OTP 
from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate
from .models import UserProfile   

User = get_user_model()



class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'first_name', 'last_name', 'phone_number', 'address']
        read_only_fields = ['id']



class CustomUserSerializer(serializers.ModelSerializer):
    user_profile = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'email', 'role', 'user_profile']
        read_only_fields = ['id']

    def get_user_profile(self, obj):
        try:
            return UserProfileSerializer(obj.userprofile).data
        except:
            return None



class CustomUserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
   
    class Meta:
        model = User
        fields = ['id', 'email', 'password', 'role', 'first_name', 'last_name']
    
    def create(self, validated_data):
        password = validated_data.pop('password')

        user = User.objects.create_user(
            email=validated_data.get('email'),
            password=password,
            role=validated_data.get('role', 'user'),
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        return user



class OTPSerializer(serializers.ModelSerializer):
    class Meta:
        model = OTP
        fields = ['id', 'email', 'otp', 'created_at', 'attempts']
        read_only_fields = ['id', 'created_at', 'attempts']



class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        user = authenticate(email=email, password=password)

        if not user or not user.is_active:
            raise serializers.ValidationError("Invalid credentials")

        return user
