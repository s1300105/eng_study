from celery import shared_task
from .models import TranscriptionJob

@shared_task
def run_transcription(job_id: int) -> None:
    job = TranscriptionJob.objects.get(id=job_id)
    job.status = TranscriptionJob.Status.PROCESSING
    job.save(update_fields=["status", "updated_at"])

    try:
        #ここに実際の文字起こし処理を書く

        transcript = "DUMMY TRANSCRIPT"
        job.transcript_text = transcript
        job.status = TranscriptionJob.Status.DONE
        job.save(update_fields=["transcript_text", "status", "updated_at"])
    except Exception as e:
        job.error_message = str(e)
        job.status = TranscriptionJob.Status.FAILED
        job.save(update_fields=["error_message", "status", "updated_at"])