from datetime import datetime
import os
import random
import tkinter as tk
from tkinter import messagebox


class Jegyrendszer_ZL:

    def __init__(self, root):
        self.app = root
        self.app.title("Jegyfoglaló Rendszer ZL")

        szelesseg = 400
        magassag = 320
        kepernyo_szelesseg = self.app.winfo_screenwidth()
        kepernyo_magassag = self.app.winfo_screenheight()
        x = (kepernyo_szelesseg // 2) - (szelesseg // 2)
        y = (kepernyo_magassag // 2) - (magassag // 2)
        self.app.geometry(f"{szelesseg}x{magassag}+{x}+{y}")
        self.app.resizable(False, False)

        self.cimke_nev = tk.Label(self.app, text="Vásárló neve:")
        self.cimke_nev.pack(pady=(15, 2))

        self.mezo_nev = tk.Entry(
            self.app, bg="white", fg="black", insertbackground="black", width=30
        )
        self.mezo_nev.pack(pady=2)

        self.cimke_tipus = tk.Label(
            self.app, text="Jegy típusa (diák/felnőtt/nyugdíjas):"
        )
        self.cimke_tipus.pack(pady=(10, 2))

        self.mezo_tipus = tk.Entry(
            self.app, bg="white", fg="black", insertbackground="black", width=30
        )
        self.mezo_tipus.pack(pady=2)

        self.cimke_db = tk.Label(self.app, text="Darabszám:")
        self.cimke_db.pack(pady=(10, 2))

        self.mezo_db = tk.Entry(
            self.app, bg="white", fg="black", insertbackground="black", width=30
        )
        self.mezo_db.pack(pady=2)

        self.gomb_vasarlas = tk.Button(
            self.app, text="Vásárlás", command=self.vasarlas_esemeny_ZL, width=15
        )
        self.gomb_vasarlas.pack(pady=20)

    def ar_szamitas_ZL(self, tipus, db):
        alapar = 0
        tipus_tisztitott = tipus.lower().strip()

        if tipus_tisztitott == "diák":
            alapar = 1000
        elif tipus_tisztitott == "felnőtt":
            alapar = 2500
        elif tipus_tisztitott == "nyugdíjas":
            alapar = 1500
        else:
            return 0, False

        teljes_ar = alapar * db
        mostani_ora = datetime.now().hour

        if mostani_ora >= 12:
            vegso_ar = int(teljes_ar * 0.8)
            van_kedvezmeny = True
        else:
            vegso_ar = teljes_ar
            van_kedvezmeny = False

        return vegso_ar, van_kedvezmeny

    def fajlba_iras_ZL(self, azonosito, nev, tipus, db, ar, kedvezmenyes):
        fajl_nev = "foglalasok.txt"
        mai_nap = datetime.today().strftime("%Y-%m-%d")
        pontos_ido = datetime.now().strftime("%H:%M:%S")
        kedvezmeny_szoveg = "Délutáni 20%" if kedvezmenyes else "Nincs"

        if not os.path.exists("."):
            os.makedirs(".")

        try:
            with open(fajl_nev, "a", encoding="utf-8") as fajl:
                sor = (
                    f"Kód: #{azonosito} | Dátum: {mai_nap} {pontos_ido} | Név:"
                    f" {nev.strip().ljust(18, ' ')} | Típus:"
                    f" {tipus.strip().ljust(10, ' ')} | Db: {str(db).ljust(3, ' ')} |"
                    f" Kedvezmény: {kedvezmeny_szoveg.ljust(12, ' ')} | Ár: {ar} Ft\n"
                )
                fajl.write(sor)
        except IOError as e:
            messagebox.showerror(
                "Fájlhiba", f"Hiba történt a fájlba írás során: {e}"
            )

    def vasarlas_esemeny_ZL(self):
        nev = self.mezo_nev.get()
        tipus = self.mezo_tipus.get()
        db_szoveg = self.mezo_db.get()

        if not nev.strip() or not tipus.strip() or not db_szoveg.strip():
            messagebox.showwarning("Figyelmeztetés", "Minden mezőt ki kell tölteni!")
            return

        try:
            db = int(db_szoveg)
            if db <= 0:
                messagebox.showerror(
                    "Hiba", "A darabszámnak 0-nál nagyobbnak kell lennie!"
                )
                return
        except ValueError:
            messagebox.showerror("Hiba", "A darabszámnak egész számnak kell lennie!")
            return

        fizetendo, kedvezmenyes = self.ar_szamitas_ZL(tipus, db)

        if fizetendo == 0:
            messagebox.showerror(
                "Hiba", "Érvénytelen jegytípus! (diák/felnőtt/nyugdíjas)"
            )
            return

        foglalasi_kod = random.randint(1000, 9999)
        self.fajlba_iras_ZL(
            foglalasi_kod, nev, tipus, db, fizetendo, kedvezmenyes
        )

        uzenet = (
            f"Sikeres foglalás!\nFoglalási azonosító: #{foglalasi_kod}\nFizetendő"
            f" összeg: {fizetendo} Ft"
        )
        if kedvezmenyes:
            uzenet += "\n(Tartalmazza a 20%-os délutáni kedvezményt!)"

        messagebox.showinfo("Siker", uzenet)

        self.mezo_nev.delete(0, tk.END)
        self.mezo_tipus.delete(0, tk.END)
        self.mezo_db.delete(0, tk.END)
