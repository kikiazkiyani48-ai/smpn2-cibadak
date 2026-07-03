from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("profil/", views.profil, name="profil"),
    path("sejarah/", views.sejarah, name="sejarah"),
    path("visi/", views.visi, name="visi"),
    path("sambutan/", views.sambutan, name="sambutan"),
    path("guru/", views.guru, name="guru"),
    path("guru/<int:id>/", views.detail_guru, name="detail_guru"),
    path("prestasi/", views.prestasi, name="prestasi"),
    path("galeri/", views.galeri, name="galeri"),
    path("kontak/", views.kontak, name="kontak"),

    path("berita/", views.berita, name="berita"),
    path("berita/<slug:slug>/", views.detail_berita, name="detail_berita"),

    path("ppdb/", views.ppdb, name="ppdb"),
]