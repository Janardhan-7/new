
# Create your views here.
from django.http import HttpResponse
def home_page_view(request):
    return HttpResponse("HELLO JANARDHAN , WELLCOME TO OUR NEW DJANGO PROJESCT")
