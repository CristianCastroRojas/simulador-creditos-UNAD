import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

# ----------------------------
# CONSTANTS (From main.py)
# ----------------------------
NOMBRE_ESTUDIANTE = "Cristian Andres Castro Rojas"
NOMBRE_UNIVERSIDAD = "Universidad Nacional Abierta y a Distancia"
NOMBRE_CURSO = "Estructura de Datos - 301305A_2201"
CONTRASEÑA = "2046"
VALOR_CREDITO = 159000
DESCUENTO_ESTRATO = {1: 0.15, 2: 0.15, 3: 0.10, 4: 0.10, 5: 0.05, 6: 0.05}
DESCUENTO_CERTIFICADO_ELECTORAL = 0.10
GENEROS = ["Masculino", "Femenino"]
CERTIFICADOS_ELECTORALES = ["Si", "No"]

# ----------------------------
# MODERN THEME CONSTANTS
# ----------------------------
COLOR_PRIMARY = "#1a237e"  # Deep Indigo
COLOR_SECONDARY = "#303f9f"  # Indigo
COLOR_BG = "#f5f5f5"  # Light Gray
COLOR_WHITE = "#ffffff"
COLOR_ACCENT = "#ffd600"  # Amber
COLOR_TEXT = "#212121"
COLOR_ERROR = "#d32f2f"
FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_SUBTITLE = ("Segoe UI", 12, "bold")
FONT_LABEL = ("Segoe UI", 10)
FONT_VALUE = ("Segoe UI", 10, "bold")


class EnrollmentApp:
    def __init__(self, root):
        self.root = root
        self.root.title(f"Simulador de Matrícula - {NOMBRE_UNIVERSIDAD}")
        self.root.geometry("800x700")
        self.root.configure(bg=COLOR_BG)

        # Style Configuration
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.style.configure("TFrame", background=COLOR_BG)
        self.style.configure("Card.TFrame", background=COLOR_WHITE, relief="flat")
        self.style.configure(
            "Primary.TButton",
            foreground=COLOR_WHITE,
            background=COLOR_PRIMARY,
            font=("Segoe UI", 10, "bold"),
            padding=10,
        )
        self.style.map("Primary.TButton", background=[("active", COLOR_SECONDARY)])

        self.main_container = tk.Frame(self.root, bg=COLOR_BG)
        self.main_container.pack(fill="both", expand=True, padx=40, pady=40)

        self.show_login()

    def clear_container(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()

    # ----------------------------
    # SCREEN: LOGIN
    # ----------------------------
    def show_login(self):
        self.clear_container()

        # Center card
        login_card = tk.Frame(self.main_container, bg=COLOR_WHITE, padx=40, pady=40)
        login_card.place(relx=0.5, rely=0.5, anchor="center")

        # Title
        tk.Label(
            login_card,
            text="BIENVENIDO",
            font=FONT_TITLE,
            bg=COLOR_WHITE,
            fg=COLOR_PRIMARY,
        ).pack(pady=(0, 10))
        tk.Label(
            login_card,
            text=NOMBRE_ESTUDIANTE,
            font=FONT_LABEL,
            bg=COLOR_WHITE,
            fg=COLOR_TEXT,
        ).pack()
        tk.Label(
            login_card,
            text=NOMBRE_UNIVERSIDAD,
            font=("Segoe UI", 8),
            bg=COLOR_WHITE,
            fg="gray",
        ).pack(pady=(0, 20))

        tk.Label(
            login_card,
            text="Contraseña de Acceso",
            font=FONT_LABEL,
            bg=COLOR_WHITE,
            fg=COLOR_TEXT,
        ).pack(anchor="w")
        self.pass_entry = ttk.Entry(login_card, show="*", width=30)
        self.pass_entry.pack(pady=(5, 20))
        self.pass_entry.bind("<Return>", lambda e: self.handle_login())

        ttk.Button(
            login_card,
            text="INGRESAR",
            style="Primary.TButton",
            command=self.handle_login,
        ).pack(fill="x")

        self.pass_entry.focus_set()

    def handle_login(self):
        if self.pass_entry.get() == CONTRASEÑA:
            self.show_form()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta. Inténtalo de nuevo.")
            self.pass_entry.delete(0, tk.END)

    # ----------------------------
    # SCREEN: FORM
    # ----------------------------
    def show_form(self):
        self.clear_container()

        # Header
        header = tk.Frame(self.main_container, bg=COLOR_BG)
        header.pack(fill="x", pady=(0, 20))
        tk.Label(
            header,
            text="SOLICITUD DE INFORMACIÓN ACADÉMICA",
            font=FONT_TITLE,
            bg=COLOR_BG,
            fg=COLOR_PRIMARY,
        ).pack(side="left")

        # Main content area (Two columns)
        content = tk.Frame(self.main_container, bg=COLOR_BG)
        content.pack(fill="both", expand=True)

        # Left side: Inputs
        form_frame = tk.Frame(content, bg=COLOR_WHITE, padx=20, pady=20)
        form_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))

        self.create_input(form_frame, "Identificación (10 dígitos):", "id")
        self.create_input(form_frame, "Nombre Completo:", "nombre")
        self.create_input(form_frame, "Créditos a Matricular (1-21):", "creditos")

        # Dropdowns
        tk.Label(
            form_frame, text="Estrato (1-6):", font=FONT_LABEL, bg=COLOR_WHITE
        ).pack(anchor="w", pady=(10, 0))
        self.estrato_var = tk.StringVar(value="1")
        self.estrato_cb = ttk.Combobox(
            form_frame,
            textvariable=self.estrato_var,
            values=list(range(1, 7)),
            state="readonly",
        )
        self.estrato_cb.pack(fill="x", pady=5)

        tk.Label(form_frame, text="Género:", font=FONT_LABEL, bg=COLOR_WHITE).pack(
            anchor="w", pady=(10, 0)
        )
        self.genero_var = tk.StringVar(value=GENEROS[0])
        self.genero_cb = ttk.Combobox(
            form_frame, textvariable=self.genero_var, values=GENEROS, state="readonly"
        )
        self.genero_cb.pack(fill="x", pady=5)

        tk.Label(
            form_frame, text="¿Certificado Electoral?", font=FONT_LABEL, bg=COLOR_WHITE
        ).pack(anchor="w", pady=(10, 0))
        self.cert_var = tk.StringVar(value=CERTIFICADOS_ELECTORALES[1])
        self.cert_cb = ttk.Combobox(
            form_frame,
            textvariable=self.cert_var,
            values=CERTIFICADOS_ELECTORALES,
            state="readonly",
        )
        self.cert_cb.pack(fill="x", pady=5)

        ttk.Button(
            form_frame,
            text="CALCULAR MATRÍCULA",
            style="Primary.TButton",
            command=self.handle_calculation,
        ).pack(fill="x", pady=20)

        # Right side: Summary Dashboard (Empty initially)
        self.res_frame = tk.Frame(content, bg=COLOR_WHITE, padx=20, pady=20)
        self.res_frame.pack(side="right", fill="both", expand=True, padx=(10, 0))
        self.show_placeholder_result()

    def create_input(self, parent, label_text, attr_name):
        tk.Label(parent, text=label_text, font=FONT_LABEL, bg=COLOR_WHITE).pack(
            anchor="w", pady=(10, 0)
        )
        entry = ttk.Entry(parent)
        entry.pack(fill="x", pady=5)
        setattr(self, f"{attr_name}_entry", entry)

    def show_placeholder_result(self):
        for widget in self.res_frame.winfo_children():
            widget.destroy()
        tk.Label(
            self.res_frame,
            text="Resultados",
            font=FONT_TITLE,
            bg=COLOR_WHITE,
            fg=COLOR_PRIMARY,
        ).pack(pady=20)
        tk.Label(
            self.res_frame,
            text="Complete el formulario y presione 'Calcular'\n para ver el desglose de la matrícula.",
            font=FONT_LABEL,
            bg=COLOR_WHITE,
            fg="gray",
            justify="center",
        ).pack(expand=True)

    # ----------------------------
    # LOGIC: CALCULATION
    # ----------------------------
    def handle_calculation(self):
        # Validation
        val_id = self.id_entry.get()
        val_nombre = self.nombre_entry.get().strip()
        val_creditos = self.creditos_entry.get()

        if not val_id.isdigit() or len(val_id) != 10:
            messagebox.showerror(
                "Error de Validación",
                "La identificación debe ser numérica y de 10 dígitos.",
            )
            return

        if not val_nombre.replace(" ", "").isalpha() or val_nombre == "":
            messagebox.showerror(
                "Error de Validación", "El nombre solo debe contener letras."
            )
            return

        try:
            creditos = int(val_creditos)
            if creditos < 1 or creditos > 21:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Error de Validación",
                "La cantidad de créditos debe ser un número entre 1 y 21.",
            )
            return

        # Success - Logic
        datos = {
            "identificacion": val_id,
            "nombre": val_nombre,
            "creditos": creditos,
            "estrato": int(self.estrato_var.get()),
            "genero": self.genero_var.get(),
            "certificado_electoral": self.cert_var.get(),
        }

        # Calculate (Logic Ported)
        base = datos["creditos"] * VALOR_CREDITO
        d_estrato_pct = DESCUENTO_ESTRATO[datos["estrato"]]
        d_cert_pct = (
            DESCUENTO_CERTIFICADO_ELECTORAL
            if datos["certificado_electoral"] == "Si"
            else 0
        )

        monto_descuento = base * (d_estrato_pct + d_cert_pct)
        total = base - monto_descuento

        self.display_results(
            datos, base, d_estrato_pct, d_cert_pct, monto_descuento, total
        )

    def display_results(self, datos, base, d_est_pct, d_cert_pct, v_desc, v_final):
        for widget in self.res_frame.winfo_children():
            widget.destroy()

        tk.Label(
            self.res_frame,
            text="RESUMEN FINANCIERO",
            font=FONT_TITLE,
            bg=COLOR_WHITE,
            fg=COLOR_PRIMARY,
        ).pack(pady=(0, 20))

        # Info grid
        grid = tk.Frame(self.res_frame, bg=COLOR_WHITE)
        grid.pack(fill="x")

        self.add_res_row(grid, "Estudiante:", datos["nombre"])
        self.add_res_row(grid, "ID:", datos["identificacion"])
        self.add_res_row(grid, "Créditos:", str(datos["creditos"]))
        self.add_res_row(grid, "Fecha:", datetime.now().strftime("%Y-%m-%d"))

        tk.Frame(self.res_frame, height=2, bg=COLOR_BG).pack(fill="x", pady=20)

        # Money items
        self.add_res_row(grid, "Valor Base:", f"${base:,.0f}")
        self.add_res_row(
            grid,
            f"Descuento Estrato ({d_est_pct*100:.0f}%):",
            f"- ${base*d_est_pct:,.0f}",
        )
        self.add_res_row(
            grid,
            f"Descuento Electoral ({d_cert_pct*100:.0f}%):",
            f"- ${base*d_cert_pct:,.0f}",
        )

        total_frame = tk.Frame(self.res_frame, bg=COLOR_PRIMARY, padx=10, pady=10)
        total_frame.pack(fill="x", pady=20)
        tk.Label(
            total_frame,
            text="TOTAL A PAGAR",
            font=FONT_LABEL,
            bg=COLOR_PRIMARY,
            fg=COLOR_WHITE,
        ).pack()
        tk.Label(
            total_frame,
            text=f"${v_final:,.0f}",
            font=("Segoe UI", 24, "bold"),
            bg=COLOR_PRIMARY,
            fg=COLOR_ACCENT,
        ).pack()

        ttk.Button(
            self.res_frame,
            text="NUEVA SIMULACIÓN",
            style="Primary.TButton",
            command=self.show_form,
        ).pack(pady=10)

    def add_res_row(self, parent, label, value):
        row = tk.Frame(parent, bg=COLOR_WHITE)
        row.pack(fill="x", pady=2)
        tk.Label(row, text=label, font=FONT_LABEL, bg=COLOR_WHITE, fg="gray").pack(
            side="left"
        )
        tk.Label(row, text=value, font=FONT_VALUE, bg=COLOR_WHITE, fg=COLOR_TEXT).pack(
            side="right"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = EnrollmentApp(root)
    root.mainloop()
