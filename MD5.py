import hashlib

# Fungsi untuk membuat hash MD5
def buat_md5(data):
    return hashlib.md5(data.encode()).hexdigest()

# ====== INPUT DATA AWAL ======
print("=== INPUT DATA USER AWAL ===")
nama = input("Masukkan nama: ")
email = input("Masukkan email: ")
no_hp = input("Masukkan nomor HP: ")

# Gabungkan data
data_awal = nama + email + no_hp

# Buat hash MD5 awal
hash_awal = buat_md5(data_awal)

# Simpan hash awal
print("\nHash MD5 awal:", hash_awal)

# ====== INPUT DATA BARU ======
print("\n=== INPUT DATA USER BARU ===")
nama_baru = input("Masukkan nama: ")
email_baru = input("Masukkan email: ")
no_hp_baru = input("Masukkan nomor HP: ")

# Gabungkan data baru
data_baru = nama_baru + email_baru + no_hp_baru

# Buat hash MD5 baru
hash_baru = buat_md5(data_baru)

# ====== PERBANDINGAN ======
print("\n=== HASIL PERBANDINGAN ===")
print("Hash Lama :", hash_awal)
print("Hash Baru :", hash_baru)

# Cek perubahan
if hash_awal == hash_baru:
    print("Status: Data TIDAK berubah")
else:
    print("Status: Data BERUBAH")