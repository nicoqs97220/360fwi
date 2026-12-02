// À coller dans le site Wix 360fwi (Velo) : backend/http-functions.js
// URL publique : https://360fwi972.wixsite.com/360fwi/_functions/dispo
// Renvoie UNIQUEMENT les créneaux occupés (début, fin, appareils) — jamais le nom des clients.
// NON INSTALLÉ : en attente de l'accord de Nicolas.
import { ok, serverError } from 'wix-http-functions';
import { events } from 'wix-calendar.v2'; // à valider dans la doc Velo avant installation

const APPAREILS = [
  ['Big360', /big\s*360/i],
  ['Little360', /little\s*360/i],
  ['Mini-booth', /mini[\s-]*booth/i],
  ['Photobooth noir', /miroir\s*noir|photobooth\s*noir/i],
  ['Photobooth blanc', /miroir\s*blanc|photobooth\s*blanc/i]
];

export async function get_dispo() {
  const headers = { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': 'https://360fwi972.com' };
  try {
    const now = new Date();
    const fin = new Date(now.getTime() + 365 * 864e5);
    const res = await events.queryEvents({
      fromLocalDate: now.toISOString().slice(0, 19),
      toLocalDate: fin.toISOString().slice(0, 19),
      fields: ['PI_FIELDS']
    });
    const creneaux = (res.events || [])
      .filter(e => e.status === 'CONFIRMED')
      .map(e => ({
        debut: e.start.localDate,
        fin: e.end.localDate,
        appareils: APPAREILS.filter(([, re]) => re.test(e.title || '')).map(([n]) => n)
      }));
    return ok({ headers, body: { creneaux } });
  } catch (err) {
    return serverError({ headers, body: { erreur: 'indisponible' } });
  }
}
