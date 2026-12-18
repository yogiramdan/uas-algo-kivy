import tkinter as tk
from tkinter import messagebox, ttk


def format_rupiah(nilai: int) -> str:
    negatif = nilai < 0
    angka = abs(nilai)
    teks = f"{angka:,}".replace(",", ".")
    return f"{'-Rp' if negatif else 'Rp'}{teks}"


class AplikasiUASAlgo(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("UASAlgo - Menu Utama")
        self.geometry("760x540")
        self.minsize(680, 480)

        # Palet warna dibedakan sedikit dari gambar referensi (Plum Dark + Violet, Emerald, Rose)
        self.bg_utama = "#14101F"
        self.bg_panel = "#211A33"
        self.bg_input = "#14101F"
        self.teks_utama = "#F5F3FF"
        self.teks_sub = "#A78BFA"
        self.garis_aksen = "#4C1D95"

        self.btn1_bg = "#6D28D9"
        self.btn1_hover = "#5B21B6"

        self.btn2_bg = "#059669"
        self.btn2_hover = "#047857"

        self.btn3_bg = "#BE185D"
        self.btn3_hover = "#9D174D"

        self.configure(bg=self.bg_utama)

        # Data Soal 1: Matriks 2D (maksimal 5x5)
        self.matriks: list[list[int]] = [[0] * 5 for _ in range(5)]
        self.baris_aktif = 2
        self.kolom_aktif = 2
        self.matriks_terisi = False

        # Data Soal 2: Daftar Belanja Kasir
        self.keranjang: list[tuple[str, int, int]] = []  # (nama, harga, qty)

        self.root_frame = tk.Frame(self, bg=self.bg_utama)
        self.root_frame.pack(fill="both", expand=True, padx=32, pady=22)

        self.tampilkan_menu_utama()

    def bersihkan_layar(self) -> None:
        for widget in self.root_frame.winfo_children():
            widget.destroy()

    def buat_tombol_blok(
        self,
        parent: tk.Widget,
        teks: str,
        bg_normal: str,
        bg_hover: str,
        perintah,
        tinggi: int = 3,
        ukuran_font: int = 12,
    ) -> tk.Button:
        tombol = tk.Button(
            parent,
            text=teks,
            font=("Segoe UI", ukuran_font, "bold"),
            fg="#FFFFFF",
            bg=bg_normal,
            activebackground=bg_hover,
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            height=tinggi,
            command=perintah,
        )
        tombol.bind("<Enter>", lambda _e: tombol.config(bg=bg_hover))
        tombol.bind("<Leave>", lambda _e: tombol.config(bg=bg_normal))
        return tombol

    # =========================================================================
    # MENU UTAMA
    # =========================================================================
    def tampilkan_menu_utama(self) -> None:
        self.bersihkan_layar()

        header = tk.Frame(self.root_frame, bg=self.bg_utama)
        header.pack(fill="x", pady=(8, 20))

        tk.Label(
            header,
            text="UAS ALGORITMA DASAR",
            font=("Segoe UI", 18, "bold"),
            fg=self.teks_utama,
            bg=self.bg_utama,
        ).pack()

        tk.Label(
            header,
            text="UNPAM - 2026/2027",
            font=("Segoe UI", 12, "bold"),
            fg=self.teks_sub,
            bg=self.bg_utama,
        ).pack(pady=(3, 8))

        # Garis pemisah tipis sebagai pembeda tata letak
        tk.Frame(header, bg=self.garis_aksen, height=2, width=260).pack()

        menu_area = tk.Frame(self.root_frame, bg=self.bg_utama)
        menu_area.pack(fill="both", expand=True, pady=(6, 0))

        self.buat_tombol_blok(
            menu_area,
            "1. Analisis Nilai Matriks / Array",
            self.btn1_bg,
            self.btn1_hover,
            self.buka_menu_matriks,
            tinggi=3,
        ).pack(fill="x", pady=(0, 14))

        self.buat_tombol_blok(
            menu_area,
            "2. Sistem Kasir Sederhana",
            self.btn2_bg,
            self.btn2_hover,
            self.buka_menu_kasir,
            tinggi=3,
        ).pack(fill="x", pady=(0, 14))

        self.buat_tombol_blok(
            menu_area,
            "Keluar",
            self.btn3_bg,
            self.btn3_hover,
            self.destroy,
            tinggi=2,
        ).pack(fill="x")

    # =========================================================================
    # 1. ANALISIS NILAI MATRIKS / ARRAY
    # =========================================================================
    def buka_menu_matriks(self) -> None:
        self.bersihkan_layar()

        top = tk.Frame(self.root_frame, bg=self.bg_utama)
        top.pack(fill="x", pady=(0, 12))

        tk.Label(
            top,
            text="1. ANALISIS NILAI MATRIKS / ARRAY",
            font=("Segoe UI", 14, "bold"),
            fg=self.teks_utama,
            bg=self.bg_utama,
        ).pack(side="left")

        tk.Button(
            top,
            text="Kembali",
            font=("Segoe UI", 10, "bold"),
            fg="#FFFFFF",
            bg=self.btn3_bg,
            activebackground=self.btn3_hover,
            activeforeground="#FFFFFF",
            relief="flat",
            padx=14,
            pady=5,
            cursor="hand2",
            command=self.tampilkan_menu_utama,
        ).pack(side="right")

        ukuran_box = tk.Frame(self.root_frame, bg=self.bg_panel, padx=14, pady=10)
        ukuran_box.pack(fill="x", pady=(0, 10))

        tk.Label(
            ukuran_box,
            text="Jumlah Baris (1-5):",
            font=("Segoe UI", 10, "bold"),
            fg=self.teks_utama,
            bg=self.bg_panel,
        ).pack(side="left")

        spin_baris = tk.Spinbox(
            ukuran_box, from_=1, to=5, width=4, font=("Segoe UI", 11), justify="center"
        )
        spin_baris.delete(0, "end")
        spin_baris.insert(0, str(self.baris_aktif))
        spin_baris.pack(side="left", padx=(6, 16))

        tk.Label(
            ukuran_box,
            text="Jumlah Kolom (1-5):",
            font=("Segoe UI", 10, "bold"),
            fg=self.teks_utama,
            bg=self.bg_panel,
        ).pack(side="left")

        spin_kolom = tk.Spinbox(
            ukuran_box, from_=1, to=5, width=4, font=("Segoe UI", 11), justify="center"
        )
        spin_kolom.delete(0, "end")
        spin_kolom.insert(0, str(self.kolom_aktif))
        spin_kolom.pack(side="left", padx=(6, 16))

        grid_box = tk.Frame(self.root_frame, bg=self.bg_panel, padx=14, pady=12)
        grid_box.pack(fill="both", expand=True, pady=(0, 10))

        teks_hasil = tk.StringVar(
            value="Total: -  |  Rata-rata: -  |  Nilai Maksimum: -"
        )
        cells: list[list[tk.Entry]] = []

        def buat_grid() -> None:
            try:
                r = int(spin_baris.get().strip())
                c = int(spin_kolom.get().strip())
            except ValueError:
                messagebox.showerror("Error Input", "Baris dan kolom harus berupa angka bulat.")
                return

            if not (1 <= r <= 5 and 1 <= c <= 5):
                messagebox.showerror("Error Batas", "Baris dan kolom harus antara 1 sampai 5.")
                return

            self.baris_aktif = r
            self.kolom_aktif = c

            for w in grid_box.winfo_children():
                w.destroy()
            cells.clear()

            tk.Label(
                grid_box,
                text=f"Elemen Matriks [{r}x{c}]:",
                font=("Segoe UI", 10, "bold"),
                fg=self.teks_sub,
                bg=self.bg_panel,
            ).pack(anchor="w", pady=(0, 6))

            inner = tk.Frame(grid_box, bg=self.bg_panel)
            inner.pack()

            for i in range(r):
                baris_entry: list[tk.Entry] = []
                for j in range(c):
                    inp = tk.Entry(
                        inner,
                        width=8,
                        font=("Consolas", 12, "bold"),
                        justify="center",
                        bg=self.bg_input,
                        fg=self.teks_utama,
                        insertbackground=self.teks_utama,
                        relief="solid",
                        bd=1,
                    )
                    inp.grid(row=i, column=j, padx=5, pady=5, ipady=4)
                    inp.insert(0, str(self.matriks[i][j]) if self.matriks_terisi else "0")
                    baris_entry.append(inp)
                cells.append(baris_entry)

        def proses_matriks() -> None:
            if not cells:
                buat_grid()

            r = len(cells)
            c = len(cells[0]) if r > 0 else 0
            if r == 0 or c == 0:
                return

            total = 0
            maks = None

            for i in range(r):
                for j in range(c):
                    raw = cells[i][j].get().strip()
                    try:
                        val = int(raw)
                    except ValueError:
                        messagebox.showerror(
                            "Error Input",
                            f"Elemen [{i}][{j}] ('{raw}') harus bilangan bulat.",
                        )
                        cells[i][j].focus_set()
                        return

                    self.matriks[i][j] = val
                    total += val
                    if maks is None or val > maks:
                        maks = val

            self.matriks_terisi = True
            rata = total / (r * c)
            teks_hasil.set(
                f"Total: {total}  |  Rata-rata: {rata:.2f}  |  Nilai Maksimum: {maks}"
            )

        tk.Button(
            ukuran_box,
            text="Terapkan Ukuran",
            font=("Segoe UI", 10, "bold"),
            fg="#FFFFFF",
            bg=self.btn1_bg,
            activebackground=self.btn1_hover,
            activeforeground="#FFFFFF",
            relief="flat",
            padx=12,
            pady=4,
            cursor="hand2",
            command=buat_grid,
        ).pack(side="left")

        buat_grid()

        self.buat_tombol_blok(
            self.root_frame,
            "Hitung Total, Rata-rata & Nilai Maksimum",
            self.btn2_bg,
            self.btn2_hover,
            proses_matriks,
            tinggi=2,
            ukuran_font=11,
        ).pack(fill="x", pady=(0, 10))

        output_box = tk.Frame(self.root_frame, bg=self.bg_panel, padx=14, pady=10)
        output_box.pack(fill="x")

        tk.Label(
            output_box,
            textvariable=teks_hasil,
            font=("Segoe UI", 11, "bold"),
            fg="#C4B5FD",
            bg=self.bg_panel,
        ).pack()

    # =========================================================================
    # 2. SISTEM KASIR SEDERHANA
    # =========================================================================
    def buka_menu_kasir(self) -> None:
        self.bersihkan_layar()

        top = tk.Frame(self.root_frame, bg=self.bg_utama)
        top.pack(fill="x", pady=(0, 12))

        tk.Label(
            top,
            text="2. SISTEM KASIR SEDERHANA",
            font=("Segoe UI", 14, "bold"),
            fg=self.teks_utama,
            bg=self.bg_utama,
        ).pack(side="left")

        tk.Button(
            top,
            text="Kembali",
            font=("Segoe UI", 10, "bold"),
            fg="#FFFFFF",
            bg=self.btn3_bg,
            activebackground=self.btn3_hover,
            activeforeground="#FFFFFF",
            relief="flat",
            padx=14,
            pady=5,
            cursor="hand2",
            command=self.tampilkan_menu_utama,
        ).pack(side="right")

        form_box = tk.Frame(self.root_frame, bg=self.bg_panel, padx=12, pady=10)
        form_box.pack(fill="x", pady=(0, 10))

        tk.Label(
            form_box, text="Nama:", font=("Segoe UI", 10, "bold"),
            fg=self.teks_utama, bg=self.bg_panel
        ).grid(row=0, column=0, padx=(0, 4))
        inp_nama = tk.Entry(form_box, width=20, font=("Segoe UI", 10))
        inp_nama.grid(row=0, column=1, padx=(0, 10))

        tk.Label(
            form_box, text="Harga:", font=("Segoe UI", 10, "bold"),
            fg=self.teks_utama, bg=self.bg_panel
        ).grid(row=0, column=2, padx=(0, 4))
        inp_harga = tk.Entry(form_box, width=11, font=("Segoe UI", 10))
        inp_harga.grid(row=0, column=3, padx=(0, 10))

        tk.Label(
            form_box, text="Qty:", font=("Segoe UI", 10, "bold"),
            fg=self.teks_utama, bg=self.bg_panel
        ).grid(row=0, column=4, padx=(0, 4))
        inp_qty = tk.Entry(form_box, width=6, font=("Segoe UI", 10))
        inp_qty.grid(row=0, column=5, padx=(0, 10))

        tabel_box = tk.Frame(self.root_frame, bg=self.bg_panel, padx=10, pady=10)
        tabel_box.pack(fill="both", expand=True, pady=(0, 10))

        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "UAS.Treeview",
            background=self.bg_input,
            foreground=self.teks_utama,
            fieldbackground=self.bg_input,
            rowheight=26,
            font=("Segoe UI", 10),
        )
        style.configure(
            "UAS.Treeview.Heading",
            background=self.garis_aksen,
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
        )

        cols = ("no", "item", "qty", "harga", "subtotal")
        tree = ttk.Treeview(tabel_box, columns=cols, show="headings", height=6, style="UAS.Treeview")
        tree.heading("no", text="No")
        tree.heading("item", text="Item")
        tree.heading("qty", text="Qty")
        tree.heading("harga", text="Harga")
        tree.heading("subtotal", text="Subtotal")

        tree.column("no", width=45, anchor="center")
        tree.column("item", width=230, anchor="w")
        tree.column("qty", width=60, anchor="center")
        tree.column("harga", width=130, anchor="e")
        tree.column("subtotal", width=140, anchor="e")
        tree.pack(fill="both", expand=True)

        total_var = tk.StringVar(value="Total Bayar: Rp0")

        def muat_ulang() -> int:
            for item_id in tree.get_children():
                tree.delete(item_id)
            total = 0
            for idx, (n, h, q) in enumerate(self.keranjang, start=1):
                sub = h * q
                total += sub
                tree.insert("", "end", values=(idx, n, q, format_rupiah(h), format_rupiah(sub)))
            total_var.set(f"Total Bayar: {format_rupiah(total)}")
            return total

        def tambah_item() -> None:
            if len(self.keranjang) >= 50:
                messagebox.showwarning("Batas Item", "Maksimal 50 item.")
                return

            nama = inp_nama.get().strip()
            if not nama:
                messagebox.showerror("Error Input", "Nama item tidak boleh kosong.")
                return

            try:
                harga = int(inp_harga.get().strip())
                qty = int(inp_qty.get().strip())
            except ValueError:
                messagebox.showerror("Error Input", "Harga dan Qty harus berupa angka bulat.")
                return

            if harga <= 0 or qty <= 0:
                messagebox.showerror("Error Nilai", "Harga dan Qty harus lebih dari 0.")
                return

            self.keranjang.append((nama, harga, qty))
            inp_nama.delete(0, "end")
            inp_harga.delete(0, "end")
            inp_qty.delete(0, "end")
            inp_nama.focus_set()
            muat_ulang()

        tk.Button(
            form_box,
            text="Tambah Item",
            font=("Segoe UI", 10, "bold"),
            fg="#FFFFFF",
            bg=self.btn2_bg,
            activebackground=self.btn2_hover,
            activeforeground="#FFFFFF",
            relief="flat",
            padx=12,
            pady=4,
            cursor="hand2",
            command=tambah_item,
        ).grid(row=0, column=6)

        muat_ulang()

        bayar_box = tk.Frame(self.root_frame, bg=self.bg_panel, padx=12, pady=10)
        bayar_box.pack(fill="x")

        tk.Label(
            bayar_box,
            textvariable=total_var,
            font=("Segoe UI", 11, "bold"),
            fg="#6EE7B7",
            bg=self.bg_panel,
        ).pack(side="left")

        tk.Label(
            bayar_box,
            text="Bayar (Rp):",
            font=("Segoe UI", 10, "bold"),
            fg=self.teks_utama,
            bg=self.bg_panel,
        ).pack(side="left", padx=(18, 6))

        inp_bayar = tk.Entry(bayar_box, width=13, font=("Segoe UI", 10))
        inp_bayar.pack(side="left", padx=(0, 10))

        def bayar_dan_cetak() -> None:
            if not self.keranjang:
                messagebox.showinfo("Kosong", "Belum ada item di daftar belanja.")
                return

            total = sum(h * q for _, h, q in self.keranjang)
            try:
                bayar = int(inp_bayar.get().strip())
            except ValueError:
                messagebox.showerror("Error Input", "Nominal bayar harus berupa angka.")
                return

            if bayar < total:
                messagebox.showerror(
                    "Kurang Bayar",
                    f"Uang bayar ({format_rupiah(bayar)}) kurang dari total ({format_rupiah(total)}).",
                )
                return

            kembalian = bayar - total
            daftar_teks = "\n".join(
                f"{i}. {n} | {q} x {format_rupiah(h)} = {format_rupiah(h * q)}"
                for i, (n, h, q) in enumerate(self.keranjang, start=1)
            )
            struk = (
                "=== STRUK PEMBAYARAN ===\n\n"
                f"{daftar_teks}\n"
                "--------------------------\n"
                f"Total Bayar : {format_rupiah(total)}\n"
                f"Uang Bayar  : {format_rupiah(bayar)}\n"
                f"Kembalian   : {format_rupiah(kembalian)}\n"
                "=========================="
            )
            messagebox.showinfo("Struk Pembayaran", struk)
            self.keranjang.clear()
            inp_bayar.delete(0, "end")
            muat_ulang()

        tk.Button(
            bayar_box,
            text="Bayar & Cetak Struk",
            font=("Segoe UI", 10, "bold"),
            fg="#FFFFFF",
            bg=self.btn1_bg,
            activebackground=self.btn1_hover,
            activeforeground="#FFFFFF",
            relief="flat",
            padx=12,
            pady=4,
            cursor="hand2",
            command=bayar_dan_cetak,
        ).pack(side="right")


if __name__ == "__main__":
    app = AplikasiUASAlgo()
    app.mainloop()
