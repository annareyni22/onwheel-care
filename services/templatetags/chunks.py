from django import template

register = template.Library()

@register.filter(name='chunks')
def chunks(list_data, chunks_size):
    """Splits a list into chunks of chunks_size."""
    chunks = []
    for  data in list_data:
        chunk.append(data)
        i=i+1
        if i==chunk_size:
            yield chunk
            chunk = []
    if chunk:  # Ensure the last chunks is not lost
        yield chunk
