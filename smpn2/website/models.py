from django.db import models
from django.utils.text import slugify

class Berita(models.Model):
    judul = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    isi = models.TextField()
    gambar = models.ImageField(upload_to='berita/', blank=True, null=True)
    tanggal = models.DateField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.judul

class Guru(models.Model):
    nama = models.CharField(max_length=100)
    nip = models.CharField(max_length=30)
    jabatan = models.CharField(max_length=100)
    foto = models.ImageField(upload_to='guru/')
    email = models.EmailField(blank=True)
    no_hp = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.nama

class PPDB(models.Model):
    nama_lengkap = models.CharField(max_length=100)
    nomor_pendaftaran = models.CharField(
    max_length=20,
    unique=True,
    blank=True
)
    nisn = models.CharField(max_length=20)
    tempat_lahir = models.CharField(max_length=50)
    tanggal_lahir = models.DateField()
    jenis_kelamin = models.CharField(max_length=20)
    agama = models.CharField(max_length=20)
    alamat = models.TextField()
    nama_ayah = models.CharField(max_length=100)
    nama_ibu = models.CharField(max_length=100)
    no_hp = models.CharField(max_length=20)
    asal_sekolah = models.CharField(max_length=100)

    # Upload Berkas
    foto = models.ImageField(upload_to='ppdb/foto/', blank=True, null=True)
    kk = models.FileField(upload_to='ppdb/kk/', blank=True, null=True)
    akta = models.FileField(upload_to='ppdb/akta/', blank=True, null=True)
    ijazah = models.FileField(upload_to='ppdb/ijazah/', blank=True, null=True)

    def __str__(self):
        return self.nama_lengkap