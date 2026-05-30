from django import template
from decimal import Decimal

register = template.Library()

@register.filter
def adjusted_price(cart_item):
    try:
        service_price= Decimal(str(cart_item.service_id.price))
        model_price=Decimal(str(cart_item.model_name.model_price))
        return service_price * model_price
    except (AttributeError, TypeError, ValueError):
        return None

def total_adjusted_price(cart_item):
    total = 0.0
    for item in cart_item:
        service_price = float(item.service_id.price)
        model_price = float(item.model_name.model_price)
        total += service_price * model_price
    return total