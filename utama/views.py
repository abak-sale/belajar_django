from django.shortcuts import render
from datetime import datetime
from .models import Artikel

# Create your views here.
def halo_dunia(request):
    semua_artikel = Artikel.objects.all().order_by('-waktu_dibuat')
    konteks = {
        'nama_user':'Dedi',
        'waktu_sekarang':datetime.now().strftime("%d-%m-%y %H:%M:%S"),
        'daftar_artikel': semua_artikel
    }
    return render(request, 'utama/home.html', konteks)