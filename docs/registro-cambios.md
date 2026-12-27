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
