# from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
from pathlib import Path
from .utils import frequency_list_clp

def homepage(request):
    return render(request, 'home.html')

def texts(request):
    return render(request, 'texts.html')

def freq_list(request):
    # katalog z plikami
    data_dir = settings.DATA_DIR

    # podział plików na dwie grupy (na temat i nie na temat)
    konstytucja_files = sorted(data_dir.glob("konstytucja*.txt"))
    inny_files = sorted(data_dir.glob("inny*.txt"))

    #tworzenie list frekfencyjnych dla dwuch gróp tekstów
    freq_konst = frequency_list_clp(konstytucja_files)
    freq_inny = frequency_list_clp(inny_files)

    return render(request, 'freq_list.html', {
        "freq_konst": freq_konst.most_common(100),  # top 100
        "freq_inny": freq_inny.most_common(100),
    })

def sem_roles(request):
    return render(request, 'sem_roles.html')