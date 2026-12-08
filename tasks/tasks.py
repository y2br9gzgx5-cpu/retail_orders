from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_email_task(subject, message, recipient_list):
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        recipient_list,
        fail_silently=False,
    )
    return f"Письмо отправлено на {recipient_list}"

@shared_task
def do_import_task(file_path):
    from django.core.management import call_command
    try:
        call_command('import_products', file_path)
        return f"Импорт из {file_path} завершен"
    except Exception as e:
        return f"Ошибка импорта: {str(e)}"