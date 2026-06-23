from django.shortcuts import render
from datetime import datetime

# Create your views here.
def halo_dunia(request):
    konteks = {
        'nama_user':'Dedi',
        'waktu_sekarang':datetime.now().strftime("%d-%m-%y %H:%M:%S")
    }
    return render(request, 'utama/home.html', konteks)