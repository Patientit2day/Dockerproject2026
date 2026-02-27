from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Terroriste
from .serializers import TerroristeSerializer

class TerroristeViewSet(viewsets.ModelViewSet):
    queryset = Terroriste.objects.all()
    serializer_class = TerroristeSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
import os
from .recognition import predict_face

class RecognizeView(APIView):
    def post(self, request):
        if 'image' not in request.FILES:
            return Response({'error': 'Aucune image fournie'}, status=status.HTTP_400_BAD_REQUEST)

        image_file = request.FILES['image']
        # Sauvegarde temporaire
        file_name = default_storage.save('tmp/' + image_file.name, ContentFile(image_file.read()))
        file_path = default_storage.path(file_name)

        try:
            result = predict_face(file_path)
            if result:
                return Response({
                    'recognized': True,
                    'terroriste': result
                })
            else:
                return Response({
                    'recognized': False,
                    'message': 'Aucune correspondance trouvée'
                })
        finally:
            # Nettoyage
            if os.path.exists(file_path):
                os.remove(file_path)