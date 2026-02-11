from rest_framework import viewsets, status
from rest_framework.response import Response

from .models import TranscriptionJob
from .serializers import TranscriptionJobCreateSerializer, TranscriptionJobDetailSerializer
from .tasks import run_transcription

class TranscriptionJobViewSet(viewsets.ModelViewSet):
    queryset = TranscriptionJob.objects.order_by('-created_at')

    def get_serializer_class(self):
        if self.action == 'create':
            return TranscriptionJobCreateSerializer
        return TranscriptionJobDetailSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        job = serializer.save()

        # Transcription by synchronous task
        run_transcription.delay(job.id)
        out = TranscriptionJobDetailSerializer(job).data

        return Response(out, status=status.HTTP_201_CREATED)