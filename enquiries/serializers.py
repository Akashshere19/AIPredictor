from rest_framework import serializers
from .models import Enquiry

class EnquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = Enquiry
        fields = '__all__'

class PredictionInputSerializer(serializers.Serializer):
    # We repeat fields here to validate input for pure predictions
    # without requiring saving to the DB first
    age = serializers.IntegerField()
    income = serializers.FloatField()
    city = serializers.ChoiceField(choices=Enquiry.CITY_CHOICES)
    property_type = serializers.ChoiceField(choices=Enquiry.PROPERTY_CHOICES)
    budget = serializers.FloatField()
    follow_up = serializers.IntegerField()
    site_visited = serializers.BooleanField()