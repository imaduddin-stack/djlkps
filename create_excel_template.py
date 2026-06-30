"""
Script untuk membuat Excel template berdasarkan skema SQL LKPS v2.5
Menghasilkan file Excel dengan multiple sheets untuk setiap entitas utama
"""

from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime

# Define colors and styles
HEADER_FILL = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
SUBHEADER_FILL = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
SUBHEADER_FONT = Font(bold=True, size=10)
BORDER = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)
CENTER_ALIGN = Alignment(horizontal='center', vertical='center', wrap_text=True)
LEFT_ALIGN = Alignment(horizontal='left', vertical='center', wrap_text=True)

def style_header(cell):
    """Apply header styling"""
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = CENTER_ALIGN
    cell.border = BORDER

def style_subheader(cell):
    """Apply subheader styling"""
    cell.fill = SUBHEADER_FILL
    cell.font = SUBHEADER_FONT
    cell.alignment = CENTER_ALIGN
    cell.border = BORDER

def style_data_cell(cell, is_required=False):
    """Apply data cell styling"""
    cell.border = BORDER
    cell.alignment = LEFT_ALIGN
    if is_required:
        cell.fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")

# ============================================================================
# SHEET DEFINITIONS
# ============================================================================

sheets_data = {
    "Program Studi": {
        "headers": [
            ("ID", "Auto"),
            ("Nama Program Studi", "Text (Required)"),
            ("Status Peringkat", "Akreditasi/Sertifikasi/Evaluasi Diri"),
            ("SK Number", "Text"),
            ("SK Date", "Date (YYYY-MM-DD)"),
            ("Expiry Date", "Date (YYYY-MM-DD)"),
            ("Description", "Text"),
        ],
        "data": [
            ["", "", "", "", "", "", ""],
        ]
    },

    "VMTS": {
        "headers": [
            ("ID", "Auto"),
            ("Program Studi", "Select from Program Studi"),
            ("Tipe VMTS", "Visi PT/Misi PT/Visi UPPS/Visi PS/Strategi PS"),
            ("Statement", "Text (Required)"),
            ("SK Number", "Text"),
            ("Document Link", "URL"),
        ],
        "data": [
            ["", "", "", "", "", ""],
        ]
    },

    "Kerjasama": {
        "headers": [
            ("ID", "Auto"),
            ("Program Studi", "Select"),
            ("Nama Mitra", "Text (Required)"),
            ("Jenis Kerjasama", "Pendidikan/Penelitian/Pengabdian"),
            ("Tingkat Kerjasama", "Internasional/Nasional/Lokal"),
            ("Judul Kegiatan", "Text (Required)"),
            ("Manfaat bagi PS", "Text"),
            ("Tgl Mulai", "Date"),
            ("Tgl Akhir", "Date"),
            ("Status", "Aktif/Tidak Aktif/Habis Masa Berlaku"),
            ("Evidence Link", "URL"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "Sumber Dana": {
        "headers": [
            ("ID", "Auto"),
            ("Program Studi", "Select"),
            ("Funding Type", "Text"),
            ("Allocation Amount", "Number"),
            ("Usage Description", "Text"),
            ("Fiscal Year", "Year (YYYY)"),
        ],
        "data": [
            ["", "", "", "", "", ""],
        ]
    },

    "Kurikulum": {
        "headers": [
            ("ID", "Auto"),
            ("Program Studi", "Select"),
            ("Curriculum Year", "Year"),
            ("Total SKS", "Number"),
            ("Description", "Text"),
            ("Document Link", "URL"),
        ],
        "data": [
            ["", "", "", "", "", ""],
        ]
    },

    "Matakuliah": {
        "headers": [
            ("ID", "Auto"),
            ("Kurikulum", "Select"),
            ("Course Code", "Text (Required)"),
            ("Course Title", "Text (Required)"),
            ("Credit Hours", "Number"),
            ("Semester", "1-8"),
            ("Jenis Matakuliah", "Basic Science/Kompetensi/Umum/Dasar Keahlian"),
            ("Documentation Link", "URL"),
        ],
        "data": [
            ["", "", "", "", "", "", "", ""],
        ]
    },

    "Dosen (Faculty)": {
        "headers": [
            ("ID", "Auto"),
            ("Program Studi", "Select"),
            ("Nama Lengkap", "Text (Required)"),
            ("Email", "Email"),
            ("Phone", "Phone"),
            ("NIP", "Text (Unique)"),
            ("NIDN", "Text"),
            ("NIDK", "Text"),
            ("Kategori Dosen", "Tetap/Tidak Tetap/Luar Biasa"),
            ("Academic Position", "Text"),
            ("Pendidikan S1", "Prodi | Bidang | Universitas"),
            ("Pendidikan S2", "Prodi | Bidang | Universitas"),
            ("Pendidikan S3", "Prodi | Bidang | Universitas"),
            ("Bidang Keahlian", "Text"),
            ("Perusahaan/Industri", "Text"),
            ("Sertifikasi Kompetensi", "Text"),
            ("Lembaga Penerbit", "Text"),
            ("Nomor Sertifikasi", "Text"),
            ("Tanggal Sertifikasi", "Date"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "Mahasiswa": {
        "headers": [
            ("ID", "Auto"),
            ("Program Studi", "Select"),
            ("Nama Lengkap", "Text (Required)"),
            ("Email", "Email"),
            ("Phone", "Phone"),
            ("NIM", "Text (Unique)"),
            ("Status", "Aktif/Lulus/Keluar/Undur"),
            ("Jenis Pendaftaran", "Regular/Asing/Alih Kredit"),
            ("Angkatan", "Year (YYYY)"),
            ("Tgl Masuk", "Date"),
            ("Tgl Lulus", "Date"),
            ("IPK", "0.0 - 4.0"),
            ("Total Credits Completed", "Number"),
            ("Total Credits Required", "Number (default: 144)"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "Kegiatan Dosen": {
        "headers": [
            ("ID", "Auto"),
            ("Program Studi", "Select"),
            ("Ketua Dosen", "Select from Dosen"),
            ("Judul", "Text (Required)"),
            ("Jenis Kegiatan", "Penelitian/PkM/dll"),
            ("Deskripsi", "Text"),
            ("Tahun Akademik", "YYYY/YYYY"),
            ("Tgl Mulai", "Date"),
            ("Tgl Akhir", "Date"),
            ("Funding Source", "PT/Dalam Negeri/Luar Negeri"),
            ("Budget Amount", "Number"),
            ("Anggota Dosen (JSON)", "Comma-separated IDs"),
            ("Jumlah Mahasiswa", "Number"),
            ("Partner Institution", "Text"),
            ("Beneficiary Count", "Number"),
            ("Outcome Summary", "Text"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "Publikasi Dosen": {
        "headers": [
            ("ID", "Auto"),
            ("Kegiatan Dosen", "Select"),
            ("Author (Dosen)", "Select"),
            ("Judul", "Text (Required)"),
            ("Jenis Publikasi", "Jurnal/Prosiding/HKI/Buku/dll"),
            ("Tahun Publikasi", "Year"),
            ("Nama Jurnal/Konferensi", "Text"),
            ("Volume/Issue", "Text"),
            ("Page Range", "Text"),
            ("DOI", "Text"),
            ("ISSN/ISBN", "Text"),
            ("Is Scopus", "Yes/No"),
            ("Is WoS", "Yes/No"),
            ("SINTA Rank", "1-6"),
            ("Citation Count", "Number"),
            ("Output Status", "Submitted/Approved/Published/Commercialized"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "Outcomes": {
        "headers": [
            ("ID", "Auto"),
            ("Program Studi", "Select"),
            ("Academic Year", "YYYY/YYYY"),
            ("Graduation Year", "Year"),
            ("Enrollment Count Domestic", "Number"),
            ("Enrollment Count International", "Number"),
            ("Graduation Count", "Number"),
            ("Average GPA", "0.0-4.0"),
            ("Study Duration Average (Years)", "Number"),
            ("Graduation Achievement Rate (%)", "0-100"),
            ("Employment Rate (%)", "0-100"),
            ("Average Job Waiting Time (Months)", "Number"),
            ("Job Relevance Rate (%)", "0-100"),
            ("Employer Satisfaction Score", "1-5"),
            ("Alumni Count", "Number"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "Employer": {
        "headers": [
            ("ID", "Auto"),
            ("Nama Perusahaan", "Text (Required, Unique)"),
            ("Industry", "Text"),
            ("Jenis Perusahaan", "Private/Government/NGO/dll"),
            ("Alamat", "Text"),
            ("Kota", "Text"),
            ("Provinsi", "Text"),
            ("Website", "URL"),
            ("Contact Person", "Text"),
            ("Email Contact", "Email"),
            ("Phone Contact", "Phone"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "Tracer Study": {
        "headers": [
            ("ID", "Auto"),
            ("Mahasiswa (Alumni)", "Select"),
            ("Program Studi", "Select"),
            ("Employer", "Select"),
            ("Graduation Year", "Year"),
            ("Survey Date", "Date"),
            ("Survey Method", "Online/Phone/Face-to-face"),
            ("Employment Status", "Employed/Self-Employed/Entrepreneur/Unemployed/Further Study"),
            ("Job Title", "Text"),
            ("Job Level", "Entry/Supervisor/Manager/Director/Executive"),
            ("Job Waiting Time (Months)", "Number"),
            ("Job Relevance", "Sangat Relevan/Relevan/Kurang Relevan/Tidak Relevan"),
            ("Workplace Type", "Private/Government/NGO/Self-Employed/Education/Other"),
            ("Workplace Name", "Text"),
            ("Industry", "Text"),
            ("Employer Satisfaction Score", "1-5"),
            ("Salary Min", "Number"),
            ("Salary Max", "Number"),
            ("Further Study Status", "Text"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "Kompetency Survey": {
        "headers": [
            ("ID", "Auto"),
            ("Mahasiswa (Alumni)", "Select"),
            ("Program Studi", "Select"),
            ("Tracer Study", "Select"),
            ("Survey Date", "Date"),
            ("Survey Method", "Online/Phone/Face-to-face"),
            ("Competency Technical", "0.0-5.0"),
            ("Competency Soft Skills", "0.0-5.0"),
            ("Competency English", "0.0-5.0"),
            ("Competency Overall", "0.0-5.0"),
            ("Improvement Suggestions", "Text"),
            ("Surveyee Name", "Text"),
            ("Surveyee Role", "Text"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "Prestasi Mahasiswa": {
        "headers": [
            ("ID", "Auto"),
            ("Mahasiswa", "Select"),
            ("Program Studi", "Select"),
            ("Judul Kompetisi", "Text (Required)"),
            ("Jenis Prestasi", "Akademik/Non-Akademik"),
            ("Tingkat Kompetisi", "Internasional/Nasional/Regional/Lokal"),
            ("Kategori Prestasi", "Juara 1/2/3/Favorit/Peserta/Lainnya"),
            ("Tanggal Kompetisi", "Date"),
            ("Tempat Kompetisi", "Text"),
            ("Penyelenggara", "Text"),
            ("Hadiah Uang", "Number"),
            ("Sertifikat Link", "URL"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "SPMI - Buku SPMI": {
        "headers": [
            ("ID", "Auto"),
            ("Program Studi", "Select"),
            ("Nomor Dokumen", "Text (Required)"),
            ("Tanggal Dokumen", "Date"),
            ("Jenis Dokumen SPMI", "Kebijakan/Pedoman/Standar/Tata Cara"),
            ("Judul Dokumen", "Text (Required)"),
            ("Deskripsi", "Text"),
            ("Link Dokumen", "URL"),
            ("Link Laporan Audit", "URL"),
            ("Link Laporan RTM", "URL"),
            ("Link Dokumen Peningkatan", "URL"),
            ("Tahap Siklus SPMI", "Penetapan/Pelaksanaan/Evaluasi/Pengendalian/Peningkatan"),
            ("Tgl Mulai Tahap", "Date"),
            ("Tgl Selesai Tahap", "Date"),
            ("Dibuat oleh", "Select"),
            ("Ditinjau oleh", "Select"),
            ("Disetujui oleh", "Select"),
            ("Status Dokumen", "Draft/Approved"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "SPMI - Audit": {
        "headers": [
            ("ID", "Auto"),
            ("Buku SPMI", "Select"),
            ("Program Studi", "Select"),
            ("Nomor Audit", "Text"),
            ("Tanggal Audit", "Date"),
            ("Tipe Audit", "Internal/External/Follow-up"),
            ("Deskripsi Temuan", "Text"),
            ("Tingkat Keparahan", "Critical/Major/Minor"),
            ("Rekomendasi", "Text"),
            ("Status Tindak Lanjut", "Open/In Progress/Closed"),
            ("Tgl Target Perbaikan", "Date"),
            ("Bukti Perbaikan", "Text"),
            ("Tgl Verifikasi", "Date"),
            ("Auditor", "Select"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "SPMI - Peningkatan": {
        "headers": [
            ("ID", "Auto"),
            ("Program Studi", "Select"),
            ("Nomor Peningkatan", "Text (Required)"),
            ("Tanggal Peningkatan", "Date"),
            ("Deskripsi Peningkatan", "Text (Required)"),
            ("Area Peningkatan", "Kurikulum/Dosen/Fasilitas/Mahasiswa/dll"),
            ("Target Peningkatan", "Text"),
            ("Indikator Keberhasilan", "Text"),
            ("Rencana Implementasi", "Text"),
            ("Penanggung Jawab", "Select"),
            ("Tgl Mulai Implementasi", "Date"),
            ("Tgl Selesai Implementasi", "Date"),
            ("Hasil Implementasi", "Text"),
            ("Efektivitas Peningkatan", "Efektif/Cukup Efektif/Kurang Efektif"),
            ("Status Peningkatan", "Planned/In Progress/Completed/Verified"),
        ],
        "data": [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
    },

    "Data Dictionary": {
        "headers": [
            ("Field Name", "Description"),
            ("Table", "Associated Table"),
            ("Data Type", "Type"),
            ("Required", "Yes/No"),
            ("Notes", "Additional Info"),
        ],
        "data": [
            ["ID", "Unique identifier", "All", "Integer", "Auto-generated", "Primary key"],
            ["Program Studi", "Study program reference", "Most tables", "Integer (FK)", "Conditional", "References program_studi"],
            ["Date fields", "All date fields", "Multiple", "Date", "Varies", "Format: YYYY-MM-DD"],
            ["Enum fields", "Enumerated values", "Multiple", "Text", "Yes", "Limited to predefined values"],
            ["Link fields", "URL to documents/files", "Evidence/SPMI", "URL", "Optional", "Google Drive or cloud storage links"],
            ["JSON fields", "JSON arrays/objects", "Kegiatan/SPMI RTM", "Text", "Conditional", "For multiple selections"],
        ]
    }
}

def create_workbook():
    """Create Excel workbook with all sheets"""
    wb = Workbook()
    wb.remove(wb.active)  # Remove default sheet

    for sheet_name, sheet_info in sheets_data.items():
        ws = wb.create_sheet(sheet_name)

        # Write headers
        headers = sheet_info["headers"]
        for col_num, (header_text, header_desc) in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header_text
            style_header(cell)

            # Add description below header
            desc_cell = ws.cell(row=2, column=col_num)
            desc_cell.value = header_desc
            desc_cell.alignment = LEFT_ALIGN
            desc_cell.font = Font(size=8, italic=True, color="666666")

        # Set column widths
        for col_num in range(1, len(headers) + 1):
            col_letter = get_column_letter(col_num)
            ws.column_dimensions[col_letter].width = 18

        # Add data rows (starting from row 3)
        start_row = 3
        for row_num, row_data in enumerate(sheet_info["data"], start=start_row):
            for col_num, cell_value in enumerate(row_data, 1):
                cell = ws.cell(row=row_num, column=col_num)
                cell.value = cell_value
                style_data_cell(cell)

        # Freeze top 2 rows
        ws.freeze_panes = "A3"

        # Add 10 empty data rows for data entry
        for i in range(start_row + len(sheet_info["data"]), start_row + 12):
            for col_num in range(1, len(headers) + 1):
                cell = ws.cell(row=i, column=col_num)
                style_data_cell(cell)

    return wb

def main():
    """Main function to create and save template"""
    print("Creating Excel template for LKPS v2.5 Schema...")

    wb = create_workbook()

    # Save workbook
    output_file = "LKPS_v2.5_Template_Isian_Data.xlsx"
    wb.save(output_file)

    print(f"[OK] Template berhasil dibuat: {output_file}")
    print(f"[OK] Total sheets: {len(wb.sheetnames)}")
    print(f"[OK] Sheets created:")
    for sheet in wb.sheetnames:
        print(f"  - {sheet}")
    print("\nNotes:")
    print("- Row 1: Field headers (dark blue background)")
    print("- Row 2: Data type descriptions")
    print("- Row 3+: Data entry area (empty rows ready for input)")
    print("- All date fields should use format: YYYY-MM-DD")
    print("- Fields with 'Select' should reference master data")
    print("- Enum fields have specific allowed values")

if __name__ == "__main__":
    main()
