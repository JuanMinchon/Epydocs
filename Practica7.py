# -*- coding: utf-8 -*-
"""
Created on Fri Jan  9 23:37:10 2026

@author: MINCHON
"""

import matplotlib.pyplot as plt
import numpy as np

"""
Ejercicios de la primera parte
"""
def primerosPasos1():
    plt.isinteractive()
    print(plt.isinteractive())
    plt.plot([1,2,3,4,5])
    
def primerosPasos2():
    plt.ioff()
    print(plt.isinteractive())
    plt.plot([5,4,3,2,1])
    plt.show()
"""
Ejercicios de la segunda parte
"""
def manejandoVentanas1():
    plt.plot(np.random.rand(10))
    plt.plot(np.random.rand(10))
    plt.show() 
    plt.figure() 
    plt.plot(np.random.rand(10))
    plt.show()
    
def manejandoVentanas2():
    plt.figure('scatter') 
    plt.figure('plot') 
    plt.figure('Puntitos')
    a = np.random.rand(100) 
    b = np.random.rand(100) 
    c = np.random.rand(200)
    d = np.random.rand(200)

    plt.figure('scatter')
    plt.scatter(a,b)
    plt.figure('plot') 
    plt.plot(a,b)
    plt.figure('Puntitos')
    plt.scatter(c, d)
    
def manejandoVentanas3():
    plt.ion()
    plt.subplot(1,2,1)
    plt.plot((1,2,3,4,5))
    plt.plot(np.random.rand(10))
    plt.subplot(1,2,2)
    plt.plot((5,4,3,2,1))
    plt.plot(np.random.rand(10))

def manejandoVentanas4():
    plt.ion()
    plt.figure('valores por defecto')
    plt.suptitle('Titulo valores por defecto')
    plt.plot((1,2,3,4,5), label = 'por defecto')
    plt.legend(loc = 2) 
    plt.rc('lines', linewidth = 0.5)
    plt.rc('font', size = 9)
    plt.figure('valores modificados')
    plt.suptitle('Titulo valores modificados')
    plt.plot((1,2,3,4,5),
     label = 'linea menos ancha y letra menos grande')
    plt.legend(loc = 1)
"""
Ejercicios de la tercera parte
"""
def configuracionGrafico1():
    plt.ion() 
    plt.axes() 
    plt.plot(np.exp(np.linspace(0,10,100)))
    plt.axes([0.2,0.55,0.3,0.3], axisbg = 'r')
    plt.plot(np.sin(np.linspace(0,10,100)), 'b-o', linewidth = 2)
def configuracionGrafico2():
    plt.ion()
    plt.plot(np.arange(100), 'g') 
    plt.xlabel('Valores de x')
    plt.ylabel('Línea verde') 
    plt.twinx() 
    plt.plot(np.exp(np.linspace(0,5,100)), 'b')
    plt.ylabel('Línea azul')
    plt.xlim(-10,110)
def configuracionGrafico3():
    plt.ion()
    plt.scatter(np.random.randn(1000),np.random.randn(1000))
    plt.axvline(-0.5, color = 'r')
    plt.axvline(0.5, color = 'r')
    plt.axhline(-0.5, color = 'r')
    plt.axhline(0.5, color = 'r')
    plt.axvspan(-0.5,0.5, alpha = 0.25)
    plt.axhspan(-0.5,0.5, alpha = 0.25)
def configuracionGrafico4():
    plt.ion() 
    import calendar
    dias = [np.array(calendar.mdays)[0:i].sum()+ 1 for i in
    np.arange(12)+1]
    meses = calendar.month_name[1:13]
    plt.axes([0.1,0.2,0.8,0.65])
    plt.plot(np.arange(1,366), np.random.rand(365),'r', label = 'valores al azar')
    plt.xlim(-5,370) 
    plt.ylim(0,1.2) 
    plt.legend()
    plt.title('Ejemplo de título')
    plt.suptitle('Ejemplo de título superior')
    plt.minorticks_on()
    plt.xticks(dias, meses, size = 14, color = 'black', rotation = 90)
    plt.xlabel('t (días)')
    plt.ylabel('Media diaria')
"""
Ejercicios de la cuarta parte
"""
def tiposDeGraficosI1():
    plt.ion()
    x = np.arange(100) 
    y = np.random.rand(100) 
    plt.plot(x,y, color = 'r', label = '(x, f(x)')
    plt.plot(x[y > 0.9], y[y > 0.9],'bo', label = 'f(x) > 0.9')
    plt.axhspan(0.9, 1, alpha = 0.1)
    plt.ylim(0,1.2) 
    plt.legend()
    plt.title('Representación de (x, f(x))', size = 10)
    plt.xlabel('valores x') 
    plt.ylabel('valores f(x)')
def tiposDeGraficosI2():
    plt.ion()
    x = np.arange(25) + 1 
    y = np.random.rand(25) * 10. 
    y_norm = (y - y.mean()) / y.std()
    plt.xlim(np.min(x) - 1, np.max(x) + 1)
    plt.ylim(np.min(y_norm)-1, np.max(y_norm)+1)
    plt.stem(x[y_norm > 0],
     y_norm[y_norm > 0],
     linefmt='k-.',
     markerfmt='bo',
     basefmt='b-')
    plt.stem(x[y_norm < 0],
     y_norm[y_norm < 0],
     linefmt='k-.',
     markerfmt='yo',
     basefmt='b-') 
    plt.title('Representación de (x, f(x))')
    plt.xlabel('valores x') 
    plt.ylabel('valores f(x)') 
def tiposDeGraficosI3():
    plt.ion() 
    x = np.arange(25) + 1 
    y1 = np.random.rand(25) * 10. 
    y2 = np.random.rand(25) * 10. 
    plt.xlim(np.min(x) - 1, np.max(x) + 1)
    plt.ylim(np.min([y1, y2])-1, np.max([y1, y2])+1)
    plt.plot(x, y1, 'k-', linewidth = 2, label = 'Serie 1')
    plt.plot(x, y2, 'k-.', linewidth = 2, label = 'Serie 2')
    plt.fill_between(x, y1, y2,
     where = (y1 < y2),
    color = 'y',
    interpolate = True)
    plt.fill_between(x, y1, y2,
     where = (y1 > y2),
    color = 'g',
    interpolate = True)
    plt.legend()
    plt.title('Ejemplo de plt.fill_between()',color = 'b')
    plt.xlabel('valores x') 
    plt.ylabel('valores y') 
def tiposDeGraficosI4():
    plt.ion()
    s1x = [0.3,0.3,0.7,0.7,0.5,0.5,1,1,0.7,0.7]
    s1y = [0.5,1.4,1.4,1.5,1.5,1.9,1.9,1.1,1.1,0.5]
    o1x = [0.6,0.6,0.7,0.7]
    o1y = [1.7,1.8,1.8,1.7]
    s2x = [0.8,0.8,1.1,1.1,1.5,1.5,1.1,1.1,1.3,1.3]
    s2y = [0.2,1,1,1.6,1.6,0.7,0.7,0.6,0.6,0.2]
    o2x = [1.1,1.1,1.2,1.2]
    o2y = [0.3,0.4,0.4,0.3]
    plt.fill(s1x, s1y, color = '#DC143C')
    plt.fill(o1x,o1y, color = 'w')
    plt.fill(s2x, s2y, color = '#FFD700')
    plt.fill(o2x,o2y, color = 'w')
    plt.title('Símbolo de python españa cutre')
    plt.ylim(0.1,2)
def tiposDeGraficosI5():
    plt.ion() 
    alt_esp = np.random.randn(100)+165 + np.random.randn(100) * 10
    alt_ale = np.random.randn(100)+172 + np.random.randn(100) * 12
    alt_tai = np.random.randn(100)+159 + np.random.randn(100) * 9
    plt.boxplot([alt_esp, alt_ale, alt_tai], sym = 'ko', whis = 1.5)
    plt.xticks([1,2,3], ['Esp', 'Ale', 'Tai'], size = 'small', color =
    '#9400D3')
    plt.ylabel('Altura (cm)')

"""
Ejercicios de la quinta parte
"""
def tiposDeGraficosII1():
    plt.ion()
    x = np.random.randn(10000)
    plt.hist(x, bins = 20, color = 'r')
def tiposDeGraficosII2():
    import datetime as dt 
    prima = 600 + np.random.randn(5) * 10
    fechas = ((dt.date.today() - dt.timedelta(5)) +
     dt.timedelta(1) * np.arange(5))
    plt.axes((0.1, 0.3, 0.8, 0.6))
    plt.bar(np.arange(5), prima)
    plt.ylim(550,650)
    plt.title('prima de riesgo',color='#00CED1')
    plt.xticks(np.arange(5), fechas, rotation = 45, color ='#FF1493')
def tiposDeGraficosII3():
    plt.axes((0.2,0.1,0.7,0.8))
    plt.title(u'Evolución para hoy de los tipos de nubosidad', color = 'b')
    plt.broken_barh([(0,1),(3,3), (10,5), (21,3)], (9500, 1000),color = '#228B22')
    plt.broken_barh([(0,24)], (4500, 1000),color = '#228B22')
    plt.broken_barh([(0,9), (12,5), (20,2)], (1500, 1000), color ='#228B22')
    plt.xlim(-1,25)
    plt.yticks([2000, 5000, 10000],['nubes bajas', 'nubes medias','nubes altas'],color = 'y')
    plt.xlabel('t(h)',color = 'b')
def tiposDeGraficosII4():
    x = np.arange(10) + 1
    y = np.random.rand(10)
    plt.step(x, y, where = 'mid', color = 'r', linewidth = 3)
    plt.title(u"Gráfico ejemplo de \'escaleras\'")
    plt.xlim(0,11)
"""
Ejercicio 1
"""
"""
Ejercicio 1.b
"""
"""Representacion de 1) f(x) = 3x - x^3"""
def representarF1():
    x = np.linspace(-5, 5, 1000)
    y = 3*x - x**3
    plt.figure()
    plt.plot(x, y)
    plt.title("1) f(x) = 3x - x³")
    plt.grid(True)
    plt.show()

""""2) f(x) = x^4 - 2x^2 - 8"""

def representarF2():
    x = np.linspace(-5, 5, 1000)
    y = x**4 - 2*x**2 - 8
    plt.figure()
    plt.plot(x, y)
    plt.title("2) f(x) = x⁴ - 2x² - 8")
    plt.grid(True)
    plt.show()

"""3) f(x) = x^3 / (x-1)^2"""

def representarF3():
    x = np.linspace(-5, 5, 1000)
    x = x[(x < 0.98) | (x > 1.02)]
    y = (x**3) / ((x - 1)**2)
    plt.figure()
    plt.plot(x, y)
    plt.title("3) f(x) = x³ / (x - 1)²")
    plt.grid(True)
    plt.show()

"""4) f(x) = (x^4 + 1) / x^2"""
def representarF4():
    x = np.linspace(-5, 5, 1000)
    x = x[(x < -0.02) | (x > 0.02)]
    y = (x**4 + 1) / (x**2)
    plt.figure()
    plt.plot(x, y)
    plt.title("4) f(x) = (x⁴ + 1) / x²")
    plt.grid(True)
    plt.show()

"""5) f(x) = x^2 / (2 - x)"""
def representarF5():
    x = np.linspace(-5, 5, 1000)
    x = x[(x < 1.98) | (x > 2.02)]
    y = (x**2) / (2 - x)
    plt.figure()
    plt.plot(x, y)
    plt.title("5) f(x) = x² / (2 - x)")
    plt.grid(True)
    plt.show()
    
"""6) f(x) = x / (1 + x^2)"""
def representarF6():
    x = np.linspace(-5, 5, 1000)
    y = x / (1 + x**2)
    plt.figure()
    plt.plot(x, y)
    plt.title("6) f(x) = x / (1 + x²)")
    plt.grid(True)
    plt.show()
"""7) f(x) = (x^2 - 3x + 2) / (x^2 + 1)"""
def representarF7():
    x = np.linspace(-5, 5, 1000)
    y = (x**2 - 3*x + 2) / (x**2 + 1)
    plt.figure()
    plt.plot(x, y)
    plt.title("7) f(x) = (x² - 3x + 2) / (x² + 1)")
    plt.grid(True)
    plt.show()

"""8) f(x) = x + sqrt(x)  (x>=0)"""
def representarF8():
    x = np.linspace(0, 5, 1000)
    y = x + np.sqrt(x)
    plt.figure()
    plt.plot(x, y)
    plt.title("8) f(x) = x + √x")
    plt.grid(True)
    plt.show()
"""9) f(x) = e^(1/x)  (no x=0)"""
def representarF9():
    x1 = np.linspace(-5, -0.05, 1000)
    x2 = np.linspace(0.05, 5, 1000)
    y1 = np.exp(1/x1)
    y2 = np.exp(1/x2)
    plt.figure()
    plt.plot(x1, y1)
    plt.plot(x2, y2)
    plt.title("9) f(x) = e^(1/x)")
    plt.grid(True)
    plt.show()

"""10) f(x) = (x - 1) e^(-x)"""
def representarF10():
    x = np.linspace(-2, 5, 1000)
    y = (x - 1) * np.exp(-x)
    plt.figure()
    plt.plot(x, y)
    plt.title("10) f(x) = (x - 1)e^(-x)")
    plt.grid(True)
    plt.show()


"""11) f(x) = ln(x) / x  (x>0)"""
def representarF11():
    x = np.linspace(0.01, 5, 1000)
    y = np.log(x) / x
    plt.figure()
    plt.plot(x, y)
    plt.title("11) f(x) = ln(x) / x")
    plt.grid(True)
    plt.show()

"""Menu de control para la representacion de funciones de ejercicio 1 b)"""
def representarFunciones(n):
    if n == 1:
        representarF1()
    elif n == 2:
        representarF2()
    elif n == 3:
        representarF3()
    elif n == 4:
        representarF4()
    elif n == 5:
        representarF5()
    elif n == 6:
        representarF6()
    elif n == 7:
        representarF7()
    elif n == 8:
        representarF8()
    elif n == 9:
        representarF9()
    elif n == 10:
        representarF10()
    elif n == 11:
        representarF11()
    else:
        print("Número de ejercicio no válido")
"""
Representacion ejercicio 1
(c) Dibuje las funciones:
i. y(x) = sin(4πx) · e−5x en el intervalo [0, 1]
ii. y(x) = cos(2πx) · e−x en el intervalo [0, 5]
"""
def representarFuncionesC():
    x1 = np.linspace(0, 1, 2000)
    y1 = np.sin(4*np.pi*x1) * np.exp(-5*x1)
    plt.figure()
    plt.plot(x1, y1)
    plt.title("i) y = sin(4πx) · e^(-5x)   (x ∈ [0,1])")
    plt.axhline(0)
    plt.axvline(0)
    plt.grid(True)
    plt.show()
    x2 = np.linspace(0, 5, 4000)
    y2 = np.cos(2*np.pi*x2) * np.exp(-x2)
    plt.figure()
    plt.plot(x2, y2)
    plt.title("ii) y = cos(2πx) · e^(-x)   (x ∈ [0,5])")
    plt.axhline(0)
    plt.axvline(0)
    plt.grid(True)
    plt.show()
"""Ejercicio 2.a - Tuplas"""
"""Devuelve una tupla de ejemplo."""
def definir_tupla():    
    return (10, 20, 30, 20, 40, 20)

"""
Devuelve cuántas veces aparece 'valor' en la tupla.Usa el método count().
"""
def tuplasCount(tupla, valor):    
    return tupla.count(valor)

"""
Devuelve la posición de la primera aparición de 'valor'.
Usa el método index(). Si no existe, devuelve None.
"""
def tuplasIndex(tupla, valor):    
    if valor in tupla:
        return tupla.index(valor)
    return None

"""
Muestra por pantalla todos los elementos de la tupla.
"""
def tuplasRecorrer(tupla):
    for x in tupla:
        print(x)

"""
Devuelve la cantidad de elementos de la tupla.
"""
def tuplasLongitud(tupla):
    return len(tupla)

"""
Ejemplo de desempaquetado de tuplas.
Devuelve x, y.
"""
def tuplasDesempaquetar():
    punto = (5, 8)
    x, y = punto
    return x, y

"""
una tupla es inmutable (no se puede modificar).
"""
def tuplasDatos():
    diasSemana = ("lunes", "martes", "miércoles", "jueves", "viernes")
    return diasSemana, "Las tuplas son inmutables: no puedes cambiar diasSemana[0]."

def ejecutarEjercicio2a():
    t = definir_tupla()
    print("Tupla definida:", t)

    veces = tuplasCount(t, 20)
    print("count(20) =", veces)

    pos = tuplasIndex(t, 30)
    print("index(30) =", pos)

    print("Recorrido:")
    tuplasRecorrer(t)

    print("Longitud:", tuplasLongitud(t))

    x, y = tuplasDesempaquetar()
    print("Desempaquetado punto (x,y):", x, y)

    dias, msg = tuplasDatos()
    print("Tupla de días:", dias)
    print(msg)

"""Ejercicio 2 b) Tupla-Lista"""
def crearTupla():
    return (1, 2, 3)

def crearLista():
    return [1, 2, 3]

def modificarLista(lista):
    """Modifica un elemento de la lista (permitido)."""
    lista[0] = 99
    return lista

def modificarTupla(tupla):
    return "No se puede modificar una tupla: es inmutable"

def compararTuplaLista():
    t = crearTupla()
    l = crearLista()

    print("Tupla original:", t)
    print("Lista original:", l)

    l_mod = modificarLista(l)
    print("Lista modificada:", l_mod)

    msg = modificarTupla(t)
    print("Tupla tras intento de modificación:", t)
    print(msg)


"""Recibe una tupla de números y devuelve una tupla con:(mínimo, máximo, media)"""
def estadisticasTupla(t):
    if len(t) == 0:
        return None

    minimo = t[0]
    maximo = t[0]
    suma = 0

    for x in t:
        if x < minimo:
            minimo = x
        if x > maximo:
            maximo = x
        suma = suma + x

    media = suma / len(t)
    return (minimo, maximo, media)

"""Devuelve una tupla con el primer y último elemento."""
def primerosUltimos(t):
    if len(t) == 0:
        return None
    return (t[0], t[-1])

"""
Devuelve dos tuplas:(pares, impares)
"""
def separarParesImpares(t):
    pares = ()
    impares = ()
    for x in t:
        if x % 2 == 0:
            pares = pares + (x,)
        else:
            impares = impares + (x,)
    return (pares, impares)


"""Devuelve la tupla invertida."""
def invertirTupla(t):
    return t[::-1]

"""Ejercicio 2.c"""
def ejecutarEjercicio2c():
    datos = (4, 7, 2, 9, 1, 6)
    print("Tupla original:", datos)
    print("Estadísticas (min, max, media):", estadisticasTupla(datos))
    print("Primer y último:", primerosUltimos(datos))
    print("Pares e impares:", separarParesImpares(datos))
    print("Tupla invertida:", invertirTupla(datos))

"""Ejercicio 3.a Diccionarios"""

"""Define y devuelve un diccionario de ejemplo."""
def definirDiccionario():
    alumno = {
        "nombre": "Ken",
        "edad": 19,
        "grado": "Ingeniería Electronica Industrial",
        "nota": 5
    }
    return alumno

"""Devuelve las claves del diccionario. Usa el método keys()."""
def obtenerClaves(dic):
    return dic.keys()

"""Devuelve los valores del diccionario. Usa el método values()."""
def obtenerValores(dic):
    return dic.values()

"""Devuelve los pares clave-valor del diccionario. Usa el método items()."""
def obtenerItems(dic):    
    return dic.items()

"""Devuelve el valor asociado a una clave usando get()."""
def consultarValor(dic, clave):
    return dic.get(clave, "Clave no encontrada")

"""Modifica o añade un elemento al diccionario."""
def modificarDiccionario(dic, clave, valor):
    dic[clave] = valor
    return dic

"""Elimina un elemento del diccionario usando pop()."""
def eliminarElemento(dic, clave):
    if clave in dic:
        dic.pop(clave)
    return dic

"""Muestra todas las claves y valores recorriendo el diccionario."""
def recorrerDiccionario(dic):
    for clave, valor in dic.items():
        print(clave, ":", valor)

"""
Ejercicio 3.a
"""
def ejecutarEjercicio3a():
    d = definirDiccionario()
    print("Diccionario inicial:", d)

    print("Claves:", obtenerClaves(d))
    print("Valores:", obtenerValores(d))
    print("Items:", obtenerItems(d))

    print("Consultar 'edad':", consultarValor(d, "edad"))
    print("Consultar 'curso':", consultarValor(d, "curso"))

    d = modificarDiccionario(d, "nota", 9.2)
    d = modificarDiccionario(d, "curso", "Primero")
    print("Diccionario modificado:", d)

    d = eliminarElemento(d, "edad")
    print("Diccionario tras eliminar 'edad':", d)

    print("Recorrido del diccionario:")
    recorrerDiccionario(d)
    
if __name__=='__main__':
    ej=24
    if ej == 1:
        primerosPasos1()
    if ej == 2:
        primerosPasos2()
    if ej == 3:
        manejandoVentanas1()
    if ej == 4:
        manejandoVentanas2()
    if ej == 5:
        manejandoVentanas3()
    if ej == 6:
        manejandoVentanas4()
    if ej == 7:
        configuracionGrafico1()
    if ej == 8:
        configuracionGrafico2()
    if ej == 9:
        configuracionGrafico3()
    if ej == 10:
        configuracionGrafico4()
    if ej == 11:
        tiposDeGraficosI1()
    if ej == 12:
        tiposDeGraficosI2()
    if ej == 13:
        tiposDeGraficosI3()
    if ej == 14:
        tiposDeGraficosI4()
    if ej == 15:
        tiposDeGraficosI5()
    if ej == 16:
        tiposDeGraficosII1()
    if ej == 17:
        tiposDeGraficosII2()
    if ej == 18:
        tiposDeGraficosII3()
    if ej == 19:
        tiposDeGraficosII4()
    if ej == 20:
        n=int(input("introduzca el numero de la funcion que desea ver:"))
        representarFunciones(n)
    if ej == 21:
        representarFuncionesC()
    if ej == 22:
        ejecutarEjercicio2a()
    if ej == 23:
        compararTuplaLista()
    if ej == 24:
        ejecutarEjercicio2c()
    if ej == 25:
        ejecutarEjercicio3a()