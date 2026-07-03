from django import forms
from .models import PPDB


class PPDBForm(forms.ModelForm):
    class Meta:
        model = PPDB
        fields = '__all__'

        widgets = {
            'nama_lengkap': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan Nama Lengkap'
            }),

            'nisn': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan NISN'
            }),

            'tempat_lahir': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tempat Lahir'
            }),

            'tanggal_lahir': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'jenis_kelamin': forms.Select(
                choices=[
                    ('Laki-laki', 'Laki-laki'),
                    ('Perempuan', 'Perempuan'),
                ],
                attrs={'class': 'form-select'}
            ),

            'agama': forms.Select(
                choices=[
                    ('Islam', 'Islam'),
                    ('Kristen', 'Kristen'),
                    ('Katolik', 'Katolik'),
                    ('Hindu', 'Hindu'),
                    ('Buddha', 'Buddha'),
                    ('Konghucu', 'Konghucu'),
                ],
                attrs={'class': 'form-select'}
            ),

            'alamat': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Alamat Lengkap'
            }),

            'nama_ayah': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama Ayah'
            }),

            'nama_ibu': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama Ibu'
            }),

            'no_hp': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '08xxxxxxxxxx'
            }),

            'asal_sekolah': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama Sekolah Asal'
            }),

            'foto': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'kk': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'akta': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'ijazah': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }

        labels = {
            'nama_lengkap': 'Nama Lengkap',
            'nisn': 'NISN',
            'tempat_lahir': 'Tempat Lahir',
            'tanggal_lahir': 'Tanggal Lahir',
            'jenis_kelamin': 'Jenis Kelamin',
            'agama': 'Agama',
            'alamat': 'Alamat',
            'nama_ayah': 'Nama Ayah',
            'nama_ibu': 'Nama Ibu',
            'no_hp': 'Nomor HP',
            'asal_sekolah': 'Asal Sekolah',
            'foto': 'Pas Foto',
            'kk': 'Kartu Keluarga',
            'akta': 'Akta Kelahiran',
            'ijazah': 'Ijazah / SKL',
        }