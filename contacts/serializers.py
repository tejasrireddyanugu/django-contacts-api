from rest_framework import serializers
from .models import Contact
import re


class ContactSerializer(serializers.ModelSerializer):

    class Meta:
        model = Contact
        fields = '__all__'

    def validate_email(self, value):
        if not value.endswith("@gmail.com"):
            raise serializers.ValidationError("Only Gmail addresses allowed")
        return value

    def validate_mobile(self, value):
        if not re.match(r'^\+91\d{10}$', value):
            raise serializers.ValidationError("Mobile must be in +91XXXXXXXXXX format")
        return value
