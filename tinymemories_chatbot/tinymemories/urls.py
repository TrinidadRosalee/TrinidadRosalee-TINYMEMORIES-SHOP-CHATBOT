# i-copy-paste mo ito para palitan ang luma
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Binago natin ito mula 'chatbot/' para maging ito na ang homepage
    path('', include('chatbot.urls')), 
]