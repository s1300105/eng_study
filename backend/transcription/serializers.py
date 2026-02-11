from rest_framework import serializers
from .models import TranscriptionJob

class TranscriptionJobCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = TranscriptionJob
        fields = ['id', 'audio_file', 'status', 'created_at']
        read_only_fields = ['id', 'status', 'created_at']

class TranscriptionJobDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = TranscriptionJob
        fields = ["id", "audio_file", "status", "transcript_text", "error_message", "created_at", "updated_at"]
        read_only_fields = fields
        