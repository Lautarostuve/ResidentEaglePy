# Resident Eagle

Resident Eagle es un juego 2D de acción y supervivencia desarrollado en Python con Pygame. El jugador controla a un águila que debe enfrentarse a oleadas de enemigos, avanzar por distintos escenarios y derrotar jefes.

## Qué incluye

- Un menú de inicio, **7 niveles jugables** y una pantalla final de victoria.
- **2 jefes** en el nivel dedicado a la pelea contra ellos, además de enemigos como zombis, águilas, dragones y zombis de fuego, y sus proyectiles.
- Combate con shurikens y armas que se pueden desbloquear durante la partida, como pistola y katana.
- Sistema de vidas, objetos de curación, contador de bajas e inventario.
- Gráficos, fondos, animaciones y efectos de sonido y música incluidos en `assets/`.

## Cómo jugar

Desde la carpeta del proyecto, instala Pygame si aún no está instalado y ejecuta el juego:

```powershell
py -m pip install pygame
py ResidentEagle.py
```

En el menú, presiona **X** para comenzar. Usa **W**, **A**, **S** y **D** para moverte, y el **clic del mouse** para disparar. Selecciona las armas con **1**, **2** y **3** cuando estén desbloqueadas; presiona **L** para alternar pantalla completa.

Como dato, el juego comenzó como un proyecto para Wollok, un lenguaje de programación orientado a objetos desarrollado por un profesor de la facultad, y luego fue migrado a Pygame.
