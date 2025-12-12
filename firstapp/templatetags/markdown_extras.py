import markdown
from django import template
from django.template.defaultfilters import stringfilter

register = template.Library()

@register.filter
def convert_markdown(text): 
    return markdown.markdown(text)

#上述程式建立一個convert_markdown的自定義過濾器