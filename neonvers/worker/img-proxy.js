// NEONVERS Bild-Server (Cloudflare Worker)
// Hält den Pollinations-API-Key geheim, damit er nicht in der Website steht.
// Einrichten:
//   1. Key holen: https://enter.pollinations.ai  (Secret Key, beginnt mit sk_)
//   2. Cloudflare Dashboard > Workers > Neuer Worker > diesen Code einfügen
//   3. Unter Settings > Variables: Secret POLLINATIONS_KEY = sk_...
//      und ALLOWED_ORIGIN = https://deine-domain.de
//   4. Worker-URL in index.html bei CONFIG.IMG_PROXY eintragen.
// Kosten laut Pollinations: ca. 0,002–0,004 $ pro Bild (Modell flux / zimage).
// Ungetestet gegen das echte Konto – vor dem Livegang einmal ausprobieren.

export default {
  async fetch(req, env) {
    const origin = req.headers.get('Origin') || '';
    const allow = env.ALLOWED_ORIGIN || '*';
    const cors = {
      'Access-Control-Allow-Origin': allow === '*' ? '*' : allow,
      'Access-Control-Allow-Methods': 'GET,POST,OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
    };
    if (req.method === 'OPTIONS') return new Response(null, { headers: cors });
    if (allow !== '*' && origin !== allow) return new Response('forbidden', { status: 403, headers: cors });

    const url = new URL(req.url);
    const auth = { Authorization: 'Bearer ' + env.POLLINATIONS_KEY };

    if (url.pathname === '/image') {
      const prompt = (url.searchParams.get('prompt') || '').slice(0, 900);
      const q = new URLSearchParams({
        model: env.IMG_MODEL || 'flux',
        width: url.searchParams.get('width') || '576',
        height: url.searchParams.get('height') || '1024',
        seed: url.searchParams.get('seed') || '1',
        nologo: 'true',
      });
      const r = await fetch('https://gen.pollinations.ai/image/' + encodeURIComponent(prompt) + '?' + q, { headers: auth });
      return new Response(r.body, {
        status: r.status,
        headers: { ...cors, 'Content-Type': r.headers.get('Content-Type') || 'image/jpeg', 'Cache-Control': 'public, max-age=86400' },
      });
    }

    if (url.pathname === '/text' && req.method === 'POST') {
      const body = await req.json();
      const r = await fetch('https://gen.pollinations.ai/v1/chat/completions', {
        method: 'POST',
        headers: { ...auth, 'Content-Type': 'application/json' },
        body: JSON.stringify({ model: env.TEXT_MODEL || 'openai', messages: (body.messages || []).slice(0, 4) }),
      });
      return new Response(r.body, { status: r.status, headers: { ...cors, 'Content-Type': 'application/json' } });
    }

    return new Response('not found', { status: 404, headers: cors });
  },
};
