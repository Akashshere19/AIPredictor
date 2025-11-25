from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Enquiry
from django.shortcuts import render
from .serializers import EnquirySerializer, PredictionInputSerializer
from .ml_engine import PropertyPredictor
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

# Initialize the predictor once
predictor = PropertyPredictor()
# @method_decorator(csrf_exempt, name='pr')
def predict_form_view(request):
    return render(request, 'index.html')
@method_decorator(csrf_exempt, name='dispatch')
class TrainModelView(APIView):
    """
    POST /api/train/
    Triggers the training process using existing DB data.
    """
    def post(self, request):
        if Enquiry.objects.count() < 10:
            return Response(
                {"error": "Not enough data. Please add at least 10 enquiry records."}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        stats = predictor.train()
        return Response(stats, status=status.HTTP_200_OK)
@method_decorator(csrf_exempt, name='dispatch')

class PredictView(APIView):
    """
    POST /api/predict/
    Accepts enquiry details and returns Interested/Not Interested.
    """
    def post(self, request):
        serializer = PredictionInputSerializer(data=request.data)
        if serializer.is_valid():
            # Get validated data
            data = serializer.validated_data
            
            # Get prediction from our AI engine
            prediction_result = predictor.predict(data)
            
            if "error" in prediction_result:
                return Response(prediction_result, status=status.HTTP_503_SERVICE_UNAVAILABLE)
            print('response:',prediction_result)    
            return Response(prediction_result, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
@method_decorator(csrf_exempt, name='dispatch')

class EnquiryListView(APIView):
    """
    GET /api/enquiries/
    POST /api/enquiries/
    Standard CRUD for adding historical data.
    """
    def get(self, request):
        enquiries = Enquiry.objects.all()
        serializer = EnquirySerializer(enquiries, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = EnquirySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)