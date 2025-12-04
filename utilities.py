from colorama import Fore, init
# INICIALIZAR COLORAMA
init(autoreset=True)
# FUNCIONES QUE SE REPITEN

# 1- FUNCION PARA VALIDAR LOS INPUTS DEL USUARIO
def get_input_validado(prompt, tipo="texto"):
    while True:
        try:
            valor = input(prompt).capitalize().strip()
            
            if tipo == "texto":
                if valor == "":
                    print(Fore.RED + f"El campo no puede estar vacío.")
                    continue
                return valor
            # ACA SE PUEDE VALIDAR TANTO LA CANTIDAD COMO EL ID
            elif tipo == "numero":
                cantidad = int(valor)
                if cantidad < 0:
                    print(Fore.RED + "No puede ser negativo.")
                    continue
                return cantidad
            
            elif tipo == "precio":
                precio = float(valor)
                if precio < 0:
                    print(Fore.RED + "El precio no puede ser negativo.")
                    continue
                return precio
                
        except ValueError:
            print(Fore.RED + f"Por favor, ingrese un valor válido para {tipo}.")


