import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

# ==================== DADUS GLOBAL ====================
STOK_INISIAL = 20000
stok = STOK_INISIAL
emprestimu = []          # lista emprestimu ativu
id_kontador = 1          # ba ID úniku

# ==================== FUNSAUN AJUDA ====================
def atualiza_label_stok():
    label_stok.config(text=f"Stock Disponivel: {stok} piring")

def refres_lista():
    """Hamoos no enxe fali Treeview ho dadus emprestimu."""
    for row in tree.get_children():
        tree.delete(row)
    
    for p in emprestimu:
        tree.insert('', 'end', iid=p['id'], values=(
            p['id'],
            p['naran'],
            p['ktp'],
            p['helar'],
            p['total'],
            p['loron_empresta'].strftime("%d-%m-%Y")
        ))

def hamoos_form():
    entry_naran.delete(0, tk.END)
    entry_ktp.delete(0, tk.END)
    entry_helar.delete(0, tk.END)
    entry_total.delete(0, tk.END)

# ==================== FUNSAUN EMPRESTA ====================
def empresta_piring():
    global stok, id_kontador

    naran = entry_naran.get().strip()
    ktp = entry_ktp.get().strip()
    helar = entry_helar.get().strip()
    total_str = entry_total.get().strip()

    # Validasaun
    if not naran:
        messagebox.showwarning("Input Mamuk", "Naran tenke prenxe.")
        return
    if not ktp:
        messagebox.showwarning("Input Mamuk", "Numeru KTP tenke prenxe.")
        return
    if not helar:
        messagebox.showwarning("Input Mamuk", "Helar tenke prenxe.")
        return
    if not total_str:
        messagebox.showwarning("Input Mamuk", "Total piring tenke prenxe.")
        return
    
    try:
        total = int(total_str)
    except ValueError:
        messagebox.showerror("Input Sala", "Total piring tenke numeru.")
        return
    
    if total <= 0:
        messagebox.showerror("Input Sala", "Total piring minimu 1.")
        return
    
    if total > stok:
        messagebox.showerror("Stock La Toman", 
                             f"Stock disponivel de'it {stok} piring.\nLa bele empresta {total} piring.")
        return
    
    # Hamenus stok
    stok -= total
    atualiza_label_stok()
    
    # Rai dadus emprestimu
    dadus_foun = {
        'id': id_kontador,
        'naran': naran,
        'ktp': ktp,
        'helar': helar,
        'total': total,
        'loron_empresta': date.today()
    }
    emprestimu.append(dadus_foun)
    id_kontador += 1
    
    refres_lista()
    hamoos_form()
    
    messagebox.showinfo("Susesu", f"Susesu empresta {total} piring.")

# ==================== FUNSAUN FALI ====================
def fali_piring():
    global stok

    seleciona = tree.selection()
    if not seleciona:
        messagebox.showwarning("La Iha Hili", 
                               "Hili dadus emprestimu atu fali.")
        return
    
    transasaun_id = int(seleciona[0])
    
    # Buka dadus tuir ID
    dadus_empresta = None
    for p in emprestimu:
        if p['id'] == transasaun_id:
            dadus_empresta = p
            break
    
    if not dadus_empresta:
        messagebox.showerror("Erru", "Dadus la hetan.")
        return
    
    # Kalkula tempu aluga (loron)
    loron_empresta = dadus_empresta['loron_empresta']
    loron_fali = date.today()
    diferensa = (loron_fali - loron_empresta).days
    if diferensa < 1:
        diferensa = 1   # minimu 1 loron
    
    total_piring = dadus_empresta['total']
    kustu = total_piring * diferensa * 0.05   # $0.05/piring/loron
    
    # Aumenta fila stok
    stok += total_piring
    atualiza_label_stok()
    
    # Hahu husi lista emprestimu
    emprestimu.remove(dadus_empresta)
    refres_lista()
    
    # Hatudu detalhe fali
    messagebox.showinfo(
        "Fali Susesu",
        f"Naran: {dadus_empresta['naran']}\n"
        f"KTP: {dadus_empresta['ktp']}\n"
        f"Total piring: {total_piring}\n"
        f"Tempu aluga: {diferensa} loron\n"
        f"Kustu total: ${kustu:.2f}\n\n"
        f"Stock agora: {stok} piring."
    )

# ==================== SETUP GUI ====================
window = tk.Tk()
window.title("Sistema Aluga Piring - $0.05/piring/loron")
window.geometry("900x600")
window.resizable(False, False)

# ===== 1. FRAME LEE: INFORMASAUN STOCK =====
frame_leten = tk.Frame(window, bg="#2c3e50", height=80)
frame_leten.pack(fill=tk.X)

label_stok = tk.Label(
    frame_leten,
    text=f"Stock Disponivel: {stok} piring",
    font=("Arial", 18, "bold"),
    fg="white",
    bg="#2c3e50"
)
label_stok.pack(pady=20)

# ===== 2. FRAME KLARU: FORM EMPRESTA + LISTA =====
frame_klaru = tk.Frame(window)
frame_klaru.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# --- 2A. KARUK: FORMULÁRIU EMPRESTIMU ---
frame_form = tk.LabelFrame(frame_klaru, text="📋 Formuláriu Emprestimu", font=("Arial", 12, "bold"))
frame_form.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0,5))

# Naran
tk.Label(frame_form, text="Naran Kompletu:", font=("Arial", 10)).grid(row=0, column=0, sticky='w', padx=10, pady=5)
entry_naran = tk.Entry(frame_form, width=30, font=("Arial", 10))
entry_naran.grid(row=0, column=1, padx=10, pady=5)

# KTP
tk.Label(frame_form, text="Numeru KTP:", font=("Arial", 10)).grid(row=1, column=0, sticky='w', padx=10, pady=5)
entry_ktp = tk.Entry(frame_form, width=30, font=("Arial", 10))
entry_ktp.grid(row=1, column=1, padx=10, pady=5)

# Helar
tk.Label(frame_form, text="Helar:", font=("Arial", 10)).grid(row=2, column=0, sticky='w', padx=10, pady=5)
entry_helar = tk.Entry(frame_form, width=30, font=("Arial", 10))
entry_helar.grid(row=2, column=1, padx=10, pady=5)

# Total Piring
tk.Label(frame_form, text="Total Piring:", font=("Arial", 10)).grid(row=3, column=0, sticky='w', padx=10, pady=5)
entry_total = tk.Entry(frame_form, width=30, font=("Arial", 10))
entry_total.grid(row=3, column=1, padx=10, pady=5)

# Tombol EMPRESTA
btn_empresta = tk.Button(
    frame_form,
    text="✅ EMPRESTA",
    command=empresta_piring,
    bg="#27ae60",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=20,
    pady=5
)
btn_empresta.grid(row=4, column=0, columnspan=2, pady=20)

# --- 2B. LOOS: LISTA EMPRESTIMU ATIVU ---
frame_lista = tk.LabelFrame(frame_klaru, text="📌 Lista Emprestimu Ativu", font=("Arial", 12, "bold"))
frame_lista.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5,0))

# Treeview ho scrollbar
tree_frame = tk.Frame(frame_lista)
tree_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

scrollbar = tk.Scrollbar(tree_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

columns = ('id', 'naran', 'ktp', 'helar', 'total', 'loron_empresta')
tree = ttk.Treeview(
    tree_frame,
    columns=columns,
    show='headings',
    yscrollcommand=scrollbar.set,
    height=15
)
scrollbar.config(command=tree.yview)

# Luan koluna
tree.column('id', width=30, anchor='center')
tree.column('naran', width=120)
tree.column('ktp', width=100)
tree.column('helar', width=150)
tree.column('total', width=70, anchor='center')
tree.column('loron_empresta', width=100, anchor='center')

# Titulu koluna
tree.heading('id', text='ID')
tree.heading('naran', text='Naran')
tree.heading('ktp', text='KTP')
tree.heading('helar', text='Helar')
tree.heading('total', text='Total')
tree.heading('loron_empresta', text='Loron Emprest.')

tree.pack(fill=tk.BOTH, expand=True)

# ===== 3. FRAME OKOS: TOMBOL FALI =====
frame_okos = tk.Frame(window, bg="#ecf0f1", height=70)
frame_okos.pack(fill=tk.X, side=tk.BOTTOM)

btn_fali = tk.Button(
    frame_okos,
    text="🔄 FALI HILI",
    command=fali_piring,
    bg="#e67e22",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=30,
    pady=5
)
btn_fali.pack(pady=15)

# ===== 4. INÍCIU: HATUDU STOK NO LISTA =====
atualiza_label_stok()
refres_lista()

window.mainloop()