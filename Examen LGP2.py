class Pasajero:
    """Clase Pasajero con validaciones de seguridad"""
    
    TARIFAS_POR_RUTA = {
        "Iquitos-Nauta": 25.0,
        "Iquitos-Sta. Rosa": 80.0,
        "Iquitos-Yurimaguas": 120.0,
        "Iquitos-Pucallpa": 180.0
    }
    PESO_LIBRE = 15.0
    PESO_MAXIMO = 25.0
    COSTO_KG_EXTRA = 2.0

    def __init__(self, dni, nombre_completo, edad, peso_equipaje, ruta):
        self.dni = dni
        self.nombre_completo = nombre_completo
        self.edad = edad
        self.peso_equipaje = peso_equipaje
        self.ruta = ruta

    @property
    def dni(self): return self.__dni
    @dni.setter
    def dni(self, valor):
        if len(valor) == 8 and valor.isdigit(): self.__dni = valor
        else: raise ValueError("DNI debe tener 8 digitos.")

    @property
    def nombre_completo(self): return self.__nombre_completo
    @nombre_completo.setter
    def nombre_completo(self, valor):
        limpio = valor.strip().title()
        if len(limpio) >= 5: self.__nombre_completo = limpio
        else: raise ValueError("Nombre muy corto.")

    @property
    def edad(self): return self.__edad
    @edad.setter
    def edad(self, valor):
        if isinstance(valor, int) and 0 <= valor <= 120: self.__edad = valor
        else: raise ValueError("Edad debe ser un numero entero.")

    @property
    def peso_equipaje(self): return self.__peso_equipaje
    @peso_equipaje.setter
    def peso_equipaje(self, valor):
        if 0 <= valor <= self.PESO_MAXIMO: self.__peso_equipaje = float(valor)
        else: raise ValueError(f"Maximo {self.PESO_MAXIMO}kg.")

    @property
    def ruta(self): return self.__ruta
    @ruta.setter
    def ruta(self, valor):
        if valor in self.TARIFAS_POR_RUTA: self.__ruta = valor
        else: raise ValueError("Ruta no valida.")

    @property
    def categoria_edad(self):
        if self.edad < 12: return "Nino"
        if self.edad <= 17: return "Adolescente"
        if self.edad <= 59: return "Adulto"
        return "Adulto mayor"

    @property
    def tarifa_total(self):
        base = self.TARIFAS_POR_RUTA.get(self.ruta, 0.0)
        if self.categoria_edad in ["Nino", "Adulto mayor"]:
            base *= 0.5
        exceso = max(0, self.peso_equipaje - self.PESO_LIBRE)
        return base + (exceso * self.COSTO_KG_EXTRA)

    def __str__(self):
        return (f"{self.dni} | {self.nombre_completo[:15]:<15} | "
                f"{self.ruta[:15]:<15} | {self.categoria_edad:<12} | "
                f"S/. {self.tarifa_total:>7.2f}")

# --- FUNCIONES DE CONTROL ---

def cargar_datos_prueba(lista):
    """Carga automatica de 7 pasajeros"""
    datos = [
        ("71234567", "Carlos Reategui", 30, 10.0, "Iquitos-Nauta"),
        ("01234567", "Anita Ruiz", 8, 5.0, "Iquitos-Nauta"),
        ("45678901", "Marcos Pinedo", 45, 22.0, "Iquitos-Pucallpa"),
        ("10293847", "Elena Flores", 65, 12.0, "Iquitos-Sta. Rosa"),
        ("55667788", "Jorge Panduro", 19, 25.0, "Iquitos-Yurimaguas"),
        ("99887766", "Luis Davila", 15, 15.0, "Iquitos-Pucallpa"),
        ("33445566", "Sofia Melendez", 70, 18.5, "Iquitos-Sta. Rosa")
    ]
    for d, n, e, p, r in datos:
        lista.append(Pasajero(d, n, e, p, r))

def ejecutar_menu():
    base_datos = []
    # ESTO ES LO QUE HACE QUE APAREZCAN AL INICIO
    cargar_datos_prueba(base_datos)
    
    while True:
        print("\n" + "="*40)
        print("   SISTEMA DE EMBARQUE FLUVIAL")
        print("="*40)
        print("1. Agregar nuevo pasajero")
        print("2. Ver lista de pasajeros (7 actuales)")
        print("3. Salir")
        op = input("Seleccione una opcion: ")

        if op == "1":
            try:
                dni = input("DNI (8 digitos): ")
                nom = input("Nombre completo: ")
                ed = int(input("Edad: "))
                pe = float(input("Peso equipaje: "))
                print("Rutas: Iquitos-Nauta, Iquitos-Yurimaguas, Iquitos-Pucallpa, Iquitos-Sta. Rosa")
                ru = input("Ruta exacta: ")
                
                nuevo = Pasajero(dni, nom, ed, pe, ru)
                base_datos.append(nuevo)
                print("\nRegistrado correctamente!")
            except ValueError as e:
                print(f"\nError: {e}")

        elif op == "2":
            if not base_datos:
                print("\nNo hay pasajeros.")
            else:
                print("\nDNI      | NOMBRE          | RUTA            | CATEGORIA    | TOTAL")
                print("-" * 75)
                for p in base_datos:
                    print(p)
                print("-" * 75)
                print(f"Total en lista: {len(base_datos)}")

        elif op == "3":
            print("Cerrando sistema...")
            break
        else:
            print("Opcion no valida.")

# --- EL DISPARADOR ---
# Si este bloque no esta, el programa no hara nada al abrirlo
if __name__ == "__main__":
    ejecutar_menu()