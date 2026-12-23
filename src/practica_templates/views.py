
from django.shortcuts import render
from datetime import datetime

def inicio(request):
    return render(request, "practica_templates/inicio.html")


def filtros(request):
    context = {
        "producto": "laptop gamer lenovo",
        "descripcion": "equipo portátil para videojuegos",
        "precio": 12500,
        "descuento": 500,
        "today": datetime.now(),
    }

    return render(
        request,
        "practica_templates/filtros.html",
        context
    )

def ciclos(request):
    productos = [
        "Laptop Lenovo",
        "Mouse inalámbrico",
        "Teclado mecánico",
        "Audífonos Bluetooth",
        "Monitor Samsung",
        "Webcam HD",
        "Bocinas Logitech",
        "Disco duro externo"
    ]

    context = {
        "productos": productos,
    }

    return render(
        request,
        "practica_templates/ciclos.html",
        context
    )


def componentes(request):
    productos = [
        {
            "nombre": "Laptop Lenovo",
            "precio": 12500,
            "categoria": "Computadoras"
        },
        {
            "nombre": "Mouse inalámbrico",
            "precio": 350,
            "categoria": "Accesorios"
        },
        {
            "nombre": "Teclado mecánico",
            "precio": 850,
            "categoria": "Accesorios"
        }
    ]

    context = {
        "productos": productos,
    }

    return render(
        request,
        "practica_templates/componentes.html",
        context
    )

