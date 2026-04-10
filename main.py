from tkinter import *


total = 0
por_segundo = 0

precio_smi = 15
precio_impresora = 100
precio_renta = 600
precio_herencia = 2000
precio_impuesto = 5000


iniciar_temporizador = False

# Ventana para mensaje
def mensaje():
    second_window = Toplevel()
    second_window.title("ERROR")
    second_window.geometry("400x150")
    second_window.config(bg="gray26")

    label = Label(second_window, text="Tienes que pedir un préstamo...", font=("Arial", 15), width=25, height=2, bg="snow3", fg="gray17")
    label.pack(pady=40)


def actualizar_euros():
    global total
    total += por_segundo
    euros_total.config(text=f"Euros: {total:.1f}")
    window.after(1000, actualizar_euros)


# def para los boosts
def añadir():
    global total
    total += 1
    euros_total.config(text="Euros: " + str(total))


# def para el smi
def comprar_smi():
    global total, por_segundo, iniciar_temporizador, precio_smi
    if total < precio_smi:
        mensaje()
    elif total >= precio_smi:
        total -= precio_smi
        por_segundo += 0.5
        precio_smi += 5
        euros_total.config(text="Euros: " + str(total))
        euros_segundo.config(text="Euros por segundo: " + str(por_segundo))

        boost_smi.config(text=f"Subida del SMI\n{precio_smi}€")

        if not iniciar_temporizador:
            iniciar_temporizador = True
            actualizar_euros()



# def para la impresora
def comprar_impresora():
    global total, por_segundo, iniciar_temporizador, precio_impresora
    if total < precio_impresora:
        mensaje()
    elif total >= precio_impresora:
        total -= precio_impresora
        por_segundo += 5
        precio_impresora += 30
        euros_total.config(text="Euros: " + str(total))
        euros_segundo.config(text="Euros por segundo: " + str(por_segundo))

        boost_impresora.config(text=f"Impresora de billetes\n{precio_impresora}€")

        if not iniciar_temporizador:
            iniciar_temporizador = True
            actualizar_euros()



# def para la renta
def comprar_renta():
    global total, por_segundo, iniciar_temporizador, precio_renta
    if total < precio_renta:
        mensaje()
    elif total >= precio_renta:
        total -= precio_renta
        por_segundo += 10
        precio_renta += 60
        euros_total.config(text="Euros: " + str(total))
        euros_segundo.config(text="Euros por segundo: " + str(por_segundo))

        boost_renta.config(text=f"Devolución de la Renta\n{precio_renta}€")
    
        if not iniciar_temporizador:
            iniciar_temporizador = True
            actualizar_euros()



# def pra la herencia
def comprar_herencia():
    global total, por_segundo, iniciar_temporizador, precio_herencia
    if total < precio_herencia:
        mensaje()
    elif total >= precio_herencia:
        total -= precio_herencia
        por_segundo += 40
        precio_herencia += 200
        euros_total.config(text="Euros: " + str(total))
        euros_segundo.config(text="Euros por segundo: " + str(por_segundo))

        boost_herencia.config(text=f"Herencia\n{precio_herencia}€")

        if not iniciar_temporizador:
            iniciar_temporizador = True
            actualizar_euros()


# def para el impuesto
def comprar_impuestos():
    global total, por_segundo, iniciar_temporizador, precio_impuesto
    if total < precio_impuesto:
        mensaje()
    else:
        total -= precio_impuesto
        por_segundo += 80
        precio_impuesto += 500
        euros_total.config(text="Euros: " + str(total))
        euros_segundo.config(text="Euros por segundo: " + str(por_segundo))

        boost_impuestos.config(text=f"Evasión de impuestos\n{precio_impuesto}€")

        if not iniciar_temporizador:
            iniciar_temporizador = True
            actualizar_euros()



# Configuracion ventana del juego
window = Tk()
window.title("Wish This Was My Wallet Clicker")
window.config(bg="gray26")



# Imagen
img = PhotoImage(file=r"./imgs/img.png")



# FRAMES
# Frame principal para euros_total, por segundo y moneda
marco = Frame(window, bg="gray26")
marco.grid(row=0, column=0, sticky="ns") 

# Frame para euros_total y euros_segundo
marco_info = Frame(marco, bg="gray38", padx=10, pady=10)
marco_info.grid(row=0, column=0, pady=10, padx=10, sticky="ew")

# Frame para los boosts
marco_boosts = Frame(window, bg="gray26")
marco_boosts.grid(row=0, column=1, padx=20, pady=20, sticky="n") 



# Etiquetas
euros_total = Label(marco_info, bg="gray38", fg="white", font=("Arial", 25))
euros_total.config(text= "Euros: " + str(total))

euros_segundo = Label(marco_info, bg="gray38", fg="white", font=("Arial", 18))
euros_segundo.config(text="Euros por segundo: " + str(por_segundo))

euros_total.pack(pady=5)
euros_segundo.pack(pady=5)



# Boton con la imagen
button_img = Button(marco, text='Click!', image=img, bg="gray26", activebackground="gray26", relief="flat", borderwidth=0, command= añadir)
button_img.grid(row=1, column=0, pady=20, padx=20)  # Botón principal dentro del marco



# BOTONES DE BOOST
# Boton boost smi
boost_smi = Button(marco_boosts, text=f"Subida del SMI\n{precio_smi}€", font=("Arial", 15), width=20, height=2, bg="snow3", fg="gray17", activebackground="snow4", command= comprar_smi)
boost_smi.pack(pady=5)

# Boton boost impresora
boost_impresora = Button(marco_boosts, text=f"Impresora de billetes\n{precio_impresora}€", font=("Arial", 15), width=20, height=2, bg="snow3", fg="gray17", activebackground="snow4", command= comprar_impresora)
boost_impresora.pack(pady=5)

# Boton boost renta
boost_renta = Button(marco_boosts, text=f"Devolución de la Renta\n{precio_renta}€", font=("Arial", 15), width=20, height=2, bg="snow3", fg="gray17", activebackground="snow4", command= comprar_renta)
boost_renta.pack(pady=5)

# Boton boost herencia
boost_herencia = Button(marco_boosts, text=f"Herencia\n{precio_herencia}€", font=("Arial", 15), width=20, height=2, bg="snow3", fg="gray17", activebackground="snow4", command= comprar_herencia)
boost_herencia.pack(pady=5)

# Boton boost impuestos
boost_impuestos = Button(marco_boosts, text=f"Evasión de impuestos\n{precio_impuesto}€", font=("Arial", 15), width=20, height=2, bg="snow3", fg="gray17", activebackground="snow4", command= comprar_impuestos)
boost_impuestos.pack(pady=5) 


window.mainloop()
