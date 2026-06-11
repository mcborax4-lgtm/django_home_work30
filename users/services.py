import stripe
from django.conf import settings

stripe.api_key = settings.STRIPE_SECRET_KEY


def create_stripe_product(name):
    """Создаём продукт в Stripe"""
    product = stripe.Product.create(name=name)
    return product.id


def create_stripe_price(product_id, amount):
    """Создаём цену для продукта. amount в копейках/центах"""
    price = stripe.Price.create(
        product=product_id,
        unit_amount=int(amount * 100),  # Stripe принимает в центах
        currency='rub',
    )
    return price.id


def create_stripe_session(price_id):
    """Создаём сессию оплаты и получаем ссылку"""
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price': price_id,
            'quantity': 1,
        }],
        mode='payment',
        success_url='http://localhost:8000/api/payments/success/',
        cancel_url='http://localhost:8000/api/payments/cancel/',
    )
    return session.id, session.url