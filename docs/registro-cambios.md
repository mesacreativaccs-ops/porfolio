# Registro de cambios del porfolio

Cada entrada indica qué cambió, qué archivos se subieron y el commit publicado justo antes, para poder volver atrás.
Los respaldos de la versión anterior están en `E:\CLAUDE APP Y LANDING\CV Y PORFOLIOS\Respaldos porfolio`.

## 2026-12-27 · Vídeo «Sigo en gratitud» en Proyectos propios e IA
- Nueva ficha vertical (9:16, 1:28): cortometraje autobiográfico creado con IA generativa, primera de los verticales; los tres verticales quedan centrados en ordenador y tableta, y en móvil el que queda solo va centrado.
- Vídeo en una sola versión MP4 H.264 (540×960, CRF 26, AAC 128k, faststart, 11 MB): el original llegó comprimido por WhatsApp, así que una versión móvil o AV1 pesaba lo mismo.
- Portada del segundo 4 (360 y 540 px, JPG y AVIF) y vista previa de 4 s.
- `tools/encode.sh`: añadido el vídeo y el modo `movil` con el que se hacen las versiones ligeras (-movil.mp4).
- Archivos: index.html, en/index.html, tools/textos-en.json, tools/encode.sh, .assetsignore, docs/registro-cambios.md, assets/video/sigo-en-gratitud.mp4, assets/preview/sigo-en-gratitud.mp4, assets/img/sigo-en-gratitud-360/540 (.jpg y .avif).
- Versión anterior publicada: commit f5b5d06. Respaldo: `2026-12-27 antes del video Sigo en gratitud.zip`.
- Publicado en los commits cf353db (archivos) y e866929 (`.assetsignore`, para que `docs` no se publique). PageSpeed después: 100 en las cuatro categorías, en móvil y en ordenador.

## 2026-12-27 · Sección «Experiencia» en la portada
- Nueva sección tras «He editado para», con su enlace en el menú: Canal TLT (2016–2021) destacado a todo el ancho, y Videoevents, MINTUR, trabajos por proyecto (2005–2015) y Venevisión, con los textos del CV. Versión en inglés con los textos del CV en inglés.
- Recomendaciones de LinkedIn de Eduardo Ortega y Omar Noguera (enero de 2025) bajo la experiencia, con enlace al perfil; sin fotos. En la cita de Omar solo se añadieron tildes y comas; en inglés van traducidas.
- Archivos: index.html, en/index.html, tools/textos-en.json, docs/registro-cambios.md.
- Versión anterior publicada: commit e866929.
- Publicado en el commit 5ad7f5e. PageSpeed después: 100 en las cuatro categorías, en móvil y en ordenador.

## 2026-12-27 · Enfoque en edición y postproducción, enlaces al CV
- Porfolio dirigido a departamentos de edición y postproducción, con la web como valor añadido: grupo «Además: webs y apps con IA», introducción en dos líneas, «Cómo trabajo» plegado y fichas web acortadas (sin quitar proyectos ni enlaces).
- Disponibilidad: «Disponible para nuevos proyectos, en Valladolid, Madrid o remoto».
- Canal TLT: equipo multidisciplinario de 10 personas, en el porfolio y en el CV (español e inglés, siguen en 2 páginas).
- Enlaces al CV: botón «CV» en la cabecera, y «Ver CV» y «Descargar CV (PDF)» bajo la disponibilidad y en Contacto. PDF generados desde el CV de la web en assets/cv/ (fechas de Venevisión corregidas: 1991–1993 y 1994–1998).
- Cabecera: el menú se oculta por debajo de 780 px; corrige un desborde horizontal que ya existía entre 641 y 700 px.
- tools/build-en.py: en /en/ los enlaces van al CV en inglés.
- Archivos: index.html, en/index.html, cv/index.html, cv/en/index.html, tools/textos-en.json, tools/build-en.py, docs/registro-cambios.md, assets/cv/CV_Robert_Arocha_ES.pdf, assets/cv/CV_Robert_Arocha_EN.pdf.
- Versión anterior publicada: commit 5ad7f5e. Respaldo: `2026-12-27 antes del enfoque en postproduccion.zip`.
- Publicado en el commit e2008cc. PageSpeed después: 100 en las cuatro categorías, en móvil y en ordenador.

## 2026-12-27 · Reel corto en la portada
- Nuevo assets/video/demo-reel-corto.mp4 (1:41, 1280×720, H.264 CRF 26, AAC 128k, 17,5 MB) montado desde el reel completo: título, The Amazing Race (0:06–0:30), Robinson (1:06,8–2:01), Cambia la Ruta (2:43–2:51), ¿Quién quiere ser millonario? (2:57–3:06) y créditos con «Editores: Robert Arocha» (3:33–3:37). Fundidos de 0,3 s, volumen igualado a −19 LUFS. Subtítulos demo-reel-corto.es.vtt sacados de los del reel completo.
- Monitor de la portada con pestañas «Reel» (1:41) y «Versión completa» (3:37), cada una con sus capítulos; se cambian con clic o con las flechas del teclado. Capítulos en 4 columnas (2 en móvil).
- Quitadas de tools/textos-en.json las claves sin uso reelCaption y reelDur.
- Errata «REEEL» corregida a «REEL» en el título animado del reel (fotograma a fotograma, conservando la animación) y en las portadas demo-reel-400/640/800/1280 (.jpg y .avif). El reel completo se volvió a codificar en 2 pasadas a 770 kbps con los mismos parámetros que el anterior (SSIM 0,992 frente al publicado; 24,2 MB). El reel corto se monta desde el reel corregido.
- Archivos: index.html, en/index.html, tools/textos-en.json, docs/registro-cambios.md, assets/video/demo-reel.mp4, assets/video/demo-reel-corto.mp4, assets/video/demo-reel-corto.es.vtt y las 8 portadas demo-reel-*.
- Versión anterior publicada: commit e2008cc. Respaldo: `2026-12-27 antes del reel corto.zip`.
- Publicado en el commit 2918c64. PageSpeed después: 100 en las cuatro categorías, en móvil y en ordenador.

## 2026-12-28 · Vídeos en el navegador interno de apps (LinkedIn)
- En la app de LinkedIn (Android) ningún vídeo se reproducía: la pantalla completa fallaba o se cerraba sola y la página pausaba el vídeo. Ahora el vídeo empieza antes de pedir la pantalla completa, un error al pedirla no detiene nada, y si el navegador la cierra en menos de 1 s el vídeo sigue sonando dentro de la página.
- Comprobado simulando 5 comportamientos de navegador (normal, rechaza, lanza error, entra y sale, sin pantalla completa): los tres tipos de vídeo suenan en todos.
- Archivos: index.html, en/index.html, docs/registro-cambios.md.
- Versión anterior publicada: commit 2918c64. Respaldo: `2026-12-28 antes del arreglo de videos en apps.zip`.
- Publicado en el commit 17f2973.

## 2026-12-28 · Ficha suelta montada en el navegador de Xiaomi
- En móvil con el navegador de Xiaomi, la ficha «Thunderbird» (última, sola y centrada) dejaba un hueco grande y el texto se montaba sobre el pie. Causa probable: ese navegador calcula las filas compartidas (subgrid) con el ancho completo. No se pudo reproducir en Chromium.
- Esa ficha calcula ahora su propia altura (`display:block;grid-row:auto`), solo hasta 800 px de ancho.
- Archivos: index.html, en/index.html, docs/registro-cambios.md.
- Versión anterior publicada: commit 17f2973. Respaldo: `2026-12-28 antes del arreglo ficha Thunderbird (17f2973).zip`.
- Pendiente: confirmar en el móvil Xiaomi.

## 2026-12-28 · Fichas de webs en vertical en móvil y tableta
- Hasta 800 px, las 5 fichas de webs muestran el teléfono entero (180 px de ancho, centrado) sin el recuadro 16:9 ni la franja de color. En ordenador no cambia.
- Archivos: index.html, en/index.html, docs/registro-cambios.md.
- Se sube junto con el arreglo anterior. Versión anterior: commit 17f2973 (mismo respaldo).
- Publicado en el commit 946a247.

## 2026-12-28 · Partitura: al reanudar tras una pausa volvía al principio
- En la tableta (Samsung Galaxy Tab S11+), al pausar la partitura y darle a Reproducir otra vez, la música y la partitura volvían al compás 1. Causa: Cloudflare servía la grabación de Grieg entera, sin peticiones por trozos (Range), y el navegador no podía saltar al punto de la pausa. Reproducido en local con un servidor sin Range (vuelve a 0:02) y corregido con uno que sí las admite (sigue en 0:09).
- Arreglo: la música de la partitura pasa por el mismo Worker que ya sirve los vídeos por trozos. No cambia nada de la página.
- Archivos: wrangler.jsonc, worker/index.js, docs/registro-cambios.md.
- El commit 4899563 subió solo este registro, preparado antes de conocer el commit 946a247, y borró sus dos entradas; quedan restauradas aquí. wrangler.jsonc y worker/index.js se suben ahora.
- Respaldo: `2026-12-28 antes del arreglo de la partitura.zip`.

## 2026-12-29 · «Remoto» pasa a «teletrabajo»
- Disponibilidad: «Disponible para nuevos proyectos, en Valladolid, Madrid o en teletrabajo». La versión inglesa no cambia («or remotely»).
- Archivos: index.html, docs/registro-cambios.md.
- Se sube junto con el arreglo de la partitura. Versión anterior publicada: commit 4899563. Respaldo: `2026-12-29 antes de teletrabajo y partitura.zip`.

## 2026-12-29 · Trayectoria: Estrenos y Estrellas
- Nueva ficha en 1998: «Estrenos y Estrellas» (1998–2002 · Magazine), magazine de espectáculos de Noticiero Venevisión con Albani Lozada, editado en Avid Media Composer. Imagen: el logo de Noticiero Venevisión que ya usaba la partitura (no se usan fotos de la presentadora sacadas de internet).
- Para no desajustar la música (72 fichas, una por compás), se quita la ficha repetida de «El Show de Joselo» de 1990 (sigue en 1988 y 1989). Los pies de foto que van por posición se corrigieron; las otras 71 fichas muestran lo mismo que antes, en español y en inglés.
- Archivos: trayectoria.html, docs/registro-cambios.md.
- Se sube junto con los dos cambios anteriores. Versión anterior publicada: commit 4899563 (mismo respaldo).
- Publicado en el commit 08ff732. Robert comprobó el 29-12-2026 que, en la tableta, la partitura sigue desde el punto de la pausa.

## 2027-01-01 · Primera historia de YouTube: «El valor no avisa»
- Nueva ficha vertical «El valor no avisa» (1:26), el primer Short del canal de YouTube de Robert (vlX2ez6Q8dQ). Se ve como las demás fichas, con portada propia (assets/img/el-valor-no-avisa-360/720, .jpg y .avif), pero el vídeo se reproduce desde YouTube, sin compresión nuestra.
- El reproductor de YouTube (youtube-nocookie.com) solo se carga al pulsar la portada: antes, la página no pide nada a YouTube (comprobado en móvil, tableta y ordenador), así que no afecta a la carga ni a Lighthouse. Al pulsar se abre a pantalla completa, si el navegador lo permite.
- Las cuatro fichas verticales ocupan ahora una fila completa en el ordenador (se quita el desplazamiento .col2) y dos filas de dos en el móvil. Alineación comprobada a 1400, 1000 y 390 px, en español y en inglés.
- Archivos: index.html, en/index.html, tools/textos-en.json, las 4 imágenes de portada, docs/registro-cambios.md.
- Versión anterior publicada: commit 08ff732. Respaldo: `2027-01-01 antes de El valor no avisa.zip`.
