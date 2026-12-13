# Práctica 3 — Greenfoot

Abre esta carpeta con Greenfoot y pulsa **Compile**. No depende de imágenes externas: los actores dibujan su propia imagen.

## Clases

- `CrabWorld`: crea el mundo, actores y condiciones de final.
- `Crab`: jugador, flechas, colisiones y puntuación.
- `Worm`: gusano normal, un punto.
- `SpecialWorm`: gusano especial, dos puntos.
- `Lobster`: enemigo autónomo.
- `Whale`: tercer jugador que crece.
- `Counter`: contador encapsulado.

## Cambio sencillo de ejemplo

En `Crab.java`, cambia:

```java
move(4);
```

por:

```java
move(7);
```

Compila otra vez y comprueba que el cangrejo se mueve más rápido.
