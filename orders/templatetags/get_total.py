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

def get_total(cart_item):
    total = sum(adjusted_price(item) for item in orders)
    return total