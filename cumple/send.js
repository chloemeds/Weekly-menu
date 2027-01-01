// Envía el aviso de las 15:30 o las 22:30 (hora de Madrid) a las suscripciones de cumple/subs.json.
// GitHub lanza el cron con retraso variable: se lanza ~30 min antes y se espera hasta la hora exacta.
const webpush = require('web-push');
const fs = require('fs');
const SLOTS = [[15, 30], [22, 30]];
const LEAD = 75, LATE = 25; // minutos
function madridNow() {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Madrid', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false }).formatToParts(new Date()).map(x => [x.type, x.value]));
  return { y: +p.year, m: +p.month, d: +p.day, min: (+p.hour % 24) * 60 + (+p.minute) + (+p.second) / 60 };
}
(async () => {
  const force = process.env.FORCE_SLOT; // "15" o "22" para probar
  const now = madridNow();
  let slot = null, wait = 0;
  if (force) slot = SLOTS.find(s => String(s[0]) === force) || SLOTS[0];
  else for (const s of SLOTS) { const delta = s[0] * 60 + s[1] - now.min; if (delta <= LEAD && delta >= -LATE) { slot = s; wait = Math.max(0, delta); } }
  if (!slot) { console.log('Fuera de hora, no se envía.', now); return; }
  if (wait > 0) { console.log('Esperando', wait.toFixed(1), 'min'); await new Promise(r => setTimeout(r, wait * 60000)); }
  const today = Date.UTC(now.y, now.m - 1, now.d), bday = Date.UTC(2027, 2, 8);
  const left = Math.round((bday - today) / 864e5);
  if (left < 0 && !force) { console.log('Después del cumpleaños, no se envía.'); return; }
  const title = left > 0 ? `Quedan ${left} días para el 8 de marzo` : '¡Feliz cumpleaños!';
  const body = slot[0] === 15 ? '¿Cómo va el día? Marca tus hábitos de momento.' : 'Cierra el día: marca tus hábitos y pon tus dos piedras en su bote.';
  webpush.setVapidDetails('https://chloemeds.github.io/Weekly-menu/cumple/', process.env.VAPID_PUBLIC, process.env.VAPID_PRIVATE);
  let subs = [];
  try { subs = JSON.parse(fs.readFileSync(__dirname + '/subs.json', 'utf8')); } catch (e) {}
  if (!subs.length) { console.log('No hay suscripciones.'); return; }
  for (const s of subs) {
    try { const r = await webpush.sendNotification(s, JSON.stringify({ title, body, tag: 'cumple-' + slot[0] }), { TTL: 3600, urgency: 'high' }); console.log('Enviado', r.statusCode); }
    catch (e) { console.log('Error', e.statusCode, e.body); }
  }
})();
