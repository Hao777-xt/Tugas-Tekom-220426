import tkinter as tk
from tkinter import messagebox
import re

def validasi():
    resi = entry_resi.get()
    hp = entry_hp.get()
    pos = entry_pos.get()
    pulau = entry_pulau.get()
    kurir = entry_kurir.get()

    hasil = ""

    if re.match(r"^\d{6}$", resi):
        hasil += "Resi : VALID\n"
    else:
        hasil += "Resi : tidak valid (contoh format: 123456)\n"

    if re.match(r"^(08|\+628)\d{8,11}$", hp):
        hasil += "No HP : VALID\n"
    else:
        hasil += "No HP : tidak valid (contohformat: dimulai 08 + 8-11 angka atau +628 + 8-11 angka)\n"

    if re.match(r"^(?!00000)\d{5}$", pos):
        hasil += "Kode Pos : VALID\n"
    else:
        hasil += "Kode Pos : tidak valid (harus 5 digit, dan tidak boleh 00000)\n"

    if  re.match(r"^(Jawa|Sumatra|Kalimantan|Sulawesi|Bali|Nusa Tenggara|Papua)$", pulau, re.IGNORECASE):
        hasil += "Pulau : VALID\n"
    else:
        hasil += "Pulau : tidak valid (contoh: Jawa, Sumatra, Kalimantan, Sulawesi, Bali, Nusa Tenggara, Papua)\n"

    if re.match(r"^(JNE|SiCepat|POS)$", kurir, re.IGNORECASE):
        hasil += "Kurir : VALID\n"
    else:
        hasil += "Kurir : tidak valid (contoh: JNE, SiCepat, POS)\n"   


    messagebox.showinfo("Hasil Validasi", hasil)



root = tk.Tk()
root.title("Sistem Pengiriman Paket")
root.geometry("350x250")
root.configure(bg="sky blue")

judul = tk.Label(root, text="VALIDASI PENGIRIMAN", font=("Arial", 14, "bold",), bg="sky blue")
judul.pack(pady=10)


frame = tk.Frame(root)
frame.configure(bg="sky blue")
frame.pack(pady=10)


tk.Label(frame, text="Nomor Resi", bg="sky blue").grid(row=0, column=0, padx=5, pady=5,)
entry_resi = tk.Entry(frame)
entry_resi.grid(row=0, column=1)


tk.Label(frame, text="Nomor HP", bg="sky blue").grid(row=1, column=0, padx=5, pady=5)
entry_hp = tk.Entry(frame)
entry_hp.grid(row=1, column=1)


tk.Label(frame, text="Kode Pos", bg="sky blue").grid(row=2, column=0, padx=5, pady=5)
entry_pos = tk.Entry(frame)
entry_pos.grid(row=2, column=1)

tk.Label(frame, text="Pulau Tujuan", bg="sky blue").grid(row=3, column=0, padx=5, pady=5)
entry_pulau = tk.Entry(frame)       
entry_pulau.grid(row=3, column=1)

tk.Label(frame, text="Kurir", bg="sky blue").grid(row=4, column=0, padx=5, pady=5)
entry_kurir = tk.Entry(frame)   
entry_kurir.grid(row=4, column=1)

tombol = tk.Button(root, text="Validasi", command=validasi, bg="red", fg="black", font=("Arial", 12, "bold"))
tombol.pack(pady=15)


root.mainloop()