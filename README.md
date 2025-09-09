# 🔐 Passwortgenerator mit Tkinter

Ein kleines **Python-Anfängerprojekt**, das zeigt, wie man mit **tkinter** ein grafisches Fenster erstellt und einen simplen **Passwortgenerator** baut.  
Ideal für absolute Einsteiger: wenig Code, sofort sichtbare Ergebnisse.

---

## 🚀 Funktionen
- Eingabe der gewünschten Passwortlänge per **Spinbox** (4–32 Zeichen)  
- Button zum **Generieren** eines zufälligen Passworts (Buchstaben + Zahlen)  
- Button zum **Kopieren** in die Zwischenablage  
- Anpassbare Fenstergröße und Schriftgröße  

---

## 🖥️ Code

```python
import tkinter as tk
import random
import string
import tkinter.font as tkFont

root = tk.Tk()
root.title("Passwortgenerator")
root.geometry("400x300")
root.option_add("*Font", tkFont.Font(family="Arial", size=64))

len_var = tk.IntVar(value=8)

tk.Label(root, text="Länge:").pack(pady=(10, 0))
tk.Spinbox(root, from_=4, to=32, textvariable=len_var, width=5).pack()

out = tk.Entry(root, width=25, justify="center")
out.pack(pady=8)

def gen():
    n = int(len_var.get())
    zeichen = string.ascii_letters + string.digits
    pwd = ""
    for i in range(n):
        pwd += random.choice(zeichen)
    out.delete(0, "end")
    out.insert(0, pwd)

def copy():
    root.clipboard_clear()
    root.clipboard_append(out.get())

tk.Button(root, text="Generieren", command=gen).pack(pady=4)
tk.Button(root, text="Kopieren", command=copy).pack()

root.mainloop()
```

---

## ▶️ Ausführen

Speichere den Code z. B. als `passwortgen.py` oder `main.py` und starte das Programm mit:

```bash
python passwortgen.py
```
oder
```bash
python main.py
```
---

## ⚙️ Anpassen
- Fenstergröße ändern:  
  ```python
  root.geometry("600x400")
  ```
- Schriftgröße ändern:  
  ```python
  root.option_add("*Font", tkFont.Font(family="Arial", size=20))
  ```
- Zeichensatz erweitern (z. B. Sonderzeichen):  
  ```python
  zeichen = string.ascii_letters + string.digits + string.punctuation
  ```

---

## 📚 Ideen zum Weiterbauen
- Checkbox „Sonderzeichen einbeziehen“  
- Mehrere Passwörter gleichzeitig erzeugen  
- Automatisches Speichern in eine Datei  
