from django import template
from django.contrib.humanize.templatetags.humanize import intcomma

register = template.Library()


@register.filter(name="big_money")
def big_money(value):
    if value is None:
        return ""
    try:
        return intcomma(value)
    except (TypeError, ValueError):
        return value
