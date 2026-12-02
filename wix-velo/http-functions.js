// Fichier à créer dans le site Wix « 360fwi » : Backend > http-functions.js
// Paquets à ajouter (gestionnaire de paquets Velo) : @wix/calendar et @wix/essentials
// Adresse publique après publication : https://360fwi972.wixsite.com/360fwi/_functions/dispo
// Renvoie UNIQUEMENT les créneaux occupés (début, fin, appareils) — jamais le nom des clients.
import { ok, serverError } from 'wix-http-functions';
import { events } from '@wix/calendar';
import { auth } from '@wix/essentials';

const APPAREILS = [
  ['Big360', /big\s*360/i],
  ['Little360', /little\s*360/i],
  ['Mini-booth', /mini[\s-]*booth/i],
  ['Photobooth noir', /(miroir|photobooth)\s*noir/i],
  ['Photobooth blanc', /(miroir|photobooth)\s*blanc/i]
];

const queryEvents = auth.elevate(events.queryEvents);

export async function get_dispo(request) {
  const headers = {
    'Content-Type': 'application/json',
    'Access-Control-Allow-Origin': '*',
    'Cache-Control': 'max-age=60'
  };
  try {
    const debut = new Date();
    const fin = new Date(debut.getTime() + 400 * 86400000);
    const creneaux = [];
    let cursor;
    for (let i = 0; i < 10; i++) {
      const query = cursor ? { cursorPaging: { limit: 100, cursor } } : { cursorPaging: { limit: 100 } };
      const options = cursor ? {} : {
        fromLocalDate: debut.toISOString().slice(0, 19),
        toLocalDate: fin.toISOString().slice(0, 19),
        fields: ['PI_FIELDS']
      };
      const res = await queryEvents(query, options);
      (res.events || []).forEach(e => {
        if (e.status && e.status !== 'CONFIRMED') return;
        creneaux.push({
          debut: e.start.localDate,
          fin: e.end.localDate,
          appareils: APPAREILS.filter(([, re]) => re.test(e.title || '')).map(([n]) => n)
        });
      });
      const next = res.pagingMetadata && res.pagingMetadata.cursors && res.pagingMetadata.cursors.next;
      if (!res.pagingMetadata || !res.pagingMetadata.hasNext || !next) break;
      cursor = next;
    }
    return ok({ headers, body: { maj: new Date().toISOString(), creneaux } });
  } catch (err) {
    return serverError({ headers, body: { erreur: 'indisponible' } });
  }
}
