from django.shortcuts import render, get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.conf import settings
from django.core.mail import send_mail
from django.template.loader import render_to_string
from apps.orders.models import Order
import stripe
import json

stripe.api_key = settings.STRIPE_SECRET_KEY


def create_payment_intent(request, order_id):
    if request.method == 'POST':
        order = get_object_or_404(Order, id=order_id)

        try:
            intent = stripe.PaymentIntent.create(
                amount=int(order.total_amount * 100),
                currency='usd',
                metadata={'order_id': order.id},
                payment_method_types=['card'],
            )

            return JsonResponse({
                'client_secret': intent.client_secret
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    return JsonResponse({'error': 'Invalid request'}, status=400)


@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        return JsonResponse({'error': 'Invalid payload'}, status=400)
    except stripe.error.SignatureVerificationError:
        return JsonResponse({'error': 'Invalid signature'}, status=400)

    # Handle the event
    if event['type'] == 'payment_intent.succeeded':
        payment_intent = event['data']['object']
        order_id = payment_intent['metadata']['order_id']

        try:
            order = Order.objects.get(id=order_id)
            order.is_paid = True
            order.payment_status = 'paid'
            order.status = 'processing'
            order.paid_at = timezone.now()
            order.payment_intent_id = payment_intent['id']
            order.save()

            # Send payment confirmation email
            send_payment_confirmation_email(order)

        except Order.DoesNotExist:
            pass

    elif event['type'] == 'payment_intent.payment_failed':
        payment_intent = event['data']['object']
        order_id = payment_intent['metadata']['order_id']

        try:
            order = Order.objects.get(id=order_id)
            order.payment_status = 'failed'
            order.status = 'pending'
            order.save()
        except Order.DoesNotExist:
            pass

    return JsonResponse({'status': 'success'})


def send_payment_confirmation_email(order):
    subject = f'Payment Confirmation - Order #{order.order_number}'
    html_message = render_to_string('emails/payment_confirmation.html', {'order': order})
    plain_message = render_to_string('emails/payment_confirmation.txt', {'order': order})

    send_mail(
        subject,
        plain_message,
        settings.DEFAULT_FROM_EMAIL,
        [order.email],
        html_message=html_message,
        fail_silently=False,
    )