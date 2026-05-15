import smtplib
from email.message import EmailMessage

from app.celery_app import celery_app
from app.core.config import settings


@celery_app.task(name="send_activation_email")
def send_activation_email_task(to_email: str, activation_key: str) -> None:
    body = (
        "Здравствуйте!\n\n"
        "Вы зарегистрировались в ProxyHub или запросили новый ключ.\n"
        f"Ваш ключ активации: {activation_key}\n\n"
        "Введите его в десктопном клиенте для получения параметров прокси.\n"
    )
    use_smtp = settings.mail_backend.lower() == "smtp" and bool(settings.smtp_host.strip())
    if not use_smtp:
        print(f"[MAIL console] To={to_email}\n{body}")
        return

    msg = EmailMessage()
    msg["Subject"] = "ProxyHub — ключ активации"
    msg["From"] = settings.from_email
    msg["To"] = to_email
    msg.set_content(body)

    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=30) as smtp:
        if settings.smtp_use_tls:
            smtp.starttls()
        if settings.smtp_user:
            smtp.login(settings.smtp_user, settings.smtp_password)
        smtp.send_message(msg)
