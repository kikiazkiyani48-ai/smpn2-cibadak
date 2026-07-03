from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from .models import Guru, PPDB, Berita
from .forms import PPDBForm

def detail_guru(request, id):
    guru = get_object_or_404(Guru, id=id)
    return render(request, 'detail_guru.html', {'guru': guru})



def profil(request):
    return render(request, "profil.html")

def sejarah(request):
    return render(request, "sejarah.html")

def visi(request):
    return render(request, "visi.html")

def sambutan(request):
    return render(request, "sambutan.html")

def guru(request):
    guru = Guru.objects.all()
    return render(request, "guru.html", {"guru": guru})

def prestasi(request):
    return render(request, "prestasi.html")

def galeri(request):
    return render(request, "galeri.html")

def kontak(request):
    return render(request, "kontak.html")

def berita(request):
    daftar = Berita.objects.order_by("-tanggal")

    paginator = Paginator(daftar, 6)

    page = request.GET.get("page")

    berita = paginator.get_page(page)

    headline = daftar.first()

    return render(request, "berita.html", {
        "headline": headline,
        "berita": berita
    })

def detail_berita(request, slug):
    berita = get_object_or_404(Berita, slug=slug)

    terbaru = Berita.objects.exclude(id=berita.id)[:5]

    return render(request, "detail_berita.html", {
        "berita": berita,
        "terbaru": terbaru
    })

def ppdb(request):
    if request.method == "POST":
        form = PPDBForm(request.POST, request.FILES)

        if form.is_valid():
            data = form.save(commit=False)

            tahun = "2026"
            jumlah = PPDB.objects.count() + 1
            data.nomor_pendaftaran = f"PPDB{tahun}{jumlah:04d}"

            data.save()

            return redirect("home")

    else:
        form = PPDBForm()

    return render(request, "ppdb.html", {"form": form})

def home(request):
    berita = Berita.objects.order_by("-tanggal")[:3]

    context = {
        "berita": berita,
        "jumlah_siswa": 850,
        "jumlah_guru": Guru.objects.count(),
        "jumlah_rombel": 24,
        "jumlah_prestasi": 120,
    }

    return render(request, "home.html", context)