from django.db import models

class TranscriptionJob(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING"
        PROCESSING = "PROCESSING"
        DONE = "DONE"
        FAILED = "FAILED"

    audio_file = models.FileField(upload_to="audio/")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    transcript_text = models.TextField(blank=True, default="")
    error_message = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

def __str__(self):
    return f"Job#{self.id} - {self.status}"