import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from config import APP_TITLE, APP_WIDTH, APP_HEIGHT, APP_BG_COLOR
from bce_api import descargar_xml_bce
from xml_parser import ParseadorXMLBCE
from conversor import ConversorDivisas

# Clase principal de la aplicación gráfica.
class AplicacionConversorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
        self.root.configure(bg=APP_BG_COLOR)
        
        # Variables de datos
        self.parseador = ParseadorXMLBCE()
        self.conversor = None
        self.xml_window = None  # Ventana para mostrar XML raw
        
        # Crear interfaz
        self.crear_widgets()
        
        # Cargar datos automáticamente al iniciar
        self.cargar_datos()
    
# Crea todos los elementos visuales de la interfaz
    def crear_widgets(self):
        # ===== SECCIÓN SUPERIOR: Título e información =====
        frame_header = tk.Frame(self.root, bg="#2c3e50", pady=15)
        frame_header.pack(fill=tk.X)
        
        titulo = tk.Label(
            frame_header,
            text=APP_TITLE,
            font=("Arial", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        titulo.pack()
        
        subtitulo = tk.Label(
            frame_header,
            text="Esta aplicación consume XML en tiempo real del Banco Central Europeo",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        subtitulo.pack()
        
        # ===== SECCIÓN: Controles =====
        frame_controles = tk.Frame(self.root, bg=APP_BG_COLOR, pady=10)
        frame_controles.pack()
        
        # Botón para ver XML raw
        self.btn_ver_xml = tk.Button(
            frame_controles,
            text="Ver Estructura XML recibida (Raw Data)",
            command=self.mostrar_xml_raw,
            bg="#3498db",
            fg="white",
            font=("Arial", 10),
            cursor="hand2",
            state=tk.DISABLED
        )
        self.btn_ver_xml.pack(side=tk.LEFT, padx=5)
        
        # Botón para recargar datos
        btn_recargar = tk.Button(
            frame_controles,
            text="🔄 Recargar Datos",
            command=self.cargar_datos,
            bg="#27ae60",
            fg="white",
            font=("Arial", 10),
            cursor="hand2"
        )
        btn_recargar.pack(side=tk.LEFT, padx=5)
        
        # Label de estado
        self.label_estado = tk.Label(
            self.root,
            text="Cargando datos...",
            font=("Arial", 10, "italic"),
            bg=APP_BG_COLOR,
            fg="#7f8c8d"
        )
        self.label_estado.pack(pady=5)
        
        # ===== CONTENEDOR PRINCIPAL CON DOS COLUMNAS =====
        frame_principal = tk.Frame(self.root, bg=APP_BG_COLOR)
        frame_principal.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # --- COLUMNA IZQUIERDA: Conversor ---
        frame_conversor = tk.LabelFrame(
            frame_principal,
            text="💱 Conversor de Divisas",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#2c3e50",
            padx=20,
            pady=20
        )
        frame_conversor.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Cantidad
        tk.Label(
            frame_conversor,
            text="Cantidad:",
            font=("Arial", 10),
            bg="white"
        ).grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.entry_cantidad = tk.Entry(
            frame_conversor,
            font=("Arial", 12),
            width=20
        )
        self.entry_cantidad.grid(row=0, column=1, pady=5, padx=5)
        self.entry_cantidad.insert(0, "100.00")
        
        # Moneda origen
        tk.Label(
            frame_conversor,
            text="De:",
            font=("Arial", 10),
            bg="white"
        ).grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.combo_origen = ttk.Combobox(
            frame_conversor,
            font=("Arial", 12),
            width=18,
            state="readonly"
        )
        self.combo_origen.grid(row=1, column=1, pady=5, padx=5)
        
        # Moneda destino
        tk.Label(
            frame_conversor,
            text="A:",
            font=("Arial", 10),
            bg="white"
        ).grid(row=2, column=0, sticky=tk.W, pady=5)
        
        self.combo_destino = ttk.Combobox(
            frame_conversor,
            font=("Arial", 12),
            width=18,
            state="readonly"
        )
        self.combo_destino.grid(row=2, column=1, pady=5, padx=5)
        
        # Botón calcular
        btn_calcular = tk.Button(
            frame_conversor,
            text="Calcular Conversión",
            command=self.calcular_conversion,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 12, "bold"),
            cursor="hand2",
            pady=10
        )
        btn_calcular.grid(row=3, column=0, columnspan=2, pady=15, sticky=tk.EW)
        
        # Resultado
        frame_resultado = tk.Frame(frame_conversor, bg="#ecf0f1", relief=tk.RIDGE, bd=2)
        frame_resultado.grid(row=4, column=0, columnspan=2, pady=10, sticky=tk.EW)
        
        tk.Label(
            frame_resultado,
            text="Valor convertido:",
            font=("Arial", 10),
            bg="#ecf0f1"
        ).pack(pady=(10, 0))
        
        self.label_resultado = tk.Label(
            frame_resultado,
            text="0.00",
            font=("Arial", 18, "bold"),
            bg="#ecf0f1",
            fg="#27ae60"
        )
        self.label_resultado.pack(pady=5)
        
        self.label_tasa = tk.Label(
            frame_resultado,
            text="↑ Tipo de cambio: -",
            font=("Arial", 9, "italic"),
            bg="#ecf0f1",
            fg="#7f8c8d"
        )
        self.label_tasa.pack(pady=(0, 10))
        
        # --- COLUMNA DERECHA: Tabla de tasas ---
        frame_tabla = tk.LabelFrame(
            frame_principal,
            text="📊 Tabla de Tipos de Cambio (Base EUR)",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#2c3e50",
            padx=10,
            pady=10
        )
        frame_tabla.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Crear Treeview para la tabla
        self.tree = ttk.Treeview(
            frame_tabla,
            columns=("Moneda", "Tasa"),
            show="headings",
            height=20
        )
        
        self.tree.heading("Moneda", text="Moneda")
        self.tree.heading("Tasa", text="Tasa (1 EUR =)")
        
        self.tree.column("Moneda", width=100, anchor=tk.CENTER)
        self.tree.column("Tasa", width=150, anchor=tk.CENTER)
        
        # Scrollbar para la tabla
        scrollbar = ttk.Scrollbar(frame_tabla, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    # Descarga el XML del BCE, lo parsea y actualiza la interfaz
    def cargar_datos(self):
        self.label_estado.config(text="Descargando datos del BCE...", fg="#e67e22")
        self.root.update()
        
        # Descargar XML
        xml_content = descargar_xml_bce()
        
        if xml_content is None:
            self.label_estado.config(text="✗ Error al conectar con el BCE", fg="#e74c3c")
            messagebox.showerror(
                "Error de Conexión",
                "No se pudo descargar los datos del BCE.\n"
                "Verifica tu conexión a Internet."
            )
            return
        
        # Parsear XML
        if not self.parseador.parsear_xml(xml_content):
            self.label_estado.config(text="✗ Error al procesar datos XML", fg="#e74c3c")
            messagebox.showerror(
                "Error de Parsing",
                "No se pudo procesar el XML recibido."
            )
            return
        
        # Crear conversor
        tasas = self.parseador.obtener_tasas()
        self.conversor = ConversorDivisas(tasas)
        
        # Actualizar interfaz
        self.actualizar_interfaz()
        
        fecha = self.parseador.obtener_fecha()
        self.label_estado.config(
            text=f"✓ Datos cargados. Fecha oficial: {fecha}",
            fg="#27ae60"
        )
        
        self.btn_ver_xml.config(state=tk.NORMAL)
    
# Actualiza los combos de monedas y la tabla con los datos cargados
    def actualizar_interfaz(self):       
        # Obtener lista de monedas
        monedas = self.parseador.obtener_lista_monedas()
        
        # Actualizar combos
        self.combo_origen['values'] = monedas
        self.combo_destino['values'] = monedas
        
        # Valores por defecto
        if 'EUR' in monedas:
            self.combo_origen.set('EUR')
        if 'USD' in monedas:
            self.combo_destino.set('USD')
        
        # Actualizar tabla
        self.actualizar_tabla()
    
    # Actualiza la tabla de tipos de cambio
    def actualizar_tabla(self):        
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Obtener tasas ordenadas
        tasas = self.parseador.obtener_tasas()
        
        # Insertar datos
        for moneda in sorted(tasas.keys()):
            tasa = tasas[moneda]
            self.tree.insert("", tk.END, values=(moneda, f"{tasa:.4f}"))
    
    # Realiza el cálculo de conversión y muestra el resultado
    def calcular_conversion(self):
        try:
            # Validar que hay datos cargados
            if self.conversor is None:
                messagebox.showwarning(
                    "Advertencia",
                    "Primero debes cargar los datos del BCE."
                )
                return
            
            # Obtener valores
            cantidad_str = self.entry_cantidad.get().strip().replace(',', '.')
            cantidad = float(cantidad_str)
            
            if cantidad <= 0:
                messagebox.showwarning(
                    "Cantidad inválida",
                    "La cantidad debe ser mayor que cero."
                )
                return
            
            moneda_origen = self.combo_origen.get()
            moneda_destino = self.combo_destino.get()
            
            if not moneda_origen or not moneda_destino:
                messagebox.showwarning(
                    "Selección incompleta",
                    "Debes seleccionar ambas monedas (origen y destino)."
                )
                return
            
            # Realizar conversión
            resultado = self.conversor.convertir(cantidad, moneda_origen, moneda_destino)
            
            if resultado is None:
                messagebox.showerror(
                    "Error de Conversión",
                    "No se pudo realizar la conversión. Verifica las monedas seleccionadas."
                )
                return
            
            # Obtener tasa de conversión
            tasa = self.conversor.obtener_tasa_conversion(moneda_origen, moneda_destino)
            
            # Mostrar resultado
            self.label_resultado.config(text=f"{resultado:.2f} {moneda_destino}")
            self.label_tasa.config(text=f"↑ Tipo de cambio: 1 {moneda_origen} = {tasa:.4f} {moneda_destino}")
            
        except ValueError:
            messagebox.showerror(
                "Entrada inválida",
                "La cantidad debe ser un número válido.\n"
                "Ejemplo: 100 o 100.50"
            )
        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Ha ocurrido un error inesperado:\n{e}"
            )
    
    # Muestra el XML raw en una ventana nueva
    def mostrar_xml_raw(self):        
        xml_raw = self.parseador.obtener_xml_raw()
        
        if xml_raw is None:
            messagebox.showwarning(
                "Sin datos",
                "No hay datos XML disponibles para mostrar."
            )
            return
        
        # Si ya existe una ventana, destruirla
        if self.xml_window is not None:
            try:
                self.xml_window.destroy()
            except:
                pass
        
        # Crear nueva ventana
        self.xml_window = tk.Toplevel(self.root)
        self.xml_window.title("Estructura XML - Datos del BCE")
        self.xml_window.geometry("700x500")
        
        # Título
        tk.Label(
            self.xml_window,
            text="XML Recibido del Banco Central Europeo",
            font=("Arial", 12, "bold"),
            bg="#34495e",
            fg="white",
            pady=10
        ).pack(fill=tk.X)
        
        # Área de texto con scroll
        text_area = scrolledtext.ScrolledText(
            self.xml_window,
            wrap=tk.WORD,
            font=("Courier", 9),
            bg="#2c3e50",
            fg="#2ecc71",
            insertbackground="white"
        )
        text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Insertar XML
        text_area.insert(tk.END, xml_raw)
        text_area.config(state=tk.DISABLED)  # Solo lectura
        
        # Botón cerrar
        tk.Button(
            self.xml_window,
            text="Cerrar",
            command=self.xml_window.destroy,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 10),
            cursor="hand2",
            pady=5
        ).pack(pady=10)

# Función principal para iniciar la aplicación
def iniciar_aplicacion():
    root = tk.Tk()
    app = AplicacionConversorGUI(root)
    root.mainloop()


# Punto de entrada principal
if __name__ == "__main__":
    iniciar_aplicacion()
