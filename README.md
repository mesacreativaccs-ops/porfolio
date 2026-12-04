# porfolio

Porfolio de Robert Arocha · Director de postproducción y editor de vídeo senior

Web estática de una sola página (`index.html`), en español e inglés, publicada con GitHub Pages.

## Estructura

| Carpeta | Contenido |
|---|---|
| `index.html` | La página completa: HTML, CSS y el JavaScript del reproductor y del cambio de idioma |
| `assets/video/` | Vídeos comprimidos: `.mp4` (H.264, para todos los navegadores) y `.webm` (AV1, más ligero) |
| `assets/img/` | Portadas de cada vídeo en AVIF y JPG, en dos tamaños |
| `assets/fonts/` | Fuentes Gillius ADF y Fira Sans, con sus licencias |
| `tools/encode.sh` | Script de ffmpeg que comprime los vídeos con los ajustes de esta web |

## Por qué carga rápido

- Los vídeos no se descargan al abrir la página: cada uno muestra una portada ligera y el vídeo solo se pide al pulsar «reproducir».
- La portada del demo reel se precarga, porque es la imagen principal de la página.
- Las portadas usan AVIF (con JPG de respaldo) y tienen ancho y alto fijos para que la página no salte al cargar.
- Las fuentes son locales, recortadas al alfabeto latino.

## Añadir un vídeo

1. Copia el máster en la carpeta `originales/` (no se sube a GitHub, está en `.gitignore`).
2. Añade una línea a `JOBS` en `tools/encode.sh` con el nombre del archivo sin extensión, el filtro y los valores de calidad.
3. Ejecuta `tools/encode.sh h264` y después `tools/encode.sh av1`.
4. Saca una portada, por ejemplo: `ffmpeg -ss 12 -i originales/nombre.mp4 -frames:v 1 assets/img/nombre-1280.jpg`.
5. Copia una de las fichas `<figure class="work">` de `index.html` y cambia el nombre, los textos y la duración.
6. Si creaste el `.webm`, añade el nombre a la lista `AV1` del script de `index.html`. Sube el `.webm` solo si pesa al menos un 20 % menos que el `.mp4`; si no, no compensa duplicarlo.

## Publicar

Settings → Pages → Build and deployment → Source: «Deploy from a branch» → Branch: `main`, carpeta `/ (root)`.
La web queda en https://mesacreativaccs-ops.github.io/porfolio/
