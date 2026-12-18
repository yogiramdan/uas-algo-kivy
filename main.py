import importlib
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput


def run_matriks_demo(matrix_a, matrix_b):
    """Coba panggil fungsi dari soal1_matriks.py jika ada, fallback ke penjumlahan."""
    try:
        mod = importlib.import_module("soal1_matriks")
        for fn_name in ("tambah_matriks", "jumlah_matriks", "solve", "main"):
            fn = getattr(mod, fn_name, None)
            if callable(fn):
                try:
                    return str(fn(matrix_a, matrix_b))
                except TypeError:
                    pass
    except Exception as exc:
        return f"Catatan import soal1_matriks: {exc}"

    if len(matrix_a) == len(matrix_b) and len(matrix_a[0]) == len(matrix_b[0]):
        hasil = [
            [matrix_a[i][j] + matrix_b[i][j] for j in range(len(matrix_a[0]))]
            for i in range(len(matrix_a))
        ]
        return f"Hasil A + B (fallback):\n{hasil}"
    return "Ukuran matriks A dan B harus sama."


class UasAlgoRoot(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=16, spacing=12, **kwargs)

        self.add_widget(Label(text="UAS-ALGO Kivy (Matriks & Kasir)", size_hint_y=None, height=48))

        nav = BoxLayout(size_hint_y=None, height=48, spacing=8)
        btn_matriks = Button(text="Modul Matriks")
        btn_kasir = Button(text="Modul Kasir")
        btn_matriks.bind(on_press=lambda *_: self.show_matriks())
        btn_kasir.bind(on_press=lambda *_: self.show_kasir())
        nav.add_widget(btn_matriks)
        nav.add_widget(btn_kasir)
        self.add_widget(nav)

        self.content = BoxLayout(orientation="vertical", spacing=8)
        self.add_widget(self.content)
        self.show_matriks()

    def show_matriks(self):
        self.content.clear_widgets()
        self.input_a = TextInput(text="1,2;3,4", hint_text="Matriks A (contoh: 1,2;3,4)", size_hint_y=None, height=60)
        self.input_b = TextInput(text="5,6;7,8", hint_text="Matriks B (contoh: 5,6;7,8)", size_hint_y=None, height=60)
        btn_hitung = Button(text="Hitung Matriks", size_hint_y=None, height=48)
        self.output_matriks = Label(text="Status: soal1_matriks.py terdeteksi", halign="left", valign="top")
        self.output_matriks.bind(size=lambda w, s: setattr(w, "text_size", (s[0], None)))

        btn_hitung.bind(on_press=self.hitung_matriks)
        self.content.add_widget(self.input_a)
        self.content.add_widget(self.input_b)
        self.content.add_widget(btn_hitung)
        self.content.add_widget(ScrollView(do_scroll_x=False).also if False else self.output_matriks)

    def hitung_matriks(self, *_):
        try:
            a = [[float(x) for x in row.split(",")] for row in self.input_a.text.strip().split(";")]
            b = [[float(x) for x in row.split(",")] for row in self.input_b.text.strip().split(";")]
            self.output_matriks.text = run_matriks_demo(a, b)
        except Exception as exc:
            self.output_matriks.text = f"Input tidak valid: {exc}"

    def show_kasir(self):
        self.content.clear_widgets()
        self.harga_input = TextInput(text="15000", hint_text="Harga satuan", size_hint_y=None, height=56)
        self.qty_input = TextInput(text="2", hint_text="Jumlah item", size_hint_y=None, height=56)
        self.bayar_input = TextInput(text="50000", hint_text="Uang bayar", size_hint_y=None, height=56)
        btn_proses = Button(text="Hitung Struk Kasir", size_hint_y=None, height=48)
        self.output_kasir = Label(text="Masukkan harga, jumlah, dan uang bayar.")

        btn_proses.bind(on_press=self.hitung_kasir)
        self.content.add_widget(self.harga_input)
        self.content.add_widget(self.qty_input)
        self.content.add_widget(self.bayar_input)
        self.content.add_widget(btn_proses)
        self.content.add_widget(self.output_kasir)

    def hitung_kasir(self, *_):
        try:
            harga = float(self.harga_input.text)
            qty = int(float(self.qty_input.text))
            bayar = float(self.bayar_input.text)
            total = harga * qty
            kembali = bayar - total
            self.output_kasir.text = f"Total: Rp{total:,.0f}\nBayar: Rp{bayar:,.0f}\nKembalian: Rp{kembali:,.0f}"
        except Exception as exc:
            Popup(title="Error", content=Label(text=str(exc)), size_hint=(0.8, 0.3)).open()


class UasAlgoApp(App):
    def build(self):
        return UasAlgoRoot()


if __name__ == "__main__":
    UasAlgoApp().run()
