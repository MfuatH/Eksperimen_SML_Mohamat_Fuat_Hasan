# Tugas Akhir MSML - Preprocessing Churn Prediction

Proyek ini menyediakan pipeline preprocessing sederhana untuk dataset customer churn. Script utama `src/automate_MohamatFuatHasan.py` memuat dataset mentah, membersihkan kolom yang tidak diperlukan, melakukan encoding kategori, dan menormalisasi fitur numerik.

## Struktur Proyek

- `dataset_raw/Churn_Modelling.csv` - data mentah asli
- `dataset_preprocessing/churn_processed.csv` - output hasil preprocessing
- `src/automate_MohamatFuatHasan.py` - script preprocessing utama
- `notebooks/Eksperimen_Mohamat_Fuat_Hasan.ipynb` - notebook eksplorasi dan eksperimen

## Instalasi

1. Pastikan Python 3.8+ terinstal.
2. Buat environment virtual (opsional tetapi direkomendasikan):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate
   ```
3. Pasang dependensi:
   ```powershell
   pip install -r requirements.txt
   ```

## Penggunaan

Jalankan preprocessing dengan:

```powershell
python src/automate_MohamatFuatHasan.py
```

File hasil akan tersimpan di:

- `dataset_preprocessing/churn_processed.csv`

## Keterangan

Script preprocessing melakukan hal berikut:

- menghapus kolom `RowNumber`, `CustomerId`, dan `Surname`
- mengubah variabel kategori `Gender` dan `Geography` menjadi dummy variables
- menormalisasi fitur numerik `CreditScore`, `Age`, `Balance`, dan `EstimatedSalary`

## Catatan

Pastikan file input `dataset_raw/Churn_Modelling.csv` tersedia sebelum menjalankan script.
