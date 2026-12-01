# SpaceInvaders_PyGame

*Shoot 'em up* espacial en 2D desarrollado en Python con [Pygame](https://www.pygame.org/): esquiva y destruye meteoritos, combate naves enemigas y supera 4 niveles.

## Gameplay

<!-- GAMEPLAY: para incrustar el vídeo, edita este README en github.com, borra la línea de abajo
     y arrastra aquí el archivo .mp4. GitHub pondrá un enlace que se muestra como reproductor. -->
*Vídeo pendiente de subir.*

## Cómo ejecutarlo

- Python 3.8+
- Pygame

```bash
pip install pygame
python main.py
```

Si `pip install pygame` falla (puede pasar con versiones muy nuevas de Python), instala `pip install pygame-ce`, que es compatible.

## Controles

| Acción                     | Jugador 1                  | Jugador 2             |
|----------------------------|----------------------------|-----------------------|
| Mover                      | Flechas                    | W A S D               |
| Disparar                   | ESPACIO o Ctrl derecho     | Shift izquierdo o F   |
| Elegir nivel (menú)        | ↑ / ↓ o 1–4, ENTER         | W / S                 |
| Elegir número de jugadores | 1 / 2                      | —                     |
| Pausar / continuar         | ESC                        | ESC                   |
| Velocidad + / −            | + / −                      | —                     |
| Escribir nombre (al final) | Teclado + ENTER            | —                     |
| Siguiente nivel (al superarlo) | N                      | N                     |
| Reiniciar (al terminar)    | R                          | R                     |
| Volver al menú             | M (pausa o pantalla final), ESC (elección de jugadores) | M |
| Salir                      | Cerrar la ventana          |                       |

## Los 11 puntos pedidos

| #  | Punto                                           | Explicación |
|----|-------------------------------------------------|-------------|
| 1  | Fondo del juego                                 | [Reto 17](#reto-17--fondo-del-juego) |
| 2  | El jugador dispara, destruye meteoritos y suma puntos extra | [Reto 18](#reto-18--disparar-y-destruir-meteoritos) |
| 3  | Sonidos: disparo, explosión y daño              | [Reto 19](#reto-19--sonidos) |
| 4  | Meteoritos que giran y colisiones precisas      | [Reto 20](#reto-20--meteoritos-que-giran-y-colisiones-precisas) |
| 5  | Meteoritos que se parten                        | [Reto 21](#reto-21--meteoritos-que-se-parten) |
| 6  | Naves enemigas que disparan                     | [Reto 22](#reto-22--naves-enemigas-que-disparan) |
| 7  | Fondo en movimiento                             | [Reto 23](#reto-23--fondo-en-movimiento) |
| 8  | 4 niveles                                       | [Reto 24](#reto-24--cuatro-niveles) |
| 9  | Un nivel se completa aguantando 1 min 30 s      | [Reto 25](#reto-25--terminar-un-nivel-aguantando-1-min-30-s) |
| 10 | Menú inicial para seleccionar nivel             | [Reto 26](#reto-26--menú-inicial-para-seleccionar-nivel) |
| 11 | Solo se pasa de nivel tras superar el anterior  | [Reto 27](#reto-27--solo-se-pasa-al-siguiente-nivel-si-se-ha-superado-el-anterior) |

## Características

- Ventana de 800×600 a 60 FPS.
- **Menú inicial** con 4 niveles y TOP 5; después se elige **1 o 2 jugadores** en el mismo teclado.
- **4 niveles** con dificultad creciente, que se **desbloquean** uno tras otro.
- Un nivel se supera **aguantando 1 min 30 s**, con barra de progreso.
- **Fondo espacial en movimiento** con capas de estrellas (*parallax*).
- **Disparos láser** y **efectos de sonido**.
- **Meteoritos giratorios** que **se parten**, con **colisiones precisas** píxel a píxel.
- **Naves enemigas** que patrullan y disparan (en los niveles 3 y 4, apuntando).
- **Puntuación**: +1 por meteorito esquivado, +5 / +7 / +10 por meteorito destruido y +25 por nave.
- **Dificultad progresiva** dentro de cada nivel.
- **3 vidas** por jugador, con 2 s de invulnerabilidad tras cada impacto.
- **Power-ups** cada 8 s: velocidad, vida extra o escudo.
- **Pausa**, velocidad ajustable del jugador 1, récord y ranking guardado en `scores.txt`.
- Todas las imágenes y sonidos salen de la carpeta `assets/`.
- Configuración centralizada en `config.py`.

## Estructura

| Archivo         | Descripción                                                  |
|-----------------|--------------------------------------------------------------|
| `main.py`       | Inicialización, bucle principal, teclas y cambio de pantalla. |
| `config.py`     | Constantes del juego y datos de los niveles.                 |
| `world.py`      | Clase `World`: la partida en curso (objetos, reloj, puntos y colisiones). |
| `player.py`     | Clase `Player`: movimiento, disparo, vidas y efectos.        |
| `obstacle.py`   | Clase `Obstacle`: meteoritos que giran y se parten.          |
| `enemy.py`      | Clase `Enemy`: naves enemigas que disparan.                  |
| `laser.py`      | Clase `Laser`: disparos.                                     |
| `powerup.py`    | Clase `PowerUp`: objetos especiales y sus efectos.           |
| `explosion.py`  | Clase `Explosion`: destello y chispas.                       |
| `collisions.py` | Función `collides()`: colisión precisa con máscaras.         |
| `level.py`      | Clase `Level`: ajustes de cada nivel.                        |
| `progress.py`   | Guarda en `progress.txt` los niveles desbloqueados.          |
| `menu.py`       | Clase `LevelMenu`: menú inicial de niveles.                  |
| `hud.py`        | Textos en pantalla: marcador, barra, pausa y pantalla final. |
| `background.py` | Clase `Background`: fondo en movimiento.                     |
| `sounds.py`     | Clase `SoundManager`: efectos de sonido.                     |
| `scores.py`     | Lectura y guardado de récords en `scores.txt`.               |
| `assets.py`     | Carga de imágenes y archivos de la carpeta `assets/`.        |

## Retos

### Reto 1 — Límites de pantalla

Los dos jugadores ya no pueden salir de la ventana por ninguno de los cuatro lados.

- Se añadió el método `Player.keep_inside_screen()`, que usa `self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))` para recolocar el rectángulo del jugador dentro de la pantalla.
- Se llama al final de `moveArrows()` y de `moveWASD()`, así que funciona para ambos jugadores.

### Reto 2 — Tamaños aleatorios

Cada obstáculo tiene ahora un tamaño aleatorio entre 20 y 70 píxeles.

- Se añadieron las constantes `OBSTACLE_MIN_SIZE` y `OBSTACLE_MAX_SIZE` en `config.py`.
- En `Obstacle.__init__()` el tamaño se calcula con `random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)`.
- La posición horizontal se sigue eligiendo con `random.randint(0, WIDTH - size)`, que usa el tamaño real del obstáculo, así que siempre aparece completamente dentro del ancho de la ventana.

### Reto 3 — Colisión del segundo jugador

La partida termina ahora cuando un obstáculo golpea a **cualquiera** de los dos jugadores.

- En el bucle de actualización de obstáculos de `main.py`, la condición de colisión pasa a ser `player.rect.colliderect(obstacle.rect) or player2.rect.colliderect(obstacle.rect)`.
- Se actualizó la lista de características para reflejar el nuevo comportamiento.

### Reto 4 — Pausar el juego

Al pulsar **ESC** el juego se detiene y aparece el mensaje **PAUSE** en el centro de la pantalla. Al pulsar ESC de nuevo, continúa.

- Nueva variable `paused` en `main.py`, que se alterna en el evento `KEYDOWN` con `pygame.K_ESCAPE` (solo si la partida no ha terminado).
- La lógica de actualización solo se ejecuta si `not game_over and not paused`, por lo que durante la pausa los jugadores no se mueven, los obstáculos no caen y no aparecen nuevos.
- Se guarda el instante de inicio de la pausa (`pause_start_time`) y, al reanudar, se suma el tiempo pausado a `last_obstacle_spawn_time`. Así el temporizador de aparición no "cuenta" el tiempo en pausa y no surge un obstáculo justo al continuar.
- El mensaje se dibuja tras el resto de elementos, de modo que el jugador sigue viendo la escena congelada.

### Reto 5 — Reiniciar la partida

Cuando aparece **Game Over**, se muestra el aviso *Press R to restart*. Al pulsar **R** empieza una nueva partida sin cerrar el programa (desde el Reto 10, pasando antes por la pantalla de selección de jugadores).

- `Player` guarda su posición inicial en `self.start_position` y tiene un nuevo método `reset_position()` que la restaura con `self.rect.topleft = self.start_position`.
- En `main.py`, el evento `KEYDOWN` con `pygame.K_r` (solo si `game_over` es verdadero):
  - pone la puntuación a cero,
  - vacía la lista de obstáculos,
  - devuelve a los dos jugadores a su posición inicial,
  - reinicia el temporizador de aparición de obstáculos,
  - y vuelve a poner `game_over = False`.

### Reto 6 — Tiempo de supervivencia

Debajo de la puntuación se muestra `Time: Ns`, los segundos que llevan sobreviviendo los jugadores.

- Nueva variable `game_start_time`, con el instante (`pygame.time.get_ticks()`) en que empezó la partida.
- `survival_time = (current_time - game_start_time) // 1000` se calcula **solo dentro del bloque de actualización** (`not game_over and not paused`), así que el valor mostrado se congela automáticamente en Game Over.
- Al salir de la pausa, el tiempo pausado se suma también a `game_start_time`, de modo que el contador continúa donde se quedó en lugar de saltar.
- Al reiniciar con R, `game_start_time` vuelve al instante actual y `survival_time` a cero.

### Reto 7 — Dificultad progresiva

Cada 10 puntos los obstáculos aparecen con más frecuencia: el intervalo de aparición se reduce 50 ms por nivel, sin bajar nunca de 150 ms.

| Puntos  | Intervalo |
|---------|-----------|
| 0–9     | 500 ms    |
| 10–19   | 450 ms    |
| 20–29   | 400 ms    |
| …       | …         |
| 70 o más| 150 ms    |

- Nuevas constantes en `config.py`: `POINTS_PER_DIFFICULTY_LEVEL = 10`, `SPAWN_DELAY_DECREASE = 50` y `MIN_SPAWN_OBSTACLE_DELAY = 150`.
- En cada fotograma, `main.py` calcula:
  - `difficulty_level = score // POINTS_PER_DIFFICULTY_LEVEL`
  - `spawn_delay = max(MIN_SPAWN_OBSTACLE_DELAY, SPAWN_OBSTACLE_DELAY - difficulty_level * SPAWN_DELAY_DECREASE)`
- `max()` garantiza el límite inferior de 150 ms.
- Como el intervalo se deriva directamente de la puntuación, al reiniciar con R (puntuación a cero) la dificultad vuelve sola al nivel inicial.

### Reto 8 — Cambiar velocidad

El jugador 1 aumenta su velocidad con **+** y la reduce con **−**, siempre entre 2 y 12. La velocidad actual se muestra en pantalla como `Speed: N`.

- Nuevas constantes en `config.py`: `PLAYER_MIN_SPEED = 2`, `PLAYER_MAX_SPEED = 12` y `PLAYER_SPEED_STEP = 1`.
- Nuevo método `Player.change_speed(amount)`, que limita el resultado con `max(PLAYER_MIN_SPEED, min(PLAYER_MAX_SPEED, self.speed + amount))`.
- En `main.py` se usa el evento `KEYDOWN`, que se dispara **una sola vez por pulsación** (a diferencia de `key.get_pressed()`, que seguiría sumando mientras la tecla esté mantenida).
- Se aceptan `K_PLUS`/`K_MINUS`, las teclas del teclado numérico (`K_KP_PLUS`/`K_KP_MINUS`) y también el carácter escrito (`event.unicode`), para que funcione con distintas distribuciones de teclado.
- Solo se puede cambiar mientras se juega (no en pausa ni en Game Over).
- Al reiniciar con R, `Player.reset_speed()` devuelve al jugador su velocidad inicial.

### Reto 9 — Récord de puntuación

Junto a la puntuación actual se muestra el récord: `Score: N    High Score: M`.

- Nueva variable `high_score` en `main.py`, inicializada a cero al arrancar el programa.
- Cada vez que la puntuación sube, se actualiza con `high_score = max(high_score, score)`.
- El reinicio con R pone `score` a cero pero **no** toca `high_score`, así que el récord se conserva entre partidas.
- El récord vive en memoria: se pierde al cerrar el programa.

### Reto 10 — Elegir número de jugadores al empezar

Al arrancar, el juego muestra la pantalla *Number of players? — Press 1 or 2*. Solo se aceptan las teclas **1** y **2**; según la elección aparecen uno o dos jugadores.

- Nuevas variables en `main.py`:
  - `selecting_players`: indica si estamos en la pantalla de selección.
  - `num_players`: número de jugadores elegido.
  - `active_players`: lista con los jugadores que participan (`[player]` o `[player, player2]`).
- Mientras `selecting_players` es verdadero, solo se procesan las teclas 1/2 (se comprueba `event.unicode`, así funcionan tanto la fila de números como el teclado numérico). No funcionan la pausa ni el cambio de velocidad.
- Al elegir, se ponen en marcha los temporizadores de aparición y de supervivencia, para que el tiempo pasado en el menú no cuente.
- Las colisiones, el dibujado y el reinicio recorren `active_players`, y `player2.moveWASD()` solo se llama si hay dos jugadores. Así, en modo de un jugador, el jugador 2 ni se ve ni puede chocar.
- La pantalla de selección hace `continue` tras dibujarse, de modo que no se muestra el HUD hasta que empieza la partida.
- Al reiniciar con R se vuelve a la pantalla de selección, de modo que se puede cambiar el número de jugadores en cada partida.

### Reto 11 — Sistema de vidas

Cada jugador empieza con **3 vidas**. Un impacto le quita una vida en lugar de terminar la partida, y después tiene **2 segundos de invulnerabilidad** (el jugador parpadea) para no perder varias vidas con la misma colisión. La partida termina cuando **todos** los jugadores activos se quedan sin vidas; el jugador que se queda sin vidas desaparece mientras el otro sigue jugando.

- Nuevas constantes en `config.py`: `PLAYER_LIVES = 3`, `INVULNERABILITY_TIME = 2000` y `BLINK_INTERVAL = 100`.
- Nuevos atributos y métodos en `Player`:
  - `lives` e `invulnerable_until` (instante de juego hasta el que no recibe daño).
  - `is_alive()`, `is_invulnerable(now)`, `take_hit(now)` (resta una vida solo si no es invulnerable) y `reset_lives()`.
  - `draw(surface, now)` se salta el dibujado en intervalos alternos mientras es invulnerable, creando el parpadeo.
- En `main.py`, solo los jugadores vivos se mueven, se dibujan y pueden chocar. El marcador muestra `P1 Lives` / `P2 Lives` en el color de cada jugador.
- **Reloj de juego (`game_time`)**: se sustituye `pygame.time.get_ticks()` por un contador propio que suma el `dt` de `clock.tick(FPS)` **solo mientras se está jugando**. Así la invulnerabilidad, la aparición de obstáculos y el tiempo de supervivencia se detienen solos en pausa, menú y Game Over, y ya no hace falta desplazar cada temporizador al reanudar (simplifica lo hecho en los retos 4 y 6).
- Al reiniciar con R se restauran las vidas de ambos jugadores.

### Reto 12 — Objetos especiales (power-ups)

Cada 8 segundos de juego cae un objeto especial (un círculo con una letra, para distinguirlo de los obstáculos cuadrados). El primer jugador vivo que lo toca recibe su efecto:

| Objeto | Color    | Efecto                                                          |
|--------|----------|-----------------------------------------------------------------|
| **S**  | Amarillo | +4 de velocidad durante 5 s.                                    |
| **L**  | Verde    | Recupera una vida (máximo 5).                                   |
| **I**  | Lila     | Escudo: invulnerable durante 5 s (burbuja alrededor de la nave).   |

- Nueva clase `PowerUp` en el archivo independiente `powerup.py`, con `move()`, `is_off_screen()`, `draw()` y `apply(player, now)`, que aplica el efecto según su tipo (`SPEED`, `LIFE` o `SHIELD`, elegido al azar).
- Nuevas constantes en `config.py`: `POWERUP_SPAWN_DELAY`, `POWERUP_SIZE`, `POWERUP_FALL_SPEED`, `POWERUP_DURATION`, `SPEED_BOOST_AMOUNT` y `PLAYER_MAX_LIVES`.
- Cambios en `Player`:
  - `current_speed()` = velocidad base + `speed_boost`; el movimiento usa ahora esta velocidad.
  - `activate_speed_boost(now)`, `activate_shield(now)`, `add_life()` y `reset_effects()`.
  - `is_invulnerable(now)` también tiene en cuenta el escudo (`has_shield(now)`).
- **Los efectos temporales desaparecen solos**: cada fotograma se llama a `update_effects(game_time)`, que elimina el aumento de velocidad cuando pasa su duración; el escudo se compara directamente con `shield_until`. Como usan `game_time`, el tiempo de los efectos no corre durante la pausa.
- El marcador muestra junto a las vidas los segundos que quedan de cada efecto (`SPEED 3s`, `SHIELD 2s`), y `Speed:` muestra la velocidad real incluyendo el aumento.
- Al reiniciar se eliminan los power-ups de la pantalla y los efectos de los jugadores.

### Reto 13 — Guardar récords en fichero

Los récords se guardan en el archivo `scores.txt`. Al terminar cada partida se pide el nombre del jugador con una entrada de texto hecha en Pygame, y la pantalla inicial muestra las **5 mejores puntuaciones** de mayor a menor.

- Nuevo módulo `scores.py`:
  - `load_scores()` lee el fichero (una línea `nombre;puntos` por partida), ignora líneas mal formadas y devuelve la lista ordenada de mayor a menor con `sort(key=..., reverse=True)`.
  - `top_scores()` devuelve las 5 primeras.
  - `save_score(name, score)` añade una línea al final del fichero (modo `"a"`).
  - La ruta se calcula a partir de la carpeta de `scores.py`, así el fichero se encuentra aunque el juego se lance desde otra carpeta.
- Nuevas constantes en `config.py`: `SCORES_FILE`, `TOP_SCORES_COUNT`, `MAX_NAME_LENGTH` y `DEFAULT_PLAYER_NAME`.
- **Entrada de texto en Pygame** (estado `entering_name` en `main.py`):
  - Cada `KEYDOWN` añade `event.unicode` al nombre (máximo 12 caracteres; el `;` no se admite porque separa nombre y puntos en el fichero).
  - BACKSPACE borra el último carácter y ENTER guarda la puntuación. Si el nombre está vacío se guarda como `Player`.
  - Se dibuja un cursor parpadeante. Mientras se escribe, la tecla R escribe una "r" en lugar de reiniciar; el aviso *Press R to restart* aparece tras guardar.
- Al iniciar el juego se lee el fichero y la pantalla de selección de jugadores muestra el **TOP 5**. Tras guardar se vuelve a leer, así que la nueva puntuación aparece en el ranking al volver a esa pantalla.
- El **High Score** del Reto 9 se inicializa ahora con la mejor puntuación del fichero, de modo que se conserva también entre ejecuciones.
- `scores.txt` se añade a `.gitignore`, ya que son datos locales de cada equipo.

### Reto 14 — Sprite del jugador

Las naves de los jugadores dejan de ser cuadrados de color y pasan a dibujarse con imágenes. Los gráficos son del paquete **Space Shooter Remastered de Kenney** (licencia CC0, ver `assets/license.txt`), que se añade al repositorio en la carpeta `assets/`.

- Nuevo módulo `assets.py`:
  - `find_asset(name)` busca un archivo por su nombre en `assets/` y todas sus subcarpetas con `os.walk()`, así en `config.py` basta con poner el nombre del archivo.
  - `load_image(name, width)` carga la imagen con `convert_alpha()` (para mantener la transparencia) y, si se indica `width`, la escala con `smoothscale` conservando sus proporciones.
  - Las imágenes cargadas se guardan en una caché, de modo que cada archivo se lee del disco una sola vez.
  - La ruta de `assets/` se calcula a partir de la carpeta de `assets.py`, así se encuentra aunque el juego se lance desde otra carpeta.
- Nuevas constantes en `config.py`: `PLAYER_IMAGE` (nave azul del jugador 1), `PLAYER2_IMAGE` (nave naranja del jugador 2) y `PLAYER_WIDTH` (60 px de ancho).
- Cambios en `Player`:
  - El constructor recibe el parámetro `image_name` y el `rect` toma el tamaño de la imagen con `get_rect()`, así las colisiones se ajustan a la nave.
  - `draw()` usa `surface.blit()` en lugar de `pygame.draw.rect()`. El parpadeo de invulnerabilidad y el contorno del escudo funcionan igual que antes.
  - El color del jugador se mantiene para el marcador.

### Reto 15 — Meteoritos

Los obstáculos dejan de ser cuadrados de colores y pasan a ser meteoritos. Los gráficos son del paquete **Space Shooter Remastered de Kenney** (licencia CC0).

- Nueva constante `METEOR_IMAGES` en `config.py` con 6 meteoritos grandes (3 marrones y 3 grises). Sustituye a `OBSTACLES_COLORS`, que ya no se usa.
- Cambios en `Obstacle`:
  - Cada obstáculo elige un meteorito al azar con `random.choice()` y lo carga con `load_image()` (Reto 14), usando el tamaño aleatorio entre `OBSTACLE_MIN_SIZE` y `OBSTACLE_MAX_SIZE` como ancho. Gracias a la caché, cada combinación de imagen y tamaño solo se escala una vez.
  - El `rect` toma el tamaño de la imagen y se coloca justo encima de la pantalla con `bottomleft=(x, 0)`; la posición `x` se calcula con el ancho real de la imagen para que no se salga por la derecha.
  - `draw()` usa `surface.blit()` para dibujar la imagen.

### Reto 16 — Iconos de los power-ups

Los power-ups dejan de dibujarse como círculos con una letra y pasan a mostrar un icono de su efecto. Los gráficos son del paquete **Space Shooter Remastered de Kenney** (licencia CC0).

| Objeto  | Imagen                   | Efecto                         |
|---------|--------------------------|--------------------------------|
| Speed   | `powerupYellow_bolt.png` | +4 de velocidad durante 5 s.   |
| Life    | `pill_green.png`         | Recupera una vida (máximo 5).  |
| Shield  | `powerupBlue_shield.png` | Escudo durante 5 s.            |

- Nuevas constantes en `config.py`: `SPEED_POWERUP_IMAGE`, `LIFE_POWERUP_IMAGE` y `SHIELD_POWERUP_IMAGE`. `POWERUP_SIZE` pasa a ser el ancho del icono (antes era el diámetro del círculo).
- Cambios en `PowerUp`:
  - El diccionario `STYLES` (color y letra) se sustituye por `IMAGES`, que asocia cada tipo con su imagen. El tipo se sigue eligiendo al azar entre sus claves.
  - La imagen se carga con `load_image()` (Reto 14) y el `rect` toma su tamaño, colocándose justo encima de la pantalla como los meteoritos.
  - `draw(surface)` usa `surface.blit()` y ya no necesita recibir una fuente.
- En `main.py` se llama a `powerup.draw(screen)` sin la fuente; `small_font` se sigue usando para el ranking y los temporizadores de los efectos.

### Reto 17 — Fondo del juego

El fondo negro liso se sustituye por un fondo espacial. Las imágenes son del paquete **Space Shooter Remastered de Kenney** (licencia CC0, carpeta `assets/Backgrounds/`).

- Nueva clase `Background` en el módulo `background.py`.
- Las imágenes de fondo miden 256×256 píxeles, menos que la ventana (800×600), así que se repiten en forma de **mosaico**: dos bucles `for` recorren la ventana de 256 en 256 píxeles y pegan una copia en cada posición.
- El mosaico se monta **una sola vez** en `__init__()` sobre una superficie del tamaño de la ventana; cada fotograma solo hace un `blit`, que es mucho más rápido que pegar todas las piezas 60 veces por segundo.
- En `main.py`, `screen.fill(BACKGROUND_COLOR)` pasa a ser `background.draw(screen)`. Se dibuja **lo primero** de cada fotograma para que el resto quede por encima.
- En `config.py`, `BACKGROUND_COLOR` se sustituye por `BACKGROUND_IMAGE`; para cambiar de fondo basta con poner otro nombre (`black.png`, `blue.png`, `purple.png`…).

### Reto 18 — Disparar y destruir meteoritos

Los jugadores disparan láseres. Un meteorito alcanzado explota y da **5 puntos extra** (esquivarlo sigue dando 1).

| Jugador | Disparar                  | Láser |
|---------|---------------------------|-------|
| 1       | ESPACIO o Ctrl derecho    | Azul  |
| 2       | Shift izquierdo o F       | Verde |

- Nueva clase `Laser` (`laser.py`): imagen, `rect` y velocidad vertical (negativa = hacia arriba). Tiene `move()`, `is_off_screen()` y `draw()`.
- Cambios en `Player`:
  - `try_shoot(now)` consulta `pygame.key.get_pressed()`, así que **mantener** la tecla dispara en ráfaga, pero solo se crea un láser si ha pasado `SHOOT_DELAY` (300 ms) desde el anterior (`next_shot_time`).
  - `reset()` deja al jugador listo para una partida nueva (posición, vidas, efectos, velocidad y arma).
- Colisiones: en `World.update_lasers()` cada láser se mueve y se compara con los meteoritos mediante `colliderect()`. Si hay impacto, desaparecen el láser y el meteorito, se suman `METEOR_DESTROY_POINTS` y se crea una explosión.
- Nueva clase `Explosion` (`explosion.py`): un destello en el centro (`laserRed08.png` o `laserRed09.png`) y 8 chispas (sprites de `assets/`) que salen en direcciones aleatorias (con `math.cos` y `math.sin`). Todo se va encogiendo con `pygame.transform.smoothscale()` durante 450 ms.
- **Reorganización del código**: `main.py` tenía mezclados menús, reglas y dibujo.
  - Nueva clase `World` (`world.py`): todo lo que ocurre en **una partida** (jugadores, meteoritos, power-ups, láseres, explosiones, reloj `time`, puntuación y colisiones). Empezar de cero es simplemente crear un `World` nuevo.
  - Nuevo módulo `hud.py`: funciones que escriben los textos en pantalla.
  - `main.py` se queda con el bucle principal, las teclas y el cambio entre pantallas.
- Como ahora se puntúa mucho más rápido, la dificultad (Reto 7) sube cada **50** puntos en vez de cada 10 (`POINTS_PER_DIFFICULTY_LEVEL`).
- El jugador 2 aparece ahora abajo (`PLAYER2_START`), para que no empiece tapado por el marcador.

### Reto 19 — Sonidos

El juego suena en tres momentos:

| Momento                 | Archivo                           | Origen |
|-------------------------|-----------------------------------|--------|
| Disparo                 | `assets/Bonus/sfx_laser1.ogg`     | Kenney (CC0) |
| Explosión de meteorito  | `assets/Bonus/sfx_zap.ogg`        | Kenney (CC0) |
| Daño al jugador         | `assets/Bonus/sfx_shieldDown.ogg` | Kenney (CC0) |

- Nueva clase `SoundManager` (`sounds.py`): carga cada sonido **una sola vez** al arrancar con `pygame.mixer.Sound()`, le ajusta el volumen y lo reproduce por su nombre con `play("shot")`. Si el ordenador no tiene salida de audio, el juego funciona en silencio.
- Los archivos y volúmenes están en el diccionario `SOUND_FILES` de `config.py`.
- `pygame.mixer.pre_init(buffer=512)` (antes de `pygame.init()`) reduce el retardo entre la acción y el sonido, y `set_num_channels(32)` permite que suenen muchos efectos a la vez.
- `World` reproduce los sonidos: al crear un láser, en `destroy_obstacle()` y en el nuevo método `damage_player()`. Este último solo suena si `take_hit()` devuelve `True`, es decir, si de verdad se ha perdido una vida (no durante la invulnerabilidad ni con escudo).
- Todos los sonidos salen de la carpeta `assets/Bonus/`; para cambiar uno basta con poner otro nombre de archivo en `SOUND_FILES`.

### Reto 20 — Meteoritos que giran y colisiones precisas

**Giro.** Cada meteorito rota mientras cae, con velocidad y sentido aleatorios (entre 0,5 y 3 grados por fotograma, `METEOR_MIN_SPIN` y `METEOR_MAX_SPIN`).

- `Obstacle` guarda la imagen sin girar (`original_image`) y el ángulo actual. En cada fotograma `rotate()` crea la imagen girada con `pygame.transform.rotozoom()`.
- Siempre se gira **desde la imagen original**: girar una imagen ya girada acumularía pérdida de calidad.
- Una imagen girada cambia de tamaño, así que el `rect` se vuelve a crear **alrededor del mismo centro** (`get_rect(center=...)`); si no, el meteorito «temblaría» al girar. El centro se guarda en un `Vector2`, que admite decimales.

**Colisiones precisas.** Antes se comparaban rectángulos, así que había impactos con las esquinas transparentes de las imágenes.

- Cada objeto (jugador, meteorito, láser y power-up) tiene ahora una **máscara** (`pygame.mask.from_surface()`): un mapa con los píxeles que se ven.
- Nueva función `collides(a, b)` en `collisions.py`:
  1. comprobación rápida: si los rectángulos no se tocan, no hay colisión;
  2. si se tocan, `mask.overlap()` mira si coincide algún píxel visible. El `offset` es la posición de un objeto respecto al otro.
- La máscara del meteorito se recalcula cada vez que gira, para que coincida con lo que se ve.

### Reto 21 — Meteoritos que se parten

Al disparar a un meteorito grande se parte en dos medianos, y cada mediano en dos pequeños. Los pequeños explotan sin dejar trozos.

| Tamaño  | Ancho (px) | Puntos | Se parte en  |
|---------|------------|--------|--------------|
| Grande  | 52–70      | 5      | 2 medianos   |
| Mediano | 34–48      | 7      | 2 pequeños   |
| Pequeño | 20–30      | 10     | —            |

- Los datos de cada tamaño están en el diccionario `METEOR_TIERS` de `config.py` (sustituye a `METEOR_IMAGES`; el rango total sigue siendo 20–70 px, como en el Reto 2).
- Los meteoritos nuevos eligen tamaño con `random.choices()` y los pesos de `METEOR_SPAWN_WEIGHTS` (50 % grandes, 30 % medianos y 20 % pequeños).
- `Obstacle` admite ahora `tier`, `center` y `velocity` para crear fragmentos. La velocidad es un `Vector2` (horizontal y vertical).
- `Obstacle.split()` devuelve dos fragmentos que salen **uno hacia cada lado**, con una velocidad de caída parecida a la del original.
- Los fragmentos rebotan en los bordes laterales para no salirse de la pantalla.
- En `World.destroy_obstacle()` se elimina el meteorito y se añaden sus fragmentos con `self.obstacles.extend(obstacle.split())`.

### Reto 22 — Naves enemigas que disparan

Cada 7 segundos puede aparecer una nave enemiga (máximo 2 a la vez). Baja hasta su altura de patrulla, se mueve de lado a lado y dispara láseres rojos hacia abajo.

- Un láser enemigo o chocar contra una nave quita una vida (el escudo y la invulnerabilidad protegen).
- Cada nave aguanta **2 impactos**; destruirla da **25 puntos**. Si chocas con ella también explota, pero sin dar puntos.
- Nueva clase `Enemy` (`enemy.py`): `move()` (baja y patrulla, cambiando de sentido en los bordes), `try_shoot(now)` (dispara cada 1,8 s, solo cuando ya está en pantalla), `take_hit()` y `draw()`.
- Se reutiliza la clase `Laser`: con velocidad positiva va hacia abajo y la imagen se voltea con `pygame.transform.flip()`.
- En `World`:
  - listas nuevas `enemies` y `enemy_lasers`, con su propio temporizador de aparición;
  - `update_enemies()`, `update_enemy_lasers()`, `hit_enemy()` y `destroy_enemy()`;
  - `find_collision(objeto, lista)` evita repetir el mismo bucle en cada tipo de choque.
- Nuevo sonido `enemy_shot` (`sfx_laser2.ogg`).
- Todos los ajustes están en `config.py` (`ENEMY_*`).

### Reto 23 — Fondo en movimiento

El fondo del Reto 17 se desplaza ahora hacia abajo, dando la sensación de que la nave avanza.

- **Desplazamiento sin cortes.** El mosaico se monta sobre una superficie **una pieza más alta** que la ventana (600 + 256 px). En cada fotograma se dibuja en `y = offset - 256` y `offset` aumenta con `(offset + velocidad) % 256`. Al completar una pieza entera vuelve a 0, donde la imagen es idéntica, así que el salto no se ve.
- **Parallax.** Encima hay dos capas de estrellas hechas con sprites (`star1.png` y `star2.png`): las lejanas son pequeñas y lentas; las cercanas, grandes y rápidas. La diferencia de velocidad crea sensación de profundidad. Una estrella que sale por abajo reaparece arriba en otra columna.
- `Background.update()` mueve el fondo y `Background.draw()` lo pinta. En `main.py` se llama a `update()` en todas las pantallas excepto en pausa.
- Ajustes en `config.py`: `BACKGROUND_SCROLL_SPEED` y `STAR_LAYERS`.

### Reto 24 — Cuatro niveles

| Nivel | Nombre          | Fondo   | Meteorito cada (mín.) | Velocidad meteoritos | Naves (máx.) | Vida nave | Disparo enemigo |
|-------|-----------------|---------|-----------------------|----------------------|--------------|-----------|-----------------|
| 1     | Asteroid Belt   | Azul    | 950 ms (650)          | 2–4                  | 1 cada 15 s  | 2         | Recto, cada 2,4 s |
| 2     | Enemy Territory | Morado oscuro | 800 ms (550)    | 2–5                  | 2 cada 10 s  | 2         | Recto, cada 2,0 s |
| 3     | Meteor Storm    | Violeta | 650 ms (450)          | 3–6                  | 2 cada 9 s   | 3         | **Apuntado**, cada 1,8 s |
| 4     | Final Frontier  | Negro   | 550 ms (380)          | 3–7                  | 3 cada 7 s   | 3         | **Apuntado**, cada 1,5 s |

- Todos los datos están en la lista `LEVELS` de `config.py`: para ajustar la dificultad no hay que tocar el código.
- Nueva clase `Level` (`level.py`), una `@dataclass` inmutable. `get_level(n)` crea la del nivel `n`.
- `World` recibe el nivel y de él salen el ritmo y la velocidad de los meteoritos y todo lo de las naves enemigas. La dificultad progresiva (Reto 7) sigue funcionando **dentro** de cada nivel, desde su intervalo inicial hasta su mínimo.
- **Disparo apuntado** (niveles 3 y 4): la nave apunta al jugador vivo más cercano. Se calcula el vector desde la nave hasta el jugador, se normaliza (longitud 1) y se multiplica por la velocidad del disparo. `Laser` admite ahora velocidad horizontal y gira su imagen con `math.atan2()`.
- Cada nivel tiene su fondo y su velocidad de desplazamiento.
- En la pantalla de jugadores se cambia de nivel con la tecla **L** (en el Reto 26 se sustituye por un menú). El nivel actual se ve arriba a la derecha.

### Reto 25 — Terminar un nivel aguantando 1 min 30 s

Si al menos un jugador sigue vivo cuando el reloj llega a **1:30**, el nivel está superado.

- `LEVEL_DURATION = 90_000` (milisegundos) en `config.py`.
- `World.is_completed()` devuelve `True` si `time >= LEVEL_DURATION` y no se ha perdido. Como `time` solo avanza al jugar, **la pausa no cuenta**.
- El marcador muestra `Time: 0:45 / 1:30` y una **barra de progreso** arriba a la derecha (`World.progress()` va de 0 a 1). La barra es el sprite `laserGreen03.png` girado y estirado: primero se pinta entero y casi transparente, y encima solo la parte ya superada.
- En `main.py`, `game_over` se sustituye por dos variables: `finished` (la partida ha terminado) y `completed` (ha terminado ganando).
- Nueva pantalla final `draw_end_screen()` oscurecida con el fondo `black.png` semitransparente: muestra *Level N completed!* o *Game Over*, pide el nombre y después ofrece:
  - **N**: siguiente nivel (con el mismo número de jugadores);
  - **R**: volver a empezar.
- Al superar el nivel 4 aparece *You have beaten the whole game!*

### Reto 26 — Menú inicial para seleccionar nivel

El juego arranca ahora en un menú con los cuatro niveles y el TOP 5.

1. En el **menú** se elige nivel con ↑ / ↓ (o W / S, o las teclas 1–4) y se confirma con ENTER.
2. En la **elección de jugadores** se pulsa 1 o 2 para empezar (ESC vuelve al menú).
3. Desde la **pausa** o la **pantalla final**, **M** regresa al menú.

- Nueva clase `LevelMenu` (`menu.py`): guarda el nivel seleccionado, `handle_key()` responde a las teclas (el operador `%` hace que la selección dé la vuelta) y `draw()` dibuja un botón por nivel (`buttonBlue.png`); el elegido es amarillo (`buttonYellow.png`) y una nave pequeña lo señala.
- `main.py` usa una variable `current_screen` con tres valores (`MENU`, `PLAYER_SELECTION`, `GAME`) en lugar de variables sueltas: así se ve de un vistazo en qué pantalla está cada bloque de código.
- El TOP 5 pasa de la pantalla de jugadores al menú. Desaparece la tecla L del Reto 24.

### Reto 27 — Solo se pasa al siguiente nivel si se ha superado el anterior

Al principio solo está disponible el nivel 1. Cada nivel superado desbloquea el siguiente.

- En el menú, los niveles bloqueados aparecen con un botón rojo (`buttonRed.png`), una X (`numeralX.png`), el texto en gris y la palabra *LOCKED*. Si se intenta jugar uno, sale el aviso *Complete level N to unlock level N+1* y no ocurre nada más.
- Nuevo módulo `progress.py`:
  - `load_unlocked_level()` lee `progress.txt`. Si no existe o está dañado, devuelve 1.
  - `unlock_level(n)` guarda el nuevo nivel **solo si es mayor** que el guardado, así que repetir un nivel antiguo no vuelve a bloquear los demás.
- El progreso se guarda en cuanto se supera el nivel, así que **se conserva al cerrar el juego**. `progress.txt` está en `.gitignore` porque es personal de cada equipo.
- La opción **N** (siguiente nivel) solo existe tras superar un nivel, y el menú no deja entrar en uno bloqueado: no hay otra forma de saltárselos.
- Para empezar de cero basta con borrar `progress.txt`.

## Solo recursos de `assets/`

Todas las imágenes y sonidos del juego salen de la carpeta `assets/` (paquete **Space Shooter Remastered de Kenney**, CC0); no se genera ni se dibuja ningún gráfico ni audio propio.

| Elemento                    | Archivos |
|-----------------------------|----------|
| Fondos y velo de pausa      | `Backgrounds/*.png` |
| Estrellas                   | `star1.png`, `star2.png` |
| Explosiones                 | `laserRed08/09/10.png`, `star1/2/3.png` |
| Barra de progreso           | `laserGreen03.png` |
| Botones del menú            | `buttonBlue.png`, `buttonYellow.png`, `buttonRed.png`, `numeralX.png`, `playerLife1_blue.png` |
| Escudo                      | `shield3.png` (sustituye al contorno blanco del Reto 12) |
| Sonidos                     | `sfx_laser1.ogg`, `sfx_laser2.ogg`, `sfx_zap.ogg`, `sfx_shieldDown.ogg` |
