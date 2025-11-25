from django.urls import path
from .views import TrainModelView, PredictView, EnquiryListView,predict_form_view

urlpatterns = [
    path('api/train/', TrainModelView.as_view(), name='train'),
    path('api/predict/', PredictView.as_view(), name='predict'),
    path('api/enquiries/', EnquiryListView.as_view(), name='enquiry_list'),
    path('predict/',predict_form_view,name='pr')
]
