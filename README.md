# 📘 Fundamentos de Python: Estructuras de Control y Funciones

## 📌 Descripción del proyecto

Este proyecto tiene como objetivo aplicar y demostrar los conocimientos adquiridos en Python sobre:

* Estructuras de control condicional
* Estructuras de control iterativo
* Funciones

Se desarrolló un conjunto de ejercicios organizados en carpetas, permitiendo comprender cómo se controla el flujo de ejecución de un programa y cómo se reutiliza código mediante funciones.

---

## 🎯 Objetivo

Construir un proyecto práctico que integre:

* Uso de variables y operadores
* Toma de decisiones con condicionales
* Repetición de procesos con bucles
* Creación y uso de funciones
* Organización del código en una estructura clara

---

## 📁 Estructura del proyecto

```
fundamentos_python_control_fun/
│
├── src/
│   ├── condicionales/
│   ├── iterativas/
│   ├── funciones/
│
└── README.md
```

---

## 🧠 Contenido del proyecto

### 🔹 1. Condicionales

En esta carpeta se desarrollaron ejercicios relacionados con la toma de decisiones en Python.

#### ✔ Temas aplicados:

* `if` básico → Ejecuta código si una condición es verdadera
* `if-else` → Permite dos caminos (verdadero/falso)
* `if-elif-else` → Manejo de múltiples condiciones
* `match-case` → Evaluación de múltiples opciones (similar a switch)
* Operadores lógicos (`and`, `or`, `not`)
* Condicionales anidados → decisiones dentro de otras decisiones
* Operador ternario → forma corta de if-else
* Evaluación de cortocircuito → optimización evitando errores

#### 📌 Ejemplo:

```python
if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")
```

---

### 🔹 2. Iterativas

Se implementaron estructuras que permiten repetir instrucciones automáticamente.

#### ✔ Temas aplicados:

* Bucle `for` → recorrer listas, cadenas y rangos
* Función `range()` → generar secuencias numéricas
* Bucle `while` → repetir mientras se cumpla una condición
* `break` → detener un bucle
* `continue` → saltar una iteración
* `pass` → no hacer nada (placeholder)
* `else` en bucles → ejecutar código al terminar correctamente

#### 📌 Ejemplo:

```python
for i in range(5):
    print(i)
```

---

### 🔹 3. Funciones

Se desarrollaron funciones para reutilizar código y organizar mejor el programa.

#### ✔ Temas aplicados:

* Definición de funciones con `def`
* Parámetros y argumentos
* Valores de retorno con `return`
* Funciones con múltiples valores
* Uso de `*args` y `**kwargs`
* Docstrings para documentación

#### 📌 Ejemplo:

```python
def sumar(a, b):
    return a + b
```

---

## ⚙️ Requisitos del sistema

* Python 3.x
* Visual Studio Code (u otro editor)
* Conexión a internet (opcional)
* Cuenta en GitHub

---

## ▶️ Cómo ejecutar el proyecto

1. Abrir la carpeta en Visual Studio Code
2. Ir a la ruta del archivo `.py`
3. Ejecutar el archivo:

```bash
python nombre_archivo.py
```

O con clic derecho:

👉 **Run Python File**

---

## 🧪 Pruebas realizadas

* Se ejecutaron todos los archivos individualmente
* Se validó la entrada de datos del usuario
* Se verificó el correcto funcionamiento de condiciones y ciclos
* Se probaron funciones con diferentes argumentos

---

## 📊 Resultados obtenidos

* Se logró comprender el flujo de ejecución en Python
* Se aplicaron correctamente estructuras de control
* Se mejoró la organización del código
* Se implementaron funciones reutilizables

---

## ⚠️ Dificultades encontradas

* Manejo de errores en entradas del usuario
* Comprensión de condicionales anidados
* Uso correcto de `break` y `continue`
* Diferencia entre imprimir (`print`) y retornar (`return`)

---

## ✅ Conclusiones

Este proyecto permitió:

* Entender cómo los programas toman decisiones
* Automatizar tareas repetitivas
* Crear código modular mediante funciones
* Mejorar la lógica de programación

El uso combinado de condicionales, ciclos y funciones es fundamental para desarrollar programas más eficientes y organizados.

---

## 👨‍💻 Autor

**Nombre:** Kelin Marcela Montoya Ruiz
**Programa:** Análisis y Desarrollo de Software
**Ficha:** 3114227
**Actividad:** GA1 220501093-04 AA1 EV02

---

## 📌 Nota final

Este proyecto demuestra el dominio de los fundamentos de Python y sienta las bases para desarrollar aplicaciones más complejas en el futuro.
