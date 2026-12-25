from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
       model = User
       fields = [
           'id',
           'username',
           'email',
           'password',
           'role',
       ]
       extra_kwargs = {
           'role': {'read_only': True},
       }

    def create(self, **validated_data):
        return User.objects.create_user(
            **validated_data
        )

class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = User.EMAIL_FIELD

    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")

        user = User.objects.filter(email=email).first() # TODO: is the .first() necessary?

        if user is None or not user.check_password(password):
            raise serializers.ValidationError(
                {"detail": "Invalid email or password"}
            )

        if not user.is_active:
            raise serializers.ValidationError(
                {"detail": "User account is inactive"}
            )

        # TODO: what's the code doing here?
        data = super().validate({
            User.USERNAME_FIELD: getattr(user, User.USERNAME_FIELD),
            "password": password
        })

        return data