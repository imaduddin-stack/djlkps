from django import forms
from django.forms import modelformset_factory
from .models import ProgramStudi, Dosen, Mahasiswa

class ProgramStudiForm(forms.ModelForm):
    class Meta:
        model = ProgramStudi
        fields = ['nama_ps', 'status_peringkat', 'sk_number', 'sk_date', 'expiry_date', 'description']
        widgets = {
            'sk_date': forms.DateInput(attrs={'type': 'date'}),
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }


class DosenForm(forms.ModelForm):
    class Meta:
        model = Dosen
        fields = [
            'program_studi', 'name', 'email', 'phone', 'address', 'city', 'province',
            'nip', 'nidn', 'nidk', 'nuptk', 'kategori_dosen', 'academic_position',
            'education_background', 'qualification_summary', 'research_interests',
            'pendidikan_s1_prodi', 'pendidikan_s1_bidang', 'pendidikan_s1_universitas',
            'pendidikan_s2_prodi', 'pendidikan_s2_bidang', 'pendidikan_s2_universitas',
            'pendidikan_s3_prodi', 'pendidikan_s3_bidang', 'pendidikan_s3_universitas',
            'bidang_keahlian', 'perusahaan_industri', 'kesesuaian_kompetensi_inti_ps',
            'nomor_sertifikat_pendidik', 'tanggal_sertifikat_pendidik',
            'bidang_sertifikasi_kompetensi', 'lembaga_penerbit_sertifikasi_kompetensi',
            'nomor_sertifikasi_kompetensi', 'tanggal_sertifikasi_kompetensi',
            'sertifikasi_insinyur', 'nomor_sertifikasi_insinyur',
            'tanggal_sertifikasi_insinyur', 'tanggal_expired_sertifikasi_insinyur'
        ]
        widgets = {
            'tanggal_sertifikat_pendidik': forms.DateInput(attrs={'type': 'date'}),
            'tanggal_sertifikasi_kompetensi': forms.DateInput(attrs={'type': 'date'}),
            'tanggal_sertifikasi_insinyur': forms.DateInput(attrs={'type': 'date'}),
            'tanggal_expired_sertifikasi_insinyur': forms.DateInput(attrs={'type': 'date'}),
        }


class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = [
            'program_studi', 'name', 'email', 'phone', 'address', 'city', 'province',
            'nim', 'status', 'jenis_pendaftaran', 'angkatan', 'tgl_masuk', 'tgl_lulus',
            'ipk', 'total_credits_completed', 'total_credits_required'
        ]
        widgets = {
            'tgl_masuk': forms.DateInput(attrs={'type': 'date'}),
            'tgl_lulus': forms.DateInput(attrs={'type': 'date'}),
        }


# --- Django Formsets ---

# Formset untuk mengelola banyak Program Studi sekaligus
ProgramStudiFormSet = modelformset_factory(
    ProgramStudi,
    form=ProgramStudiForm,
    extra=1,
    can_delete=True
)

# Formset untuk mengelola banyak Dosen sekaligus
DosenFormSet = modelformset_factory(
    Dosen,
    form=DosenForm,
    extra=1,
    can_delete=True
)

# Formset untuk mengelola banyak Mahasiswa sekaligus
MahasiswaFormSet = modelformset_factory(
    Mahasiswa,
    form=MahasiswaForm,
    extra=1,
    can_delete=True
)
