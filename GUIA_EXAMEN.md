# Guía del examen desde cero

## 1. Al sentarte en el ordenador

El examen se realiza en Linux. Abre **Terminal** desde el menú de aplicaciones.

Órdenes imprescindibles:

```bash
pwd                 # muestra la carpeta actual
ls                  # muestra el contenido
cd carpeta          # entra en una carpeta
cd ..               # retrocede
mkdir nombre        # crea una carpeta
```

## 2. Obtener las prácticas

El documento oficial exige clonar un repositorio público:

```bash
cd Escritorio
git clone URL_DEL_REPOSITORIO
cd NOMBRE_DEL_REPOSITORIO
ls
```

Cuando se cree el repositorio, la URL debe estar anotada en papel o en una nota accesible.

## 3. Editar con Vim

```bash
vim nombre_del_archivo
```

- `i`: empezar a escribir.
- `Esc`: abandonar el modo escritura.
- `:w`: guardar.
- `:q`: salir.
- `:wq`: guardar y salir.
- `:q!`: salir sin guardar.

## 4. Ejecutar Python

```bash
cd p1_python
python3 master_mind.py
```

Introduce cinco números con cualquier separador, por ejemplo `[1,2,3,4,5]`. El programa no utiliza `split()`.

## 5. Ejecutar Greenfoot

1. Abre Greenfoot.
2. Pulsa **Scenario > Open**.
3. Selecciona la carpeta `p3_greenfoot`.
4. Pulsa **Compile**.
5. Pulsa **Run**.
6. Controla el cangrejo con las flechas izquierda y derecha.

## 5. Ejecutar Hundir la Flota

```bash
cd p2_python
python3 hundir_flota.py
```

Introduce coordenadas con una letra de la A a la J y una fila del 1 al 10, por ejemplo `B3`. Cuando dispare el ordenador, responde `A`, `T` o `H` según haya obtenido agua, tocado o hundido.

## 6. Ejecutar Haskell

```bash
cd p4_haskell
ghci Ejercicios.hs
```

Pruebas:

```haskell
resto 12 5
sumatorio 2 5
reverso "hola"
divisores 30
primos 20
decBin 4
binDec [1,1,1]
sinRep [1,2,1,5,4,2,3]
```

Después de editar el fichero, escribe `:r` para recargar. Para salir, `:q`.

## 7. Qué hacer cuando te pidan una modificación

1. Repite con tus palabras lo que te han pedido.
2. Localiza la clase o función relacionada.
3. Cambia una sola cosa cada vez.
4. Guarda.
5. Compila o ejecuta.
6. Si hay un error, lee la primera línea que indique archivo y número de línea.
7. Demuestra el resultado al profesor.

No cambies muchas partes a la vez y no borres código que ya funciona.
