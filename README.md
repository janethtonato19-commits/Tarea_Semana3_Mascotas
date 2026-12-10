TAREA SEMANA 3

Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

Nombre del estudiante: Tonato Chacón Janeth Alexandra.

Asignatura: Programación Orientada a Objetos.

1. Descripción del proyecto

El presente proyecto consiste en desarrollar un sistema básico de gestión de mascotas utilizando dos enfoques de programación: la Programación Tradicional y la Programación Orientada a Objetos (POO).
Ambos programas permiten registrar y mostrar información de dos mascotas mediante tres datos principales: nombre, especie y edad.

2. Programación Tradicional

El primer programa utiliza variables y funciones para registrar los datos de las mascotas mediante el teclado.

Se implementaron dos funciones principales:
- registrar_mascota(): permite ingresar los datos de cada mascota.
- mostrar_mascota(): presenta la información registrada de manera organizada.

3. Programación Orientada a Objetos

El segundo programa utiliza una clase llamada Mascota, que contiene tres atributos:
- nombre
- especie
- edad

También incluye dos métodos:
- mostrar_informacion(): presenta los datos de cada mascota.
- hacer_sonido(): representa el sonido de acuerdo con la especie registrada.

Se crearon dos objetos diferentes para demostrar el funcionamiento correspondiente.

4. Reflexión personal
Al desarrollar esta actividad pude comprender mejor las diferencias entre la Programación Tradicional y la Programación Orientada a Objetos.

En la programación tradicional, la información se administra mediante variables y las funciones permiten realizar diferentes tareas. Es una forma sencilla de resolver problemas pequeños, como el registro de mascotas.

La Programación Orientada a Objetos permite organizar la información y las acciones relacionadas dentro de una clase. En este ejercicio, la clase Mascota representa un modelo que permite crear diferentes objetos, cada uno con sus propios atributos y comportamientos.

Considero que ambos enfoques son importantes en el desarrollo de software, pero la POO facilita la organización, reutilización y ampliación del código cuando los programas necesitan incorporar nuevas características.

Esta práctica me permitió aplicar los conocimientos estudiados durante la semana y comprender cómo una misma solución puede desarrollarse utilizando diferentes técnicas de programación.

5. Estructura del proyecto

Tarea_semana3_mascota/
│
├── programacion_tradicional/
│   └── tradicional.py
│
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
│
└── README.md