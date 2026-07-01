import os
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

class DBDMapVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("DBD Competitive Map Visualizer")
        self.root.geometry("1000x900")
        self.root.configure(bg="#121212")
        
        self.maps_directory = "./maps"
        self.original_image = None
        self.tk_image = None
        
        # NUEVO: Temporizador para controlar el lag de redimensionamiento
        self._resize_timer = None
        
        # Diccionario para almacenar { "Nombre del Reino": ["mapa1.webp", "mapa2.webp"] }
        self.map_data = {} 
        
        self._initialize_directory()
        self._setup_controls()
        self._setup_canvas()
        
        self.refresh_map_list()

    def _initialize_directory(self):
        if not os.path.exists(self.maps_directory):
            os.makedirs(self.maps_directory)

    def _setup_controls(self):
        control_frame = tk.Frame(self.root, bg="#1e1e1e")
        control_frame.pack(fill=tk.X, side=tk.TOP, pady=10)
        
        # --- Selector de Reino (Realm) ---
        tk.Label(
            control_frame, text="Realm:", 
            font=("Arial", 11, "bold"), bg="#1e1e1e", fg="#ffffff"
        ).pack(side=tk.LEFT, padx=(10, 5))
        
        self.realm_selector = ttk.Combobox(control_frame, state="readonly", width=25)
        self.realm_selector.pack(side=tk.LEFT, padx=5)
        self.realm_selector.bind("<<ComboboxSelected>>", self.on_realm_selected)

        # --- Selector de Mapa (Map) ---
        tk.Label(
            control_frame, text="Map:", 
            font=("Arial", 11, "bold"), bg="#1e1e1e", fg="#ffffff"
        ).pack(side=tk.LEFT, padx=(15, 5))
        
        self.map_selector = ttk.Combobox(control_frame, state="readonly", width=30)
        self.map_selector.pack(side=tk.LEFT, padx=5)
        self.map_selector.bind("<<ComboboxSelected>>", self.on_map_selected)

    def _setup_canvas(self):
        self.canvas = tk.Canvas(self.root, bg="#000000", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.root.bind("<Configure>", self.on_window_resize)

    def refresh_map_list(self):
        """Escanea la carpeta maps/ y mapea nombres limpios a archivos reales."""
        self.map_data = {}
        valid_extensions = (".png", ".jpg", ".jpeg", ".webp")
        
        try:
            for item in os.listdir(self.maps_directory):
                item_path = os.path.join(self.maps_directory, item)
                
                # Si es una carpeta, se considera un Reino
                if os.path.isdir(item_path):
                    maps_in_realm = {}
                    for f in os.listdir(item_path):
                        if f.lower().endswith(valid_extensions):
                            # Separa el nombre de la extensión
                            raw_name = os.path.splitext(f)[0]
                            # Formatea 'coal_tower' a 'Coal Tower' para la interfaz
                            clean_name = raw_name.replace("_", " ").title()
                            # Guarda la relación: Nombre Limpio -> Archivo Real
                            maps_in_realm[clean_name] = f
                            
                    if maps_in_realm:
                        self.map_data[item] = maps_in_realm
            
            # Actualizar la interfaz con los datos escaneados
            if not self.map_data:
                self.realm_selector["values"] = ["No realms found"]
                self.realm_selector.current(0)
                self.map_selector["values"] = []
                self.map_selector.set("")
            else:
                realms = sorted(list(self.map_data.keys()))
                self.realm_selector["values"] = realms
                self.realm_selector.set("Choose a realm...")
                self.map_selector["values"] = []
                self.map_selector.set("")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to scan maps directory: {e}")

    def on_realm_selected(self, event):
        """Actualiza el selector de mapas usando las claves (nombres limpios)."""
        selected_realm = self.realm_selector.get()
        if selected_realm in ("Choose a realm...", "No realms found"):
            return
            
        # Extrae solo los nombres limpios para mostrarlos en el Combobox
        maps_dict = self.map_data.get(selected_realm, {})
        clean_map_names = sorted(list(maps_dict.keys()))
        
        self.map_selector["values"] = clean_map_names
        if clean_map_names:
            self.map_selector.set("Choose a map...")
        else:
            self.map_selector.set("")

    def on_map_selected(self, event):
        """Recupera el nombre de archivo real a partir del nombre limpio y lo renderiza."""
        selected_realm = self.realm_selector.get()
        selected_clean_name = self.map_selector.get()
        
        if not selected_realm or not selected_clean_name or selected_clean_name == "Choose a map...":
            return
            
        # Busca el nombre de archivo real (con extensión) usando el diccionario
        real_filename = self.map_data[selected_realm].get(selected_clean_name)
        if not real_filename:
            return
            
        # Reconstruye la ruta exacta y funcional
        full_path = os.path.join(self.maps_directory, selected_realm, real_filename)
        try:
            self.original_image = Image.open(full_path)
            self.render_view()
        except Exception as e:
            messagebox.showerror("Error", f"Could not load image: {e}")

    def on_window_resize(self, event):
        """Maneja el redimensionamiento con un sistema de 'debounce' para evitar lag."""
        if self.original_image and event.widget == self.root:
            # Si ya hay un temporizador corriendo, lo cancelamos (significa que sigues moviendo la ventana)
            if self._resize_timer:
                self.root.after_cancel(self._resize_timer)
            
            # Creamos un nuevo temporizador que ejecutará render_view tras 150ms de inactividad
            self._resize_timer = self.root.after(150, self.render_view)

    def render_view(self):
        """Dibuja únicamente el mapa sin ningún overlay gráfico."""
        if not self.original_image:
            return
            
        self.canvas.delete("all")
        
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width <= 1 or canvas_height <= 1:
            return

        img_width, img_height = self.original_image.size
        scale_ratio = min(canvas_width / img_width, canvas_height / img_height) * 0.95
        
        new_dimensions = (int(img_width * scale_ratio), int(img_height * scale_ratio))
        
        resized_img = self.original_image.resize(new_dimensions, Image.Resampling.LANCZOS)
        self.tk_image = ImageTk.PhotoImage(resized_img)
        
        center_x = canvas_width // 2
        center_y = canvas_height // 2
        
        self.canvas.create_image(center_x, center_y, anchor=tk.CENTER, image=self.tk_image)

if __name__ == "__main__":
    root = tk.Tk()
    app = DBDMapVisualizer(root)
    root.mainloop()