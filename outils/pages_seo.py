# -*- coding: utf-8 -*-
"""Génère les pages dédiées (référencement Google) à partir des vrais contenus du site.
Lancer depuis la racine du dépôt :  python outils/pages_seo.py
Les prix viennent de la liste ROOMS de index.html : en cas de changement de tarif, modifier
index.html PUIS relancer ce script (les tarifs ci-dessous sont recopiés à l'identique)."""
import json, os, html

SITE = 'https://360fwi972.com/'
TEL = '+596 696 96 89 84'
WA = '596696968984'
MAIL = '360fwi972@gmail.com'

def esc(t):
    return html.escape(t, quote=True)

PAGES = [
 dict(slug='location-photobooth-martinique', room='salle-photobooth',
  title='Location photobooth Martinique (972) · photomaton, borne photo, borne selfie | 360FWI',
  desc="Location photobooth en Martinique (972) : photomaton miroir, borne photo et borne selfie, impression instantanée. Mariage, anniversaire, entreprise. Dès 175 €.",
  h1='Location de photobooth et borne photo en Martinique',
  lead="360FWI loue des photobooths (on dit aussi photomaton, photo booth, borne photo ou borne selfie) pour vos événements en Martinique, en Guadeloupe et à Saint-Martin : photobooth miroir noir, photobooth miroir blanc en arche lumineuse et Mini-booth. Écran tactile, animations personnalisées, cadre à vos couleurs, impression instantanée sur place ou photos envoyées directement sur les téléphones de vos invités.",
  service='Location de photobooth', wa="Bonjour 360FWI, je souhaite un devis pour la location d'un photobooth.",
  blocks=[
   ('Nos photobooths', [
     ('Photobooth miroir blanc', "Grand miroir lumineux en arche (magic mirror), photos de plain-pied. Le plus demandé pour les mariages."),
     ('Photobooth miroir noir', "Miroir interactif rectangulaire sur chevalet, photos de plain-pied, élégant en soirée comme en entreprise."),
     ('Mini-booth', "Boîtier noir compact avec colonne LED, photos imprimées sur place. Idéal pour les anniversaires et les espaces réduits."),
     ('Mini-booth 100 % numérique', "Aucune impression papier : vos invités récupèrent leurs photos par QR code (Wi-Fi nécessaire)."),
   ]),
  ],
  prices=[
   ('Mini-booth', 'Photos imprimées sur place.', [('100 photos · 2 h','200 €'),('200 photos · 3 h','350 €'),('400 photos · 4 à 5 h','560 €'),('500 photos · 5 à 6 h','690 €'),('600 photos · 6 à 7 h','820 €')]),
   ('Photobooth noir', 'Le miroir interactif, photos de plain-pied.', [('100 photos · 2 h','230 €'),('200 photos · 3 h','410 €'),('400 photos · 4 à 5 h','630 €'),('500 photos · 5 à 6 h','780 €'),('600 photos · 6 à 7 h','930 €')]),
   ('Photobooth blanc', 'Grand miroir lumineux, photos de plain-pied.', [('100 photos · 2 h','260 €'),('200 photos · 3 h','440 €'),('400 photos · 4 à 5 h','680 €'),('500 photos · 5 à 6 h','840 €'),('600 photos · 6 à 7 h','1 000 €')]),
   ('Mini-booth 100 % numérique', 'Fichiers numériques, QR code si Wi-Fi.', [('2 heures','175 €'),('3 heures','225 €'),('4 heures','285 €')]),
   ('Photos supplémentaires sur place', 'Même prix pour tous les photobooths.', [('25 photos','47,50 €'),('50 photos','95 €'),('100 photos','190 €')]),
  ],
  kw="photobooth, photo booth, photomaton, borne photo, borne selfie, photobooth miroir, miroir photobooth, magic mirror, location photobooth, location photomaton, location borne photo, photobooth Martinique, photobooth 972, photomaton Martinique, borne photo Martinique, borne selfie Martinique, photobooth mariage, photobooth anniversaire, photobooth baptême, photobooth communion, photobooth entreprise, photobooth séminaire, photobooth gala, photobooth EVJF, photobooth bal de promo, photobooth arbre de Noël, photobooth réveillon, photocall, photobooth pas cher, prix photobooth, tarif photobooth, photobooth Fort-de-France, photobooth Lamentin, photobooth Schoelcher, photobooth Ducos, photobooth Le Robert, photobooth Le François, photobooth Sainte-Anne, photobooth Trois-Îlets, photobooth Le Marin, photobooth Sainte-Luce, photobooth Rivière-Salée, photobooth La Trinité, photobooth Sainte-Marie, 360FWI",
  events=('Un photobooth pour chaque événement', [
     ('Photobooth mariage en Martinique', "Le photobooth miroir blanc en arche est le plus demandé pour les mariages : vos invités se prennent en photo de plain-pied et repartent avec leurs photos imprimées, dans un cadre personnalisé à votre événement."),
     ('Photobooth anniversaire, baptême, communion', "Le Mini-booth, compact, s'installe même dans les espaces réduits. Photos imprimées sur place ou récupérées par QR code avec la formule 100 % numérique."),
     ("Borne photo pour soirée d'entreprise, séminaire, gala, arbre de Noël", "Le photobooth miroir noir, élégant, avec un cadre à vos couleurs : une animation photo pour vos équipes, vos clients et vos invités."),
     ('Borne selfie pour EVJF, bal de promo, réveillon, fête de fin d\'année', "Écran tactile et animations guident vos invités : ils se prennent en photo seuls ou en groupe, sans photographe, et récupèrent leurs photos tout de suite."),
     ('Photomaton pour salon, inauguration, festival', "Sur un stand, un salon ou une inauguration, le photobooth remplace le photocall classique : chaque visiteur repart avec une photo de votre événement."),
   ]),
  prices_h2="Tarifs et prix de location d'un photobooth",
  zone=('Photobooth dans toute la Martinique (972)', "360FWI se déplace avec ses photobooths, photomatons et bornes photo dans les 34 communes de la Martinique : "),
  steps=[('Posez','Écran tactile et animations guident vos invités.'),('Flash','Photo de plain-pied, cadre personnalisé à votre événement.'),('Repartez','Impression instantanée ou envoi direct sur les téléphones.')],
  gal=[('card-blanc','Photobooth miroir blanc 360FWI pour mariage en Martinique'),('card-noir','Photobooth miroir noir 360FWI, borne selfie pour soirée et entreprise'),('card-minibooth','Mini-booth 360FWI, photomaton compact avec impression photo'),('npb-noir-st-valentin','Photobooth noir pour une soirée Saint-Valentin en Martinique'),('npb-miroir-soiree','Photobooth blanc en soirée en Martinique'),('npb-jardin','Photobooth noir en extérieur, borne photo en jardin')],
  faq=[
   ("Combien coûte la location d'un photobooth en Martinique ?", "Chez 360FWI, le Mini-booth 100 % numérique commence à 175 € (2 heures) et les forfaits avec impression commencent à 200 € (Mini-booth, 100 photos, 2 h). Le photobooth miroir blanc va de 260 € (100 photos) à 1 000 € (600 photos). Tous les prix sont affichés ci-dessus."),
   ("Existe-t-il un photobooth pas cher en Martinique ?", "Oui : le Mini-booth 100 % numérique commence à 175 € pour 2 heures, et le Mini-booth avec photos imprimées à 200 € (100 photos, 2 h)."),
   ("Les photos sont-elles imprimées sur place ?", "Oui, avec les forfaits papier les photos sont imprimées instantanément. Vous pouvez aussi choisir la formule 100 % numérique : les invités récupèrent leurs photos par QR code."),
   ("Pour quels événements ?", "Mariage, anniversaire, baptême, communion, EVJF, bal de promo, soirée privée, réveillon, soirée d'entreprise, séminaire, gala, arbre de Noël, salon, inauguration, festival ou événement public."),
   ("Que faut-il prévoir sur place ?", "Une prise électrique et un accès véhicule au plus près. Le matériel est électrique : en extérieur, un abri couvert est obligatoire."),
   ("Comment réserver ma date ?", "Vérifiez la disponibilité dans le calendrier du site, puis envoyez votre demande par WhatsApp ou e-mail. Un acompte de 50 % bloque la date et le créneau."),
   ("Intervenez-vous hors Martinique ?", "Oui, en Guadeloupe et à Saint-Martin. Les frais de déplacement sont indiqués sur le devis."),
  ]),
 dict(slug='videobooth-360-martinique', room='salle-360',
  title='Location videobooth 360 Martinique (972) · plateforme 360, spinner 360, vidéo 360 | 360FWI',
  desc="Location videobooth 360 en Martinique (972) : plateforme 360 Big360 et Little360, vidéos au ralenti par QR code. Mariage, anniversaire, entreprise. Dès 200 €.",
  h1='Location de videobooth 360 en Martinique',
  lead="Vos invités montent sur la plateforme, le bras motorisé tourne autour d'eux et filme au ralenti : en quelques secondes, leur vidéo 360 est prête, avec musique et habillage, à partager par QR code. 360FWI installe et anime ses plateformes vidéo 360 (on dit aussi video booth, spinner 360, booth 360, 360 booth ou photobooth 360) en Martinique, en Guadeloupe et à Saint-Martin. Livraison, installation et animation incluses.",
  service='Location de videobooth 360', wa="Bonjour 360FWI, je souhaite un devis pour la location d'un videobooth 360.",
  blocks=[
   ('Nos plateformes 360', [
     ('Big360', "Plateforme de 1,15 m de diamètre, 5 à 6 personnes. Bras motorisé, vidéo d'environ 15 secondes, partage par QR code."),
     ('Little360', "Plateforme de 80 cm de diamètre, 2 personnes maximum. Idéale pour les espaces plus intimes."),
   ]),
  ],
  prices=[
   ('Big360', 'Ø 1,15 m · 5 à 6 personnes.', [('1 h · 30 à 40 vidéos','200 €'),('2 h · 60 à 70 vidéos','350 €'),('3 h · 90 à 120 vidéos','500 €')]),
   ('Little360', 'Ø 80 cm · 2 personnes maximum.', [('1 h · 30 à 40 vidéos','200 €'),('2 h · 60 à 70 vidéos','300 €'),('3 h · 90 à 120 vidéos','450 €')]),
  ],
  kw="videobooth, video booth, videobooth 360, video booth 360, vidéo 360, plateforme 360, plateforme vidéo 360, spinner 360, booth 360, 360 booth, photobooth 360, slow motion, ralenti, location videobooth, location plateforme 360, location spinner 360, videobooth Martinique, videobooth 972, plateforme 360 Martinique, vidéo 360 Martinique, videobooth mariage, videobooth anniversaire, videobooth baptême, videobooth entreprise, videobooth séminaire, videobooth gala, videobooth EVJF, videobooth bal de promo, videobooth réveillon, videobooth pas cher, prix videobooth 360, tarif videobooth, videobooth Fort-de-France, videobooth Lamentin, videobooth Schoelcher, videobooth Ducos, videobooth Le Robert, videobooth Le François, videobooth Sainte-Anne, videobooth Trois-Îlets, videobooth Le Marin, videobooth La Trinité, 360FWI",
  events=('Un videobooth 360 pour chaque événement', [
     ('Videobooth 360 mariage en Martinique', "Vos invités montent à deux ou en groupe sur la Big360 et repartent avec leur vidéo 360 au ralenti, avec musique et habillage, à partager tout de suite."),
     ('Plateforme 360 anniversaire, baptême, communion', "La Little360 (80 cm) s'installe dans les espaces plus intimes, la Big360 (1,15 m) accueille jusqu'à 5 à 6 personnes."),
     ("Spinner 360 pour soirée d'entreprise, séminaire, gala, salon", "Une vidéo 360 prête en quelques secondes et partagée par QR code : vos équipes, vos clients et vos invités la publient aussitôt."),
     ('Vidéo 360 pour EVJF, bal de promo, réveillon, fête de fin d\'année, inauguration', "Rotation à 360° autour du groupe, effet ralenti (slow motion) et vidéo d'environ 15 secondes, prête en quelques secondes."),
   ]),
  prices_h2="Tarifs et prix de location d'un videobooth 360",
  zone=('Videobooth 360 dans toute la Martinique (972)', "360FWI installe et anime ses plateformes 360 et videobooths dans les 34 communes de la Martinique : "),
  steps=[('Montez','Vos invités montent sur la plateforme, seuls ou en groupe.'),('Ça tourne','Le bras motorisé fait le tour à 360° et filme au ralenti.'),('Récupérez','Les vidéos 360 sont prêtes en quelques secondes, avec musique et habillage.'),('Partagez','Un QR code et vos invités les postent tout de suite.')],
  gal=[('n360-piscine','Plateforme vidéo 360 (spinner 360) au bord de la piscine en Martinique'),('raid-alizes-360','Videobooth 360 au Raid des Alizés 2026'),('n360-terrasse','Plateforme 360 en terrasse en Martinique'),('cap3_01','Videobooth 360 au Bacchafestival, stand Karibea'),('n360-enfant','Videobooth 360 pour un anniversaire en Martinique'),('soiree-360','Video booth 360 en soirée, vidéo au ralenti')],
  faq=[
   ("Combien coûte la location d'un videobooth 360 en Martinique ?", "La Big360 et la Little360 commencent à 200 € l'heure (30 à 40 vidéos). Comptez 350 € pour 2 heures et 500 € pour 3 heures avec la Big360, 300 € et 450 € avec la Little360."),
   ("Existe-t-il un videobooth 360 pas cher en Martinique ?", "La Big360 et la Little360 commencent à 200 € pour 1 heure (30 à 40 vidéos), livraison, installation et animation incluses."),
   ("Combien de personnes peuvent monter sur la plateforme ?", "Jusqu'à 5 à 6 personnes sur la Big360 (1,15 m de diamètre), 2 personnes sur la Little360 (80 cm)."),
   ("Comment les invités récupèrent-ils leur vidéo ?", "La vidéo d'environ 15 secondes est prête en quelques secondes, au ralenti, avec musique et habillage, et se récupère par QR code."),
   ("L'animation est-elle incluse ?", "Oui : livraison, installation et animation sont incluses."),
   ("Que faut-il prévoir sur place ?", "Une prise électrique et un accès véhicule au plus près (environ 200 kg de matériel). En extérieur, un abri couvert est obligatoire."),
   ("Intervenez-vous en Guadeloupe et à Saint-Martin ?", "Oui. Les frais de déplacement hors Martinique sont indiqués sur le devis."),
  ]),
 dict(slug='video-ia-martinique', room='salle-ia',
  title='Vidéo IA en Martinique · publicités, clips et images IA dès 90 €/min | 360FWI',
  desc="Vidéos IA en Martinique : publicités, clips, personnages et images IA pour entreprises et marques, par un vidéaste. Plus de 100 000 vues. Dès 90 €/min.",
  h1='Création de vidéos IA en Martinique',
  lead="Publicités, films courts, personnages, clips, images : 360FWI imagine et produit vos vidéos IA en Martinique, avec un vrai regard de vidéaste. Écriture, génération, montage, son et finitions sont faits par notre studio. Plusieurs de nos créations ont dépassé les 100 000 vues. Nous travaillons pour les entreprises et les marques en Martinique, en Guadeloupe et partout dans le monde.",
  service='Création de vidéos IA', wa="Bonjour 360FWI, je souhaite un devis pour une vidéo IA.",
  blocks=[],
  prices=[
   ('Projet simple', 'Image IA, vidéo IA ou montage pour les réseaux sociaux.', [('Par minute','dès 90 €')]),
   ('Projet intermédiaire', 'Personnages, plusieurs scènes, script, voix off.', [('Par minute','150 à 250 €')]),
   ('Projet avancé', 'Publicité ou clip ambitieux, rendu cinéma.', [('Par minute','250 à 500 € et plus')]),
   ('Images IA et projets spécifiques', 'Visuels, affiches, personnages, créations sur mesure.', [('Tarif','sur devis')]),
  ],
  steps=[('Votre idée','Vous nous expliquez votre projet, votre message, votre public.'),('La création','Écriture, personnages, images et vidéos générées par IA.'),('Le rendu','Montage, son et finitions de vidéaste professionnel.')],
  gal=[('tesla','Vidéo IA Tesla Roadster réalisée par 360FWI'),('nia-lamborghini','Vidéo IA : du jouet à la voiture'),('nia-saga','Publicité IA pour SAGA Caraïbes'),('nia-shooting','Shooting mode créé par IA'),('cap2_21','Villa créée en vidéo IA'),('cap1_02','Personnage créé par IA')],
  faq=[
   ("Combien coûte une vidéo IA ?", "Un projet simple commence à 90 € la minute. Un projet intermédiaire (personnages, plusieurs scènes, script, voix off) coûte 150 à 250 € la minute, un projet avancé 250 à 500 € la minute et plus."),
   ("Les corrections sont-elles comprises ?", "Une série de corrections est incluse, regroupée et transmise en une seule fois, sans changer le concept validé."),
   ("Comment se passe le paiement ?", "Acompte de 50 % à la signature du devis, solde à la livraison."),
   ("Travaillez-vous à distance ?", "Oui : la production IA se fait partout dans le monde, en Martinique, en Guadeloupe et ailleurs."),
  ]),
 dict(slug='creation-site-web-martinique', room='salle-web',
  title='Création de site web en Martinique dès 490 € · site vitrine, réservations | 360FWI',
  desc="Création de site internet en Martinique : page unique dès 490 €, site vitrine dès 990 €, réservations. Rapide sur téléphone, référencé sur Google, à votre nom.",
  h1='Création de sites internet en Martinique',
  lead="360FWI crée des sites internet rapides, beaux sur téléphone et référencés sur Google, sans abonnement de plateforme : vous payez votre site, puis seulement votre nom de domaine. Le site, le domaine et les accès restent à votre nom. Nous travaillons en Martinique et à distance, et nous développons aussi des logiciels sur mesure et des assistants IA pour les entreprises.",
  service='Création de site web', wa="Bonjour 360FWI, je souhaite un devis pour la création d'un site web.",
  blocks=[],
  prices=[
   ('Page unique', "Votre carte de visite en ligne : présentation, services, contact WhatsApp et e-mail, plan d'accès, référencement de base.", [('Création','dès 490 €')]),
   ('Site vitrine', '3 à 6 pages, formulaire de devis, référencement Google, fiche Google Business, mentions légales.', [('Création','dès 990 €')]),
   ('Vitrine premium', 'Design sur mesure, photos et vidéo de présentation tournées par nos soins, deux langues, agenda de disponibilités.', [('Création','dès 2 000 €')]),
   ('Site avec catalogue ou réservations', 'Produits, menu, biens ou prestations, avec un espace pour modifier vous-même vos contenus.', [('Création','dès 2 500 €')]),
   ('Boutique en ligne', 'Montée sur une plateforme de paiement spécialisée, pour des paiements sûrs.', [('Création','sur devis')]),
   ('Entretien du site', 'Sauvegardes, nom de domaine, vérifications et vos petites modifications chaque mois.', [('Essentiel','29 € / mois'),('Pro','dès 79 € / mois'),('Sans abonnement','50 € / heure')]),
  ],
  steps=[('On échange','Votre activité, vos clients, ce que le site doit leur faire faire.'),('La maquette','Une première version en ligne en quelques jours, que vous commentez.'),('Les finitions','Textes, photos, vidéo, référencement Google, mentions légales.'),('En ligne','Votre site à votre nom, et nous restons là pour le faire vivre.')],
  gal=[('web-360fwi','Site 360fwi972.com réalisé par 360FWI'),('web-360fwi-mobile','Version téléphone du site 360fwi972.com')],
  faq=[
   ("Combien coûte un site internet en Martinique ?", "Une page unique commence à 490 €, un site vitrine de 3 à 6 pages à 990 €, une vitrine premium à 2 000 € et un site avec catalogue ou réservations à 2 500 €."),
   ("Faut-il payer un abonnement ?", "Non, pas d'abonnement de plateforme : vous payez votre site puis seulement votre nom de domaine. L'entretien mensuel est optionnel (dès 29 € / mois)."),
   ("À qui appartient le site ?", "Le site, le nom de domaine et les accès restent à votre nom."),
   ("Le premier échange est-il payant ?", "Non : le premier échange et le devis sont gratuits."),
  ]),
]

CSS = """:root{color-scheme:dark;--bg:#04060c;--bg2:#0a1020;--ink:#f4f6fb;--mut:#9aa6c4;--blue:#2a74d6;--yel:#f6d000;--line:rgba(120,160,255,.18)}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif}
a{color:var(--yel)}img,video{max-width:100%;display:block}
header{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 20px;border-bottom:1px solid var(--line);position:sticky;top:0;background:rgba(4,6,12,.92);backdrop-filter:blur(8px);z-index:5}
header a.logo{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font:700 18px Unbounded,sans-serif}header img{width:38px;height:38px}
.hb{display:flex;gap:8px;flex-wrap:wrap}.btn{display:inline-block;padding:10px 16px;border-radius:999px;background:var(--yel);color:#0a0a0a;font-weight:700;text-decoration:none}.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--line)}.btn.wa{background:#25d366;color:#04140a}
main{max-width:1100px;margin:0 auto;padding:28px 20px 40px}nav.fil{font-size:14px;color:var(--mut)}nav.fil a{color:var(--mut)}
h1{font:700 clamp(28px,5vw,46px)/1.15 Unbounded,sans-serif;margin:14px 0 16px}h2{font:700 clamp(21px,3vw,28px)/1.25 Unbounded,sans-serif;margin:44px 0 16px}h3{margin:0 0 6px;font-size:18px}
.lead{font-size:18px;color:#dfe5f5;max-width:820px}.cta{display:flex;gap:10px;flex-wrap:wrap;margin:22px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}.card{background:var(--bg2);border:1px solid var(--line);border-radius:16px;padding:18px}.card p{margin:0;color:var(--mut)}
table{width:100%;border-collapse:collapse;margin-top:10px}td{padding:7px 0;border-top:1px solid var(--line)}td:last-child{text-align:right;font-weight:700;color:var(--yel);white-space:nowrap}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;padding:0;list-style:none}.steps li{background:var(--bg2);border:1px solid var(--line);border-radius:16px;padding:18px}.steps li b{display:block;font-family:Unbounded,sans-serif;color:var(--yel);margin-bottom:4px}
.gal{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}.gal figure{margin:0;background:var(--bg2);border-radius:14px;overflow:hidden;border:1px solid var(--line)}.gal img{width:100%;aspect-ratio:4/5;object-fit:cover}.gal figcaption{padding:8px 12px;font-size:14px;color:var(--mut)}
details{background:var(--bg2);border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin-bottom:10px}summary{cursor:pointer;font-weight:600}details p{color:#dfe5f5;margin:10px 0 0}
.autres{display:flex;gap:10px;flex-wrap:wrap}.autres a{padding:10px 14px;border:1px solid var(--line);border-radius:12px;color:var(--ink);text-decoration:none}
footer{border-top:1px solid var(--line);padding:24px 20px;color:var(--mut);font-size:14px;text-align:center}footer a{color:var(--mut)}
@media(max-width:640px){header{padding:10px 14px}header .btn.ghost{display:none}header .btn{padding:8px 14px}header a.logo{font-size:16px}header img{width:32px;height:32px}}"""

LB_ID = SITE + '#entreprise'

COMMUNES = ["Fort-de-France", "Le Lamentin", "Schœlcher", "Saint-Joseph", "Le Robert", "Le François", "Ducos",
 "Rivière-Salée", "Sainte-Luce", "Le Marin", "Sainte-Anne", "Le Vauclin", "Rivière-Pilote", "Saint-Esprit",
 "Les Trois-Îlets", "Les Anses-d'Arlet", "Le Diamant", "La Trinité", "Sainte-Marie", "Le Marigot", "Le Lorrain",
 "Basse-Pointe", "Macouba", "Grand'Rivière", "L'Ajoupa-Bouillon", "Le Gros-Morne", "Le Morne-Rouge", "Saint-Pierre",
 "Le Prêcheur", "Le Carbet", "Bellefontaine", "Case-Pilote", "Le Morne-Vert", "Fonds-Saint-Denis"]
assert len(COMMUNES) == 34 and len(set(COMMUNES)) == 34

def page(p):
    url = SITE + p['slug'] + '/'
    wa = 'https://wa.me/' + WA + '?text=' + __import__('urllib.parse').parse.quote(p['wa'])
    offers = []
    for name, d, rows in p['prices']:
        for lab, price in rows:
            digits = ''.join(c for c in price.split('à')[0] if c.isdigit() or c == ',')
            o = {'@type': 'Offer', 'name': name + ' · ' + lab, 'priceCurrency': 'EUR'}
            if digits and 'devis' not in price:
                o['price'] = digits.replace(',', '.')
            offers.append(o)
    ld = [
     {'@context': 'https://schema.org', '@type': 'Service', 'name': p['service'] + ' en Martinique', 'serviceType': p['service'],
      'url': url, 'description': p['desc'], 'areaServed': 'Martinique',
      'provider': {'@type': 'LocalBusiness', '@id': LB_ID, 'name': '360°FWI', 'alternateName': '360FWI', 'url': SITE, 'telephone': '+596696968984',
                   'image': SITE + 'media/logo-3d.jpg',
                   'address': {'@type': 'PostalAddress', 'streetAddress': "35 Lotissement L'Autre Bord", 'addressLocality': 'La Trinité', 'postalCode': '97220', 'addressRegion': 'Martinique', 'addressCountry': 'MQ'}},
      'offers': offers},
     {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
       {'@type': 'ListItem', 'position': 1, 'name': '360FWI', 'item': SITE},
       {'@type': 'ListItem', 'position': 2, 'name': p['h1'], 'item': url}]},
     {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
       {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]},
    ]
    o = []
    w = o.append
    w('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">')
    w('<title>%s</title>' % esc(p['title']))
    w('<meta name="description" content="%s">' % esc(p['desc']))
    if p.get('kw'):
        w('<meta name="keywords" content="%s">' % esc(p['kw']))
    w('<link rel="canonical" href="%s">' % url)
    w('<link rel="icon" href="../favicon.png">')
    w('<meta property="og:title" content="%s">' % esc(p['h1'] + ' · 360FWI'))
    w('<meta property="og:description" content="%s">' % esc(p['desc']))
    w('<meta property="og:image" content="%smedia/%s.jpg">' % (SITE, p['gal'][0][0]))
    w('<meta name="twitter:card" content="summary_large_image">')
    w('<meta property="og:url" content="%s">\n<meta property="og:type" content="website">\n<meta property="og:locale" content="fr_FR">' % url)
    w('<meta name="theme-color" content="#04060c">')
    for x in ld:
        w('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False, separators=(',', ':')))
    w('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">')
    w('<style>%s</style>\n</head>\n<body>' % CSS)
    w('<header><a class="logo" href="../"><img src="../media/logo.png" alt="Logo 360FWI" width="38" height="38">360FWI</a>'
      '<div class="hb"><a class="btn ghost" href="tel:+596696968984">%s</a><a class="btn wa" href="%s">WhatsApp</a></div></header>' % (TEL, esc(wa)))
    w('<main>')
    w('<nav class="fil" aria-label="Fil d\'Ariane"><a href="../">360FWI</a> › %s</nav>' % esc(p['h1']))
    w('<h1>%s</h1>' % esc(p['h1']))
    w('<p class="lead">%s</p>' % esc(p['lead']))
    w('<div class="cta"><a class="btn" href="../#studio">Voir les disponibilités et demander un devis</a><a class="btn wa" href="%s">Devis sur WhatsApp</a><a class="btn ghost" href="../#%s">Voir les vidéos</a></div>' % (esc(wa), p['room']))
    for title, items in p['blocks']:
        w('<h2>%s</h2>\n<div class="grid">' % esc(title))
        for h, t in items:
            w('<div class="card"><h3>%s</h3><p>%s</p></div>' % (esc(h), esc(t)))
        w('</div>')
    if p.get('events'):
        et, items = p['events']
        w('<h2>%s</h2>\n<div class="grid">' % esc(et))
        for h, t in items:
            w('<div class="card"><h3>%s</h3><p>%s</p></div>' % (esc(h), esc(t)))
        w('</div>')
    w('<h2>%s</h2>\n<div class="grid">' % esc(p.get('prices_h2') or 'Tarifs ' + p['service'].lower()))
    for name, d, rows in p['prices']:
        w('<div class="card"><h3>%s</h3><p>%s</p><table>' % (esc(name), esc(d)))
        for lab, price in rows:
            w('<tr><td>%s</td><td>%s</td></tr>' % (esc(lab), esc(price)))
        w('</table></div>')
    w('</div>')
    w('<h2>Comment ça se passe</h2>\n<ol class="steps">')
    for h, t in p['steps']:
        w('<li><b>%s</b>%s</li>' % (esc(h), esc(t)))
    w('</ol>')
    w('<h2>Nos réalisations</h2>\n<div class="gal">')
    for src, alt in p['gal']:
        w('<figure><img src="../media/%s.jpg" alt="%s" loading="lazy" width="480" height="600"><figcaption>%s</figcaption></figure>' % (src, esc(alt), esc(alt)))
    w('</div>')
    if p.get('zone'):
        zt, zp = p['zone']
        w('<h2>%s</h2>\n<p>%s%s. Nous sommes basés à La Trinité.</p>' % (esc(zt), esc(zp), esc(', '.join(COMMUNES))))
    w('<h2>Questions fréquentes</h2>')
    for q, a in p['faq']:
        w('<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)))
    w('<h2>Réservez ou demandez votre devis</h2>')
    w('<p>Téléphone et WhatsApp : <a href="tel:+596696968984"><b>%s</b></a> · E-mail : <a href="mailto:%s"><b>%s</b></a> · Fermé le lundi · Acompte de 50 %% pour bloquer la date.</p>' % (TEL, MAIL, MAIL))
    w('<div class="cta"><a class="btn" href="../#studio">Calendrier des disponibilités et devis</a><a class="btn wa" href="%s">Écrire sur WhatsApp</a></div>' % esc(wa))
    w('<h2>Nos autres prestations</h2>\n<div class="autres">')
    for q in PAGES:
        if q['slug'] != p['slug']:
            w('<a href="../%s/">%s</a>' % (q['slug'], esc(q['h1'])))
    w('<a href="../">Toutes les prestations 360FWI</a></div>')
    w('</main>')
    w('<footer>360°FWI · 35 Lotissement L\'Autre Bord, 97220 La Trinité, Martinique · %s · <a href="../mentions-legales.html">Mentions légales</a> · <a href="../conditions-generales.html">Conditions générales</a></footer>' % TEL)
    w('</body>\n</html>\n')
    os.makedirs(p['slug'], exist_ok=True)
    open(os.path.join(p['slug'], 'index.html'), 'w', encoding='utf-8').write('\n'.join(o))
    return url

if __name__ == '__main__':
    for p in PAGES:
        print(page(p))
