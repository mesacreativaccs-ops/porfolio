# porfolio

Porfolio de Robert Arocha · Director de postproducción y editor de vídeo senior

Web estática de una sola página (`index.html`), en español e inglés, publicada con GitHub Pages.

## Estructura

| Ruta | Contenido |
|---|---|
| `index.html` | La página completa: HTML, CSS y el JavaScript del reproductor, los capítulos del reel, las vistas previas y el cambio de idioma |
| `assets/video/` | Vídeos comprimidos: `.mp4` (H.264, para todos los navegadores) y `.webm` (AV1, más ligero). También los subtítulos del reel, `demo-reel.es.vtt` (WebVTT) |
| `assets/preview/` | Vistas previas mudas de 4 segundos (`.mp4`, 480 px de ancho) que se reproducen al pasar el ratón por una portada |
| `assets/img/` | Portadas de cada vídeo en AVIF y JPG, en dos tamaños |
| `assets/fonts/` | Fuentes Anton y Fira Sans, con sus licencias |
| `assets/favicon.svg`, `assets/apple-touch-icon.png` | Icono de la pestaña del navegador y de la pantalla de inicio del móvil |
| `cv/index.html`, `cv/en/index.html` | Currículum en español y en inglés, en HTML listo para imprimir o guardar como PDF |
| `tools/encode.sh` | Script de ffmpeg que comprime los vídeos con los ajustes de esta web |

## Por qué carga rápido

- Los vídeos no se descargan al abrir la página: cada uno muestra una portada ligera y el reproductor solo se monta al pulsar «reproducir».
- La portada del demo reel se precarga, porque es la imagen principal de la página.
- Las portadas usan AVIF (con JPG de respaldo) y tienen ancho y alto fijos para que la página no salte al cargar.
- Las vistas previas solo se descargan si el visitante pasa el ratón por encima. No se cargan en móviles, si el sistema pide reducir el movimiento ni con el ahorro de datos activado.
- Los subtítulos del reel se piden junto con el vídeo, no al abrir la página.
- Las fuentes son locales, recortadas al alfabeto latino.

## Accesibilidad

- Todo se maneja con el teclado: los reproductores, los capítulos del reel (Tab y Enter) y el cambio de idioma.
- El demo reel tiene subtítulos en español: botón CC del reproductor → «Español».
- Los botones de reproducción describen qué vídeo abren, también en inglés.

## Subtítulos del reel

Los subtítulos están en `assets/video/demo-reel.es.vtt`, un archivo de texto WebVTT con cada frase y sus tiempos:

```
00:00:06.000 --> 00:00:08.700
11 equipos.
¡Corre, corre!
```

- Máximo dos líneas por subtítulo y unos 42 caracteres por línea.
- Si un subtítulo tapa un rótulo de la parte baja, se añade `line:10%` al final de la línea de tiempos para subirlo (así están los del Millonario).
- La pista se añade en la función `mount()` de `index.html`, solo para el vídeo `demo-reel`.
- Para probarlos en local hace falta un servidor (por ejemplo, la extensión Live Server de VS Code): Chrome no carga archivos `.vtt` si la página se abre con doble clic.

## Añadir un vídeo

1. Copia el máster en la carpeta `originales/` con el nombre que tendrá en la web y extensión `.mp4` (esa carpeta no se sube a GitHub, está en `.gitignore`).
2. Añade una línea a `JOBS` en `tools/encode.sh` con el nombre del archivo sin extensión, el filtro y los valores de calidad.
3. Ejecuta `tools/encode.sh h264` y después `tools/encode.sh av1`. Para un solo vídeo: `tools/encode.sh h264 nombre`.
4. Saca la portada en los dos tamaños y en los dos formatos, por ejemplo:
   - `ffmpeg -ss 12 -i originales/nombre.mp4 -frames:v 1 -vf scale=1280:-2 assets/img/nombre-1280.jpg`
   - `ffmpeg -ss 12 -i originales/nombre.mp4 -frames:v 1 -vf scale=640:-2 assets/img/nombre-640.jpg`
   - `ffmpeg -i assets/img/nombre-1280.jpg -c:v libsvtav1 -crf 35 -still-picture 1 assets/img/nombre-1280.avif` (y lo mismo con la de 640)
5. Si quieres vista previa al pasar el ratón: `ffmpeg -ss 30 -t 4 -i originales/nombre.mp4 -an -vf scale=480:-2 -c:v libx264 -crf 28 -pix_fmt yuv420p -movflags +faststart assets/preview/nombre.mp4` y añade el atributo `data-preview` a su `<div class="player">`.
6. Copia una de las fichas `<figure class="work">` de `index.html` y cambia el nombre, los textos, la duración y las traducciones al inglés (en el objeto de textos del script, al final de `index.html`).
7. Si creaste el `.webm`, añade el nombre a la lista `AV1` del script de `index.html`. Sube el `.webm` solo si pesa al menos un 20 % menos que el `.mp4`; si no, no compensa duplicarlo.

## Publicar

Settings → Pages → Build and deployment → Source: «Deploy from a branch» → Branch: `main`, carpeta `/ (root)`.
La web queda en https://mesacreativaccs-ops.github.io/porfolio/
