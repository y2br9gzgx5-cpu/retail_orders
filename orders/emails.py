from django.core.mail import send_mail
from django.conf import settings

def send_order_confirmation_email(order):
    """Отправка письма клиенту о подтверждении заказа"""
    subject = f"Подтверждение заказа №{order.id}"
    message = f"Здравствуйте, {order.user.first_name}!\n\nВаш заказ №{order.id} успешно оформлен.\n"
    message += f"Сумма заказа: {order.total_sum} руб.\n"
    message += f"Стоимость доставки: {order.delivery_cost} руб.\n"
    message += f"Итого к оплате: {order.total_with_delivery} руб.\n\n"
    message += "Адрес доставки:\n"
    message += f"г. {order.contact.city}, ул. {order.contact.street}, д. {order.contact.house}, кв. {order.contact.apartment}\n\n"
    message += "Спасибо за покупку!"

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [order.user.email],
        fail_silently=False,
    )


def send_order_invoice_email(order):
    """Отправка накладной администратору"""
    subject = f"Накладная по заказу №{order.id}"
    message = f"Поступил новый заказ №{order.id} от пользователя {order.user.email}.\n\n"
    message += "Состав заказа:\n"

    for item in order.order_items.all():
        message += f"- {item.product_info.name} (Магазин: {item.shop.name}) - {item.quantity} шт. x {item.price} руб.\n"

    message += f"\nИтого: {order.total_with_delivery} руб.\n"
    message += f"Контактный телефон клиента: {order.contact.phone}"
    admin_email = "admin@example.com"

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [admin_email],
        fail_silently=False,
    )