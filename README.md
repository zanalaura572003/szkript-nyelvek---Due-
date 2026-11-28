# szkript-nyelvek---Due-
DUE beadandó projekt
Zana Laura D2QGYS
## Feladat leírása
A program egy grafikus felülettel (GUI) rendelkező jegyfoglaló és jegykezelő rendszer. 
A felhasználó megadhatja a vásárló nevét, a választott jegy típusát (diák, felnőtt, nyugdíjas) és a kívánt darabszámot. 

A rendszer kiszámítja a fizetendő összeget, automatikusan figyelembe véve egy 20%-os délutáni kedvezményt (ha a foglalás 12:00 után történik). A sikeres foglalásokat a program dátummal és pontos időponttal ellátva elmenti egy `foglalasok.txt` szöveges fájlba.

## Modulok és a modulokban használt függvények

### 1. `tkinter` és `tkinter.messagebox` (Grafikus felület)
* `tk.Tk()` - A főablak létrehozása
* `messagebox.showinfo()` - Tájékoztató ablak megjelenítése sikeres foglaláskor
* `messagebox.showwarning()` - Figyelmeztető ablak hiányzó adatok esetén
* `messagebox.showerror()` - Hibaüzenet megjelenítése hibás adatok esetén

### 2. `datetime` (Dátum- és időkezelés)
* `datetime.now()` - A pontos aktuális dátum és idő lekérése
* `datetime.now().hour` - Az aktuális óra lekérése a délutáni kedvezmény megállapításához
* `strftime()` - A dátum és idő szöveges formázása

### 3. `os` (Rendszer- és könyvtárkezelés)
* `os.path.exists()` - Ellenőrzi a mentési könyvtár létezését

### 4. `jegy_kezeles_ZL` (Saját modul)
* `ar_szamitas_ZL()` - Kiszámítja a jegyek árát a típus, a darabszám és az időpont (délutáni kedvezmény) alapján
* `fajlba_iras_ZL()` - Elmenti a foglalási adatokat formázva a `foglalasok.txt` fájlba
* `vasarlas_esemeny_ZL()` - Kezeli a gombnyomás eseményét, elvégzi az adatellenőrzést és visszajelzést ad a felhasználónak

## Osztály(ok)
* `Jegyrendszer_ZL` - A jegyfoglaló alkalmazás főszerkezetét, a GUI elemeket és a vásárlási logikát magában foglaló osztály.
