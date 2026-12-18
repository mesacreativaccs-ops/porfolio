/*
 * Porfolio: entrega los vídeos por trozos (peticiones Range, respuesta 206).
 * Los archivos estáticos de Workers devuelven siempre el archivo entero (200),
 * y en el móvil eso hace que el vídeo tarde, no se pueda avanzar o se corte
 * con «network error». Este Worker solo se ejecuta para /assets/video/*;
 * el resto de la web se sirve directamente, sin pasar por aquí.
 */
export default {
  async fetch(request, env) {
    const res = await env.ASSETS.fetch(request);
    if (res.status !== 200) return res; // 206, 304, 404...: tal cual

    const headers = new Headers(res.headers);
    headers.set("Accept-Ranges", "bytes");
    const rangeHeader = request.headers.get("Range");
    // Diagnóstico visible en la respuesta (no contiene datos privados).
    headers.set("X-Porfolio-Range", rangeHeader ? "recibido" : "no-recibido");

    let size = Number(res.headers.get("Content-Length"));
    let buffer = null;
    if (rangeHeader && !(size > 0)) {
      // Cloudflare no siempre indica el tamaño: se lee el archivo (máx. 25 MB) para conocerlo.
      buffer = await res.arrayBuffer();
      size = buffer.byteLength;
      headers.set("X-Porfolio-Size", "leido");
    } else {
      headers.set("X-Porfolio-Size", size > 0 ? "cabecera" : "desconocido");
    }

    const range = parseRange(rangeHeader, size);
    if (!range) {
      if (buffer) return new Response(request.method === "HEAD" ? null : buffer, { status: 200, headers });
      return new Response(request.method === "HEAD" ? null : res.body, { status: 200, headers });
    }

    if (range === "invalid") {
      if (!buffer && res.body) res.body.cancel();
      headers.delete("Content-Length");
      headers.set("Content-Range", `bytes */${size}`);
      return new Response(null, { status: 416, headers });
    }

    const [start, end] = range;
    const length = end - start + 1;
    headers.set("Content-Range", `bytes ${start}-${end}/${size}`);
    headers.set("Content-Length", String(length));
    if (request.method === "HEAD") {
      if (!buffer && res.body) res.body.cancel();
      return new Response(null, { status: 206, headers });
    }
    if (buffer) return new Response(buffer.slice(start, end + 1), { status: 206, headers });

    let body = slice(res.body, start, end + 1);
    if (typeof FixedLengthStream === "function") {
      const fixed = new FixedLengthStream(length);
      body.pipeTo(fixed.writable).catch(() => {});
      body = fixed.readable;
    }
    return new Response(body, { status: 206, headers });
  },
};

/* «bytes=a-b», «bytes=a-» o «bytes=-n». Varios rangos o formatos raros: se ignora y se manda entero. */
export function parseRange(value, size) {
  if (!value || !Number.isFinite(size) || size <= 0) return null;
  const m = /^bytes=(\d*)-(\d*)$/.exec(value.trim());
  if (!m || (m[1] === "" && m[2] === "")) return null;
  let start, end;
  if (m[1] === "") {
    start = Math.max(0, size - Number(m[2]));
    end = size - 1;
  } else {
    start = Number(m[1]);
    end = m[2] === "" ? size - 1 : Math.min(Number(m[2]), size - 1);
  }
  if (start >= size || start > end) return "invalid";
  return [start, end];
}

/* Recorta un flujo de bytes a [from, to) sin cargar el archivo en memoria. */
export function slice(stream, from, to) {
  const reader = stream.getReader();
  let pos = 0;
  return new ReadableStream({
    async pull(controller) {
      for (;;) {
        const { done, value } = await reader.read();
        if (done) { controller.close(); return; }
        const a = pos, b = pos + value.byteLength;
        pos = b;
        if (b <= from) continue;
        controller.enqueue(value.subarray(Math.max(0, from - a), Math.min(value.byteLength, to - a)));
        if (b >= to) { reader.cancel().catch(() => {}); controller.close(); }
        return;
      }
    },
    cancel() { return reader.cancel(); },
  });
}
