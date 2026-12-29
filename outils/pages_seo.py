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
 dict(slug='location-photobooth-martinique', menu='Photobooth', room='salle-photobooth',
  title='Location Photobooth Martinique | Dès 175 € | 360FWI',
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
     ('Borne selfie pour EVJF, bal de promo, réveillon, soirée de fin d\'année', "Écran tactile et animations guident vos invités : ils se prennent en photo seuls ou en groupe, sans photographe, et récupèrent leurs photos tout de suite."),
     ('Photomaton pour salon, inauguration, festival', "Sur un stand, un salon ou une inauguration, le photobooth remplace le photocall classique : chaque visiteur repart avec une photo de votre événement."),
   ]),
  guide=[
   ('Quel photobooth choisir ?', [
     "Le Mini-booth est un photobooth compact, mobile et peu encombrant : il s'installe même à l'étage, par escalier ou ascenseur. Seul ou en groupe, de la prise de vue à l'impression, moins de 3 minutes suffisent.",
     "Le photobooth miroir noir est le compromis entre compacité et présence visuelle : un véritable miroir au design noir moderne, pour les photos individuelles ou de groupe, avec impression sur place.",
     "Le photobooth miroir blanc est un grand miroir de plain-pied d'environ 1,60 m, au design classe et raffiné. Il s'installe uniquement en rez-de-chaussée ou avec un accès de plain-pied.",
     "La formule 100 % numérique existe uniquement avec le Mini-booth noir : aucune impression papier, les photos sont remises en fichiers numériques. Le lien d'accès est transmis à la fin de la prestation, et si une connexion Wi-Fi est disponible, chaque invité récupère sa photo par QR code."]),
   ('Combien de photos prévoir ?', [
     "Les forfaits avec impression vont de 100 photos (2 heures) à 600 photos (6 à 7 heures). Besoin de plus pendant l'événement ? Ajoutez un pack de 25, 50 ou 100 photos à tout moment, au même prix pour tous les photobooths : 47,50 €, 95 € ou 190 €.",
     "Astuce : si vous attendez beaucoup d'invités, le forfait supérieur revient moins cher que l'ajout de packs."]),
  ],
  videos=[('npb-noir-st-valentin','Photobooth noir pour une soirée Saint-Valentin'),('npb-noir-invites','Photobooth noir : les invités posent'),('npb-noir-soiree','Photobooth noir en soirée'),('npb-blanc-minibooth','Photobooth blanc'),('npb-miroir-soiree','Photobooth miroir blanc en soirée'),('npb-jardin','Photobooth noir en extérieur')],
  videos_h2='Vidéos de nos photobooths en Martinique',
  prices_h2="Tarifs et prix de location d'un photobooth",
  zone=('Photobooth dans toute la Martinique (972)', "360FWI se déplace avec ses photobooths, photomatons et bornes photo dans les 34 communes de la Martinique : "),
  steps=[('Posez','Écran tactile et animations guident vos invités.'),('Flash','Photo de plain-pied, cadre personnalisé à votre événement.'),('Repartez','Impression instantanée ou envoi direct sur les téléphones.')],
  gal=[('card-blanc','Photobooth miroir blanc 360FWI pour mariage en Martinique'),('card-noir','Photobooth miroir noir 360FWI, borne selfie pour soirée et entreprise'),('card-minibooth','Mini-booth 360FWI, photomaton compact avec impression photo'),('npb-noir-st-valentin','Photobooth noir pour une soirée Saint-Valentin en Martinique'),('npb-miroir-soiree','Photobooth blanc en soirée en Martinique'),('npb-jardin','Photobooth noir en extérieur, borne photo en jardin'),('npb-noir-invites','Invités devant le photobooth miroir noir en Martinique'),('npb-noir-soiree','Borne photo miroir noir pendant une soirée'),('npb-blanc-minibooth','Photobooth blanc et Mini-booth 360FWI')],
  faq=[
   ("Combien coûte la location d'un photobooth en Martinique ?", "Chez 360FWI, le Mini-booth 100 % numérique commence à 175 € (2 heures) et les forfaits avec impression commencent à 200 € (Mini-booth, 100 photos, 2 h). Le photobooth miroir blanc va de 260 € (100 photos) à 1 000 € (600 photos). Tous les prix sont affichés ci-dessus."),
   ("Existe-t-il un photobooth pas cher en Martinique ?", "Oui : le Mini-booth 100 % numérique commence à 175 € pour 2 heures, et le Mini-booth avec photos imprimées à 200 € (100 photos, 2 h)."),
   ("Les photos sont-elles imprimées sur place ?", "Oui, avec les forfaits papier les photos sont imprimées instantanément. Vous pouvez aussi choisir la formule 100 % numérique : les invités récupèrent leurs photos par QR code."),
   ("Pour quels événements ?", "Mariage, anniversaire, baptême, communion, EVJF, bal de promo, soirée privée, réveillon, soirée d'entreprise, séminaire, gala, arbre de Noël, salon, inauguration, festival ou événement public."),
   ("Que faut-il prévoir sur place ?", "Une prise électrique et un accès véhicule au plus près. Le matériel est électrique : en extérieur, un abri couvert est obligatoire."),
   ("Comment réserver ma date ?", "Vérifiez la disponibilité dans le calendrier du site, puis envoyez votre demande par WhatsApp ou e-mail. Un acompte de 50 % bloque la date et le créneau."),
   ("Intervenez-vous hors Martinique ?", "Oui, en Guadeloupe et à Saint-Martin. Les frais de déplacement sont indiqués sur le devis."),
  ]),
 dict(slug='videobooth-360-martinique', menu='Videobooth 360', room='salle-360',
  title='Location Vidéobooth 360 Martinique | 360FWI',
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
     ('Vidéo 360 pour EVJF, bal de promo, réveillon, soirée de fin d\'année, inauguration', "Rotation à 360° autour du groupe, effet ralenti (slow motion) et vidéo d'environ 15 secondes, prête en quelques secondes."),
   ]),
  guide=[
   ('Big360 ou Little360 : laquelle choisir ?', [
     "La Big360 est une plateforme de 1,15 m de diamètre pour 5 à 6 personnes : idéale pour les groupes, les mariages et les grandes soirées.",
     "La Little360, de 80 cm de diamètre, accueille 2 personnes maximum. Même principe dans un format plus compact, pour les espaces plus intimes.",
     "Sur les deux plateformes, un bras motorisé équipé d'une caméra tourne autour de vos invités. Chaque vidéo dure environ 15 secondes."]),
   ('Galerie web et QR code', [
     "Le montage est automatique et prend quelques minutes : ralenti, musique et habillage. Toutes les vidéos de l'événement sont réunies dans une galerie web dédiée, et chaque invité récupère la sienne par QR code pour la partager aussitôt sur ses réseaux."]),
   ('Combien de vidéos prévoir ?', [
     "Comptez environ 30 à 40 vidéos par heure : 60 à 70 vidéos en 2 heures, 90 à 120 vidéos en 3 heures."]),
  ],
  refs=('Ils nous ont fait confiance en Martinique', [
     ('Raid des Alizés 2026', "Plateforme vidéo 360 installée pour le Raid des Alizés 2026."),
     ('Bacchafestival · stand Karibea', "Videobooth 360 sur le stand Karibea au Bacchafestival."),
   ]),
  videos=[('n360-octobre','Vidéo 360 au ralenti'),('n360-terrasse','Plateforme 360 en terrasse'),('n360-jardin','Plateforme 360 en extérieur'),('n360-enfant','Anniversaire avec la plateforme 360'),('n360-exterieur','Plateforme 360 en plein air'),('n360-scene','Plateforme 360 en soirée'),('n360-rose','Installation 360 en salle'),('raid-alizes-360','Raid des Alizés 2026'),('soiree-360','Videobooth 360 en soirée'),('cap3_01','Bacchafestival, stand Karibea'),('cap3_04','Videobooth 360 au Bacchafestival'),('cap3_05','Plateforme 360 au Bacchafestival')],
  videos_h2='Vidéos de nos videobooths 360 en Martinique',
  prices_h2="Tarifs et prix de location d'un videobooth 360",
  zone=('Videobooth 360 dans toute la Martinique (972)', "360FWI installe et anime ses plateformes 360 et videobooths dans les 34 communes de la Martinique : "),
  steps=[('Montez','Vos invités montent sur la plateforme, seuls ou en groupe.'),('Ça tourne','Le bras motorisé fait le tour à 360° et filme au ralenti.'),('Récupérez','Les vidéos 360 sont prêtes en quelques secondes, avec musique et habillage.'),('Partagez','Un QR code et vos invités les postent tout de suite.')],
  gal=[('n360-piscine','Plateforme vidéo 360 (spinner 360) au bord de la piscine en Martinique'),('raid-alizes-360','Videobooth 360 au Raid des Alizés 2026'),('n360-terrasse','Plateforme 360 en terrasse en Martinique'),('cap3_01','Videobooth 360 au Bacchafestival, stand Karibea'),('n360-enfant','Videobooth 360 pour un anniversaire en Martinique'),('soiree-360','Video booth 360 en soirée, vidéo au ralenti'),('card-big360','Big360, plateforme vidéo 360 pour 5 à 6 personnes'),('card-little360','Little360, plateforme 360 pour 2 personnes'),('n360-octobre','Vidéo 360 au ralenti en Martinique'),('n360-jardin','Plateforme 360 en extérieur dans un jardin'),('n360-scene','Spinner 360 sur scène en soirée'),('cap3_04','Videobooth 360 au Bacchafestival')],
  faq=[
   ("Combien coûte la location d'un videobooth 360 en Martinique ?", "La Big360 et la Little360 commencent à 200 € l'heure (30 à 40 vidéos). Comptez 350 € pour 2 heures et 500 € pour 3 heures avec la Big360, 300 € et 450 € avec la Little360."),
   ("Existe-t-il un videobooth 360 pas cher en Martinique ?", "La Big360 et la Little360 commencent à 200 € pour 1 heure (30 à 40 vidéos), livraison, installation et animation incluses."),
   ("Combien de personnes peuvent monter sur la plateforme ?", "Jusqu'à 5 à 6 personnes sur la Big360 (1,15 m de diamètre), 2 personnes sur la Little360 (80 cm)."),
   ("Comment les invités récupèrent-ils leur vidéo ?", "La vidéo d'environ 15 secondes est prête en quelques secondes, au ralenti, avec musique et habillage, et se récupère par QR code."),
   ("L'animation est-elle incluse ?", "Oui : livraison, installation et animation sont incluses."),
   ("Que faut-il prévoir sur place ?", "Une prise électrique et un accès véhicule au plus près (environ 200 kg de matériel). En extérieur, un abri couvert est obligatoire."),
   ("Intervenez-vous en Guadeloupe et à Saint-Martin ?", "Oui. Les frais de déplacement hors Martinique sont indiqués sur le devis."),
  ]),
 dict(slug='livre-or-audio-mariage-martinique', menu="Livre d'or Martinique", room='salle-livre',
  title="Livre d'or audio et vidéo Martinique | 360FWI",
  desc="Livre d'or audio et vidéo en Martinique : QR code personnalisé, messages des invités sans application pour mariage et anniversaire. Dès 39 €.",
  kw="livre d'or audio, livre d'or vidéo, livre d'or audio mariage, livre d'or vocal, livre d'or digital, livre d'or numérique, livre d'or QR code, livre d'or téléphone, audio guestbook, audio guest book, guestbook mariage, message vocal mariage, messages des invités, livre d'or mariage Martinique, livre d'or anniversaire, wedding planner Martinique, mariage Martinique, 972",
  h1="Livre d'or audio et vidéo en Martinique pour vos événements",
  lead="Le livre d'or audio de 360FWI remplace le cahier et le téléphone à louer : vos invités scannent un QR code avec leur téléphone, écrivent leur nom et vous laissent un message vocal ou une courte vidéo, avec une photo souvenir s'ils le souhaitent. Aucune application à installer, aucun matériel à surveiller : tout le monde peut laisser son message en même temps. Vous retrouvez tous les messages sur votre page privée, à vos noms et à vos couleurs, et vous les téléchargez en un clic. Pour un mariage, un anniversaire, un baptême ou une soirée d'entreprise, en Martinique, en Guadeloupe ou ailleurs.",
  service="Livre d'or audio et vidéo", wa="Bonjour 360FWI, je souhaite un livre d'or audio et vidéo pour mon événement.",
  blocks=[
   ("Ce que vous recevez", [
     ("Un QR code à poser sur les tables", "Imprimé sur un chevalet, sur le plan de table ou sur le faire-part : vos invités le scannent avec l'appareil photo de leur téléphone."),
     ("Des messages vocaux et vidéo", "Messages vocaux jusqu'à 4 min 30 et vidéos jusqu'à 1 min, avec le nom de chaque invité et une photo souvenir s'il le souhaite."),
     ("Votre page privée personnalisée", "Couleur de la page, photo des mariés, faire-part, 3 photos souvenirs, vos noms et la date dans la police de votre choix."),
     ("Tout réécouter et tout garder", "Écoute de tous les messages à la suite, téléchargement en un clic (fichier ZIP), pendant 3, 12 ou 24 mois selon la formule."),
   ]),
  ],
  guide=[
   ("Livre d'or de mariage et d'anniversaire en Martinique", [
     "Installez un chevalet ou une carte avec votre QR code près du livre d'or, du photobooth ou de la table d'accueil. Les invités enregistrent leurs vœux depuis leur téléphone. Pour un mariage, une communion, un anniversaire ou une réception professionnelle en Martinique, le QR code peut être associé aux galeries photo et vidéo 360 de 360FWI.",
     "Vous organisez un événement ailleurs ? Notre livre d'or numérique peut aussi être commandé à distance, sans livraison de matériel.",
   ]),
   ("Livre d'or audio, téléphone livre d'or ou livre d'or papier ?", [
     "Le téléphone livre d'or (audio guestbook) est un vieux combiné posé sur une table : un seul invité parle à la fois, il faut le louer, le surveiller et le rendre. Avec le livre d'or audio par QR code, chaque invité utilise son propre téléphone : il n'y a pas de file d'attente, les messages vidéo sont possibles, et rien n'est à transporter.",
     "Le même QR code peut aussi ouvrir les photos de votre photobooth et les vidéos de votre videobooth 360 : un seul QR code pour tous les souvenirs de votre événement.",
   ]),
   ("Wedding planners : packs de QR codes", [
     "Les professionnels du mariage achètent des packs de 5, 10 ou 20 QR codes, avec une remise de 30 à 40 %. Chaque QR code sert à un mariage et n'a pas de date limite tant qu'il ne sert pas : la durée commence au premier message. La fiche avec tous les QR codes, les liens privés des mariés et le mode d'emploi est livrée tout de suite.",
   ]),
  ],
  prices_h2="Tarifs du livre d'or audio et vidéo",
  prices=[
   ("Livre d'or Essentiel", "Messages vocaux et vidéo illimités, QR code, page privée personnalisée, tout télécharger en un clic.", [('Accès 3 mois', '39 €')]),
   ("Livre d'or Classique", "Tout l'Essentiel, avec une année entière pour réécouter, partager et tout garder.", [('Accès 12 mois', '59 €')]),
   ("Livre d'or Premium", "Tout le Classique pendant 2 ans, plus la galerie des invités : ils réécoutent les messages partagés.", [('Accès 24 mois', '69 €')]),
   ("Pack wedding planner Essentiel", "Réservé aux professionnels du mariage. Accès 3 mois par mariage.", [('5 QR codes (−30 %)', '135 €'), ('10 QR codes (−35 %)', '249 €'), ('20 QR codes (−40 %)', '469 €')]),
   ("Pack wedding planner Classique", "Réservé aux professionnels du mariage. Accès 12 mois par mariage.", [('5 QR codes (−30 %)', '205 €'), ('10 QR codes (−35 %)', '379 €'), ('20 QR codes (−40 %)', '699 €')]),
   ("Pack wedding planner Premium", "Réservé aux professionnels du mariage. Accès 24 mois par mariage.", [('5 QR codes (−30 %)', '239 €'), ('10 QR codes (−35 %)', '449 €'), ('20 QR codes (−40 %)', '829 €')]),
  ],
  steps=[('Scannez', "Les invités scannent le QR code posé sur les tables ou près du photobooth."),
         ('Parlez', "Un message vocal ou une petite vidéo, avec leur nom et, s'ils le veulent, une photo souvenir."),
         ('Réécoutez', "Tous les messages vous attendent sur votre page privée, à vos couleurs."),
         ('Gardez', "Téléchargez tout en un clic, pendant 3, 12 ou 24 mois selon votre formule.")],
  gal=[('livre-or-audio', "Livre d'or audio et vidéo par QR code, 360FWI Martinique")],
  gal_h2="En images", gal_large=True,
  zone=("Partout en Martinique, et à distance", "Le livre d'or fonctionne partout, sans matériel à installer : en Martinique, en Guadeloupe, en Guyane, en métropole ou à l'étranger. En Martinique, nous l'associons souvent à un photobooth ou à une vidéo 360, dans toutes les communes : "),
  faq=[
   ("Faut-il installer une application ?", "Non. Les invités scannent le QR code avec l'appareil photo de leur téléphone : la page s'ouvre dans le navigateur, sur iPhone comme sur Android."),
   ("Combien coûte un livre d'or audio ?", "39 € pour 3 mois d'accès, 59 € pour 12 mois et 69 € pour 24 mois avec la galerie des invités. La durée commence au premier message laissé par un invité."),
   ("Les invités peuvent-ils laisser une vidéo ?", "Oui : un message vocal jusqu'à 4 min 30 ou une vidéo jusqu'à 1 min, avec une photo souvenir s'ils le souhaitent. Chaque invité écrit son nom et donne son accord avant d'enregistrer."),
   ("Puis-je personnaliser la page ?", "Oui, depuis votre lien privé : couleur de la page, photo des mariés, faire-part, 3 photos souvenirs, vos noms et la date dans la police de votre choix, en taille normale ou grande."),
   ("Que se passe-t-il à la fin de la durée ?", "La page se ferme : pensez à tout télécharger avant. Les messages sont effacés définitivement 30 jours plus tard."),
   ("Quelle différence avec un téléphone livre d'or ?", "Pas de combiné à louer ni à surveiller : chaque invité utilise son téléphone, plusieurs personnes peuvent enregistrer en même temps, et les messages vidéo sont possibles."),
   ("Je suis wedding planner : avez-vous des packs ?", "Oui : 5, 10 ou 20 QR codes avec 30 à 40 % de remise, réservés aux professionnels. Chaque QR code n'a pas de date limite tant qu'il ne sert pas."),
   ("Peut-on l'associer à un photobooth ou à une vidéo 360 ?", "Oui : le même QR code ouvre les photos, les vidéos 360 et le livre d'or de votre événement."),
  ]),
 dict(slug='video-ia-martinique', menu='Vidéo IA', room='salle-ia',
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
 dict(slug='creation-site-web-martinique', menu='Sites web', room='salle-web',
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


# Page commerciale distincte pour les clients à distance. Les tarifs viennent de la page locale.
LIVRE_LOCAL = next(p for p in PAGES if p['slug'] == 'livre-or-audio-mariage-martinique')
PAGES.insert(PAGES.index(LIVRE_LOCAL)+1, dict(
 slug='livre-or-numerique', menu="Livre d'or en ligne", room='salle-livre', remote=True,
 title="Livre d'or numérique, audio et vidéo par QR code | 360FWI",
 desc="Créez votre livre d'or numérique pour mariage ou événement : QR code, messages audio et vidéo, page privée et téléchargement. Dès 39 €, partout à distance.",
 h1="Livre d'or numérique : audio et vidéo par QR code",
 lead="Gardez les voix, les visages et les souvenirs de vos invités dans un livre d'or numérique personnalisé. Le service 360FWI est disponible à distance en France, dans les Antilles et ailleurs : aucun téléphone spécial à louer, aucun matériel à expédier. Vos proches ouvrent le QR code ou le lien dans le navigateur de leur téléphone, enregistrent leur message et peuvent ajouter une photo souvenir. Retrouvez tous vos messages sur une page privée que vous pouvez personnaliser et télécharger.",
 service="Livre d'or numérique audio et vidéo", area_served=["France", "Martinique", "Guadeloupe", "Guyane", "Monde"],
 wa="Bonjour 360FWI, je souhaite commander un livre d'or numérique audio et vidéo.",
 blocks=[
  ("Un livre d'or digital pour chaque événement", [
   ("Mariage", "Collectez les vœux de votre famille et de vos amis le jour J. Présentez le QR code sur les tables, le faire-part ou à l'entrée de la réception."),
   ("Anniversaire et événement familial", "Réunissez les anecdotes et les messages des proches, même de ceux qui ne peuvent pas se déplacer."),
   ("Entreprise et événement professionnel", "Offrez aux invités un espace de témoignages audio et vidéo pour une célébration, un départ à la retraite ou une soirée d'équipe."),
   ("Création à distance", "Recevez les liens et QR codes, personnalisez votre page privée et partagez le code avec les invités, sans livraison ni installation physique."),
  ]),
  ("Ce que contient le livre d'or en ligne", [
   ("Des voix et des images", "Messages vocaux jusqu'à 4 min 30, vidéos jusqu'à 1 min, nom de l'invité et photo souvenir facultative."),
   ("Un espace à vos couleurs", "Personnalisez les noms, la date, la police, les couleurs, la photo de couverture et les photos souvenirs."),
   ("Vos souvenirs à télécharger", "Réécoutez les messages et téléchargez-les en un clic au format ZIP pendant votre période d'accès."),
  ]),
 ],
 guide=[
  ("Livre d'or papier, téléphone audio ou QR code : lequel choisir ?", [
   "Le livre d'or papier se conserve comme un objet, mais ne restitue pas la voix des invités. Le téléphone livre d'or permet un témoignage audio au même endroit. Le livre d'or numérique par QR code permet aux invités de participer sur leur propre appareil, y compris à distance et en parallèle.",
   "Une connexion internet et l'autorisation d'utiliser le microphone ou la caméra sont nécessaires. Vous pouvez imprimer le QR code sur un support de votre choix et faire un essai avant l'événement.",
  ]),
  ("Organisateurs de mariage et wedding planners", [
   "Proposez le livre d'or audio et vidéo à vos clients sans gérer un stock de téléphones ou de matériel. Nos packs de 5, 10 ou 20 QR codes sont réservés aux professionnels du mariage. La durée d'accès commence au premier message de chaque événement.",
  ]),
 ],
 prices_h2="Tarifs du livre d'or numérique",
 prices=LIVRE_LOCAL['prices'],
 steps=[("Commandez","Remplissez le formulaire, réglez la facture reçue : votre QR code s'affiche sur votre page de suivi."),
        ("Personnalisez","Ouvrez votre lien privé, choisissez vos couleurs, ajoutez les noms et la date."),
        ("Partagez","Imprimez le QR code ou partagez le lien pour recueillir les messages audio et vidéo."),
        ("Téléchargez","Retrouvez vos souvenirs et téléchargez-les avant la fin de votre période d'accès.")],
 gal=[('livre-or-audio', "Exemple de livre d'or numérique par QR code proposé par 360FWI")],
 gal_h2="Aperçu du livre d'or", gal_large=True,
 zone=("Un livre d'or en ligne accessible partout","Le service est disponible à distance en France, en Martinique, en Guadeloupe, en Guyane et à l'étranger. Les invités peuvent participer sur un téléphone compatible connecté à internet."),
 faq=[
  ("Qu'est-ce qu'un livre d'or numérique ?", "Un espace en ligne où vos invités laissent des témoignages. Chez 360FWI, ils enregistrent un message audio ou vidéo et peuvent ajouter une photo souvenir, sans application à installer."),
  ("Quelle différence entre un livre audio et un livre d'or audio ?", "Un livre audio est généralement la lecture enregistrée d'un ouvrage. Le livre d'or audio rassemble les messages vocaux personnels des invités d'un événement."),
  ("Peut-on commander depuis la France ou ailleurs ?", "Oui. Le service est numérique : vous recevez les liens et le QR code à partager. Aucun matériel physique n'est à expédier."),
  ("Combien coûte le livre d'or ?", "Les formules sont à 39 € pour 3 mois, 59 € pour 12 mois et 69 € pour 24 mois avec galerie des invités. La durée commence au premier message."),
  ("Le livre d'or recueille-t-il des messages vidéo ?", "Oui, les invités peuvent envoyer un message vocal jusqu'à 4 min 30 ou une vidéo jusqu'à 1 min, avec une photo souvenir s'ils le souhaitent."),
  ("Comment garder les souvenirs après l'événement ?", "Téléchargez l'ensemble des messages au format ZIP avant la fin de la durée d'accès. La page se ferme à son expiration, et les messages sont effacés définitivement 30 jours plus tard."),
  ("Existe-t-il des packs professionnels ?", "Oui, les wedding planners peuvent choisir 5, 10 ou 20 QR codes avec des remises de 30 à 40 %. Chaque QR code est destiné à un événement."),
 ],
))

PAGES.insert(1, dict(
 slug='mon-photobooth-perso', menu='Mon Photobooth Perso', room='app', app=True,
 title="Mon Photobooth Perso : l'application photobooth | 360FWI",
 desc="Mon Photobooth Perso, by 360 FWI : votre téléphone ou votre tablette devient un photobooth. Cadres, GIF, QR code, galerie en ligne et mode photographe. Dès 19,99 €.",
 h1="Mon Photobooth Perso : votre téléphone ou votre tablette devient un photobooth",
 lead="Faites votre photobooth vous-même, avec votre propre appareil. Vous préparez votre événement en quelques minutes, vos invités posent, et chacun récupère sa photo en scannant un QR code. Application by 360 FWI, pour iPhone, iPad et Android.",
 service='Application photobooth', area_served=["Martinique", "France"], wa="Bonjour 360FWI, je suis intéressé par l'application Mon Photobooth Perso.",
 blocks=[("Ce que fait l'application", [
   ("Photos, bandelettes et GIF", "Une photo seule, plusieurs photos sur une bandelette, un boomerang ou un GIF animé : vous choisissez."),
   ("Votre cadre, vos couleurs", "Des cadres prêts à l'emploi, vos fonds, vos textes, des autocollants, des filtres et votre propre image."),
   ("Un QR code pour chaque invité", "Chacun scanne et récupère sa photo sur son téléphone, sans rien installer."),
   ("Tout l'événement en ligne", "Une galerie regroupe les photos de l'événement pendant 30 jours, avec un seul lien à partager."),
   ("Impression possible", "Avec une imprimante compatible AirPrint (iPhone, iPad) ou reconnue par votre appareil Android, l'application imprime les photos."),
   ("Compteur de photos", "Vous savez toujours combien de photos ont été prises."),
 ]),
 ("Photographes : gardez votre appareil photo", [
   ("Un simple câble", "Votre appareil photo est relié à votre téléphone ou à votre tablette par un câble. Vous travaillez avec vos réglages et vos objectifs."),
   ("Les photos arrivent toutes seules", "Chaque photo prise arrive dans l'application et part dans la galerie de l'événement."),
   ("Vos invités la reçoivent en direct", "Ils scannent le QR code et retrouvent leurs photos sur leur téléphone, sans rien installer."),
   ("Votre travail est respecté", "Aucun filtre, aucune retouche. La photo entière, ou avec le cadre de l'événement si vous le voulez."),
 ])],
 guide=[("Mon Photobooth Perso ou un photobooth 360FWI sur place ?", [
   "Avec Mon Photobooth Perso, vous gérez tout avec votre téléphone ou votre tablette. C'est la solution pour un événement à la maison ou un petit budget.",
   "Avec la location, 360FWI vient avec le matériel, l'installation et l'impression des photos sur place."])],
 prices=[], steps=[("Préparez","Donnez un nom à votre événement, choisissez votre cadre et vos couleurs."),("Posez","Installez l'appareil sur un pied : vos invités touchent l'écran et prennent la pose."),("Partagez","Un QR code s'affiche : chacun récupère sa photo.")],
 gal=[('mon-photobooth-perso', "Mon Photobooth Perso, l'application photobooth by 360 FWI")], gal_h2="Aperçu", gal_large=True,
 faq=[
  ("Comment obtenir l'application ?", "Écrivez-nous sur WhatsApp en indiquant votre téléphone ou votre tablette : nous vous répondons."),
  ("Sur quels appareils fonctionne-t-elle ?", "Sur iPhone et iPad avec iOS 16 ou une version plus récente, et sur Android à partir de la version 8."),
  ("Je suis photographe : que me faut-il ?", "Votre appareil photo, un câble qui transmet les données, l'adaptateur de votre téléphone si besoin, et des photos en JPEG ou en RAW + JPEG. Faites toujours un essai avec votre matériel avant votre premier événement."),
  ("Mes invités doivent-ils installer quelque chose ?", "Non. Ils scannent le QR code avec l'appareil photo de leur téléphone et la photo s'ouvre dans le navigateur."),
  ("Pour combien de temps puis-je l'utiliser ?", "Vous choisissez la durée : un jour, une semaine, un mois, six mois ou un an."),
  ("Combien coûte l'application ?", "Elle est gratuite à télécharger. Vous payez seulement la durée choisie, de un jour à un an, directement dans l'application."),
  ("Combien de temps les photos restent-elles en ligne ?", "30 jours. Pensez à les télécharger avant."),
 ]))

# Le jour de la sortie : coller ici les deux liens, relancer ce fichier, publier. Un lien vide = pas de bouton.
LIEN_APP_STORE = ''
LIEN_GOOGLE_PLAY = ''
STORES = ''.join('<a class="btn" href="%s" target="_blank" rel="noopener">%s</a>' % (esc(u), t) for u, t in
    [(LIEN_APP_STORE, "Télécharger sur l’App Store"), (LIEN_GOOGLE_PLAY, "Télécharger sur Google Play")] if u)
if STORES:
    PAGES[1]['faq'][0] = ("Comment obtenir l'application ?", "Touchez le bouton " + ' ou '.join(n for u, n in [(LIEN_APP_STORE, "App Store (iPhone et iPad)"), (LIEN_GOOGLE_PLAY, "Google Play (Android)")] if u) + " en haut de cette page. L'application est gratuite à télécharger.")
DUREES = [('jour', '1 jour'), ('semaine', '1 semaine'), ('mois', '1 mois'), ('sixmois', '6 mois'), ('an', '1 an')]
# Les prix viennent de la page de gestion : lus sur le serveur à la fabrication (écrits dans la page), puis relus à chaque visite.
def _prix():
    import urllib.request
    r = urllib.request.Request('https://booth360-galerie.360fwi-workflow-mcp.workers.dev/tarifs', headers={'user-agent': 'Mozilla/5.0'})
    d = {x['id']: x['prix'] for x in json.load(urllib.request.urlopen(r, timeout=20))['durees']}
    assert all(d.get(k) for k, _ in DUREES), 'prix manquant sur le serveur'
    return {k: ('%.2f' % v).replace('.', ',').replace(',00', '') + '\u00a0€' for k, v in d.items()}
PRIX_APP = _prix()
TARIFS_APP = '''<h2 id="tarifs">Durées et prix de l'application</h2>
<p>L'application est gratuite à télécharger. Vous choisissez la durée dont vous avez besoin et le paiement se fait dans l'application. La durée démarre quand vous le décidez.</p>
<div class="grid" id="tarifsApp">%s</div>
<script>fetch("GALERIE/tarifs").then(r=>r.json()).then(j=>{for(const d of j.durees){const e=document.querySelector('[data-duree="'+d.id+'"] .prix');if(e&&d.prix)e.textContent=d.prix.toLocaleString("fr-FR",{style:"currency",currency:"EUR",minimumFractionDigits:Number.isInteger(d.prix)?0:2})}}).catch(()=>{})</script>''' % ''.join('<div class="card" data-duree="%s"><h3>%s</h3><p class="prix">%s</p></div>' % (*d, PRIX_APP[d[0]]) for d in DUREES)
GALERIE = 'https://booth360-galerie.360fwi-workflow-mcp.workers.dev'
FORM_LIVRE = """<section id="commander"><h2>Commander mon livre d'or</h2>
<p>Préparez votre livre d'or ici. Vous recevez ensuite la facture. Dès qu'elle est réglée, votre livre s'ouvre et votre QR code s'affiche sur votre page de suivi.</p>
<form class="fl" id="fl"><label>Noms à afficher<input name="noms" required maxlength="100" placeholder="Léa &amp; Marc" autocomplete="off"></label>
<label>Date de l'événement<input name="date" type="date" required></label>
<fieldset><legend>Votre formule</legend><label class="ch"><input type="radio" name="formule" value="essentiel"> <span><b>Essentiel</b> 3 mois</span> <i>39 €</i></label><label class="ch"><input type="radio" name="formule" value="classique" checked> <span><b>Classique</b> 12 mois</span> <i>59 €</i></label><label class="ch"><input type="radio" name="formule" value="premium"> <span><b>Premium</b> 24 mois, avec la galerie des invités</span> <i>69 €</i></label></fieldset>
<label>Votre photo de couverture (facultatif)<input name="photo" type="file" accept="image/*"></label>
<label>Votre e-mail<input name="mail" type="email" required maxlength="120" autocomplete="email"></label>
<label>Votre téléphone<input name="telephone" type="tel" required maxlength="30" autocomplete="tel"></label>
<label>Un message pour nous (facultatif)<textarea name="message" rows="3" maxlength="600"></textarea></label>
<label class="ch"><input type="checkbox" required> <span>J'accepte les <a href="../conditions-generales.html#livre-or" target="_blank">conditions générales</a>. Mes informations servent uniquement à préparer ma commande (<a href="../confidentialite.html" target="_blank">confidentialité</a>).</span></label>
<p class="err" id="flErr" role="alert"></p><button class="btn" id="flGo">Envoyer ma commande</button></form>
<div class="ok" id="flOk" hidden tabindex="-1"><h3>Votre livre d'or est prêt</h3><p>Vous allez recevoir la facture. Dès qu'elle est réglée, votre QR code, votre lien et les explications s'affichent sur votre page de suivi.</p><p id="flMail"></p><p><b>Gardez ce lien :</b> c'est là que vous retrouverez tout.</p><p><a class="btn" id="flSuivi" href="#">Ouvrir ma page de suivi</a> <button class="btn ghost" type="button" id="flCopie">Copier le lien</button></p><p>Numéro de commande : <b id="flNum"></b></p></div></section>
<script>(()=>{const f=document.getElementById("fl"),e=document.getElementById("flErr"),b=document.getElementById("flGo");
const photo=async x=>{if(!x)return "";const i=await createImageBitmap(x).catch(()=>null);if(!i)throw Error("Photo illisible : choisissez une image JPG ou PNG.");for(const [m,q] of [[1600,.85],[1200,.8],[900,.7]]){const k=Math.min(1,m/Math.max(i.width,i.height)),c=document.createElement("canvas");c.width=Math.round(i.width*k);c.height=Math.round(i.height*k);const g=c.getContext("2d");g.fillStyle="#fff";g.fillRect(0,0,c.width,c.height);g.drawImage(i,0,0,c.width,c.height);const d=c.toDataURL("image/jpeg",q);if(d.length<1900000)return d}throw Error("Photo trop lourde : choisissez-en une plus petite.")};
f.addEventListener("submit",async v=>{v.preventDefault();e.textContent="";b.disabled=true;b.textContent="Envoi…";try{const d=new FormData(f),o={};for(const k of ["noms","date","formule","mail","telephone","message"])o[k]=d.get(k)||"";const p=d.get("photo");o.photo=await photo(p&&p.size?p:null);
const r=await fetch("GALERIE/livre-commande",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(o)}),j=await r.json().catch(()=>({}));if(!r.ok||!j.ok)throw Error(j.erreur||"Envoi impossible. Réessayez ou écrivez-nous sur WhatsApp.");
document.getElementById("flSuivi").href=j.suivi;document.getElementById("flNum").textContent=j.numero;document.getElementById("flMail").textContent=j.mail?"Un e-mail avec ce lien vient de partir à "+o.mail+".":"";document.getElementById("flCopie").onclick=async a=>{const t=a.currentTarget;await navigator.clipboard.writeText(j.suivi);t.textContent="Lien copié"};f.hidden=true;const k=document.getElementById("flOk");k.hidden=false;k.focus();k.scrollIntoView({block:"center"})}catch(x){e.textContent=x instanceof TypeError?"Pas de connexion. Réessayez dans un instant.":x.message}finally{b.disabled=false;b.textContent="Envoyer ma commande"}})})();</script>""".replace('GALERIE', GALERIE)

CSS = """@font-face{font-family:Inter;font-style:normal;font-weight:400 700;font-display:swap;src:url(/fonts/inter-latin.woff2) format("woff2")}
@font-face{font-family:Unbounded;font-style:normal;font-weight:500 700;font-display:swap;src:url(/fonts/unbounded-latin.woff2) format("woff2")}
#tarifsApp .prix{font-weight:700;color:var(--yel)}
:root{color-scheme:dark;--bg:#04060c;--bg2:#0a1020;--ink:#f4f6fb;--mut:#9aa6c4;--blue:#2a74d6;--yel:#f6d000;--line:rgba(120,160,255,.18)}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif}
a{color:var(--yel)}img,video{max-width:100%;display:block}
header{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 20px;border-bottom:1px solid var(--line);position:sticky;top:0;background:rgba(4,6,12,.92);backdrop-filter:blur(8px);z-index:5}
header a.logo{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font:700 18px Unbounded,sans-serif}header img{width:auto;height:38px}
nav.menu{display:flex;flex-wrap:wrap;gap:0 18px;padding:2px 20px;border-bottom:1px solid var(--line);max-width:1100px;margin:0 auto}nav.menu a{color:var(--ink);text-decoration:none;padding:12px 2px;font-weight:600;font-size:15px}nav.menu a[aria-current]{color:var(--yel)}
.sur{margin:44px 0 0;color:var(--yel);font:700 15px Unbounded,sans-serif;letter-spacing:.02em}h2.ev{margin-top:18px}
.vids{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}.vids figure{margin:0;background:var(--bg2);border:1px solid var(--line);border-radius:14px;overflow:hidden}.vids video{width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;background:#000}.vids figcaption{padding:8px 12px;font-size:14px;color:var(--mut)}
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
footer{border-top:1px solid var(--line);padding:24px 20px;color:var(--mut);font-size:14px;text-align:center}footer a{color:var(--mut);display:inline-block;padding:8px 4px}footer .fnav{display:flex;flex-wrap:wrap;justify-content:center;gap:0 14px;margin-bottom:8px}footer .fnav a{color:var(--ink)}
.btn.soon{background:transparent;color:var(--yel);border:2px solid var(--yel);cursor:default}button.btn{border:0;font:700 16px Inter,sans-serif;cursor:pointer}button.btn.ghost{border:1px solid var(--line)}button.btn:disabled{opacity:.6}
.fl,.ok{background:var(--bg2);border:1px solid var(--line);border-radius:16px;padding:22px;max-width:640px}.fl{display:grid;gap:16px}.fl[hidden],.ok[hidden]{display:none}.fl label{font-weight:600}.fl input:not([type=radio]):not([type=checkbox]),.fl textarea{display:block;width:100%;margin-top:6px;padding:12px;border-radius:10px;border:1px solid rgba(120,160,255,.45);background:var(--bg);color:var(--ink);font:16px Inter,sans-serif}
.fl fieldset{border:0;padding:0;margin:0}.fl legend{font-weight:600;margin-bottom:6px}.fl .ch{display:flex;gap:10px;align-items:center;padding:10px 0;font-weight:400}.fl .ch span{flex:1}.fl .ch i{font-style:normal;font-weight:700;color:var(--yel)}.fl .ch input{width:20px;height:20px;flex:none;accent-color:var(--yel)}.err{color:#ff9c9c;margin:0}.err:empty{display:none}.fl .btn{justify-self:start}
.pres{max-width:360px;margin:0}.pres video{width:100%;height:auto;aspect-ratio:9/16;border-radius:16px;border:1px solid var(--line);background:#000}
@media(max-width:640px){header{padding:10px 14px}header .btn.ghost{display:none}header .btn{padding:8px 14px}header a.logo{font-size:16px}header img{width:auto;height:32px}nav.menu{padding:2px 14px;gap:0 14px}}"""

LB_ID = SITE + '#entreprise'

PRATIQUE = [
 ('Réservation, acompte et annulation', [
   "La date et le créneau sont validés par 360FWI au minimum 7 jours avant l'événement, sauf exception et selon les disponibilités. Pour les particuliers, la réservation est confirmée après un acompte de 50 % ou le règlement complet, et le solde est réglé avant le début de la prestation. Les entreprises et les administrations peuvent convenir de modalités de règlement adaptées.",
   "Report possible une fois sans frais, demandé par écrit au moins 7 jours avant, sur une nouvelle date dans les 12 mois. Annulation par écrit : 25 % du montant reste dû à 7 jours ou plus, 50 % à moins de 7 jours."]),
 ("Ce qu'il faut prévoir sur place", [
   "Une prise électrique en état de marche, juste à côté de l'emplacement du matériel, et un accès véhicule avec une place de stationnement au plus près : selon la prestation, près de 200 kg de matériel sont transportés.",
   "Le matériel est électrique : il ne s'utilise pas sous la pluie, sur un sol mouillé, par vent fort ou exposé au sable. En extérieur, prévoyez un abri couvert, un sol plat, sec et stable, et une alimentation protégée de l'eau."]),
]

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
     {'@context': 'https://schema.org', '@type': 'Service', 'name': p['service'] if p.get('remote') else p['service'] + ' en Martinique', 'serviceType': p['service'],
      'url': url, 'description': p['desc'], 'areaServed': p.get('area_served', 'Martinique'),
      'provider': {'@type': 'LocalBusiness', '@id': LB_ID, 'name': '360°FWI', 'alternateName': '360FWI', 'url': SITE, 'telephone': '+596696968984',
                   'image': SITE + 'media/logo-3d.jpg', 'hasMap': 'https://maps.google.com/?cid=6111253638275818165',
                   'address': {'@type': 'PostalAddress', 'streetAddress': "35 Lotissement L'Autre Bord", 'addressLocality': 'La Trinité', 'postalCode': '97220', 'addressRegion': 'Martinique', 'addressCountry': 'MQ'}},
      **({'offers': offers} if offers else {})},
     {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
       {'@type': 'ListItem', 'position': 1, 'name': '360FWI', 'item': SITE},
       {'@type': 'ListItem', 'position': 2, 'name': p['h1'], 'item': url}]},
     {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
       {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]},
    ]
    for v, cap in p.get('videos', []):
        ld.append({'@context': 'https://schema.org', '@type': 'VideoObject', 'name': cap + ' · 360FWI Martinique',
                   'description': cap + ', ' + p['service'].lower() + ' par 360FWI en Martinique.',
                   'thumbnailUrl': SITE + 'media/' + v + '.jpg', 'contentUrl': SITE + 'media/' + v + '.mp4',
                   'uploadDate': '2026-12-02T17:09:48-04:00', 'inLanguage': 'fr'})
    o = []
    w = o.append
    w('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">')
    w('<title>%s</title>' % esc(p['title']))
    w('<meta name="description" content="%s">' % esc(p['desc']))
    if p.get('kw'):
        w('<meta name="keywords" content="%s">' % esc(p['kw']))
    w('<link rel="canonical" href="%s">' % url)
    w('<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" href="/favicon.png" type="image/png" sizes="192x192">\n<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">')
    w('<meta property="og:title" content="%s">' % esc(p['h1'] + ' · 360FWI'))
    w('<meta property="og:description" content="%s">' % esc(p['desc']))
    w('<meta property="og:image" content="%smedia/%s.jpg">' % (SITE, p['gal'][0][0]))
    w('<meta name="twitter:card" content="summary_large_image">')
    w('<meta property="og:url" content="%s">\n<meta property="og:type" content="website">\n<meta property="og:locale" content="fr_FR">' % url)
    w('<meta name="theme-color" content="#04060c">')
    for x in ld:
        w('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False, separators=(',', ':')))
    w('<link rel="preload" href="/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="/fonts/unbounded-latin.woff2" as="font" type="font/woff2" crossorigin>')
    w('<style>%s</style>\n</head>\n<body>' % CSS)
    w('<header><a class="logo" href="../"><img src="../media/logo-108.png" alt="Logo 360FWI" width="52" height="38">360FWI</a>'
      '<div class="hb"><a class="btn ghost" href="tel:+596696968984">%s</a><a class="btn wa" href="%s">WhatsApp</a></div></header>' % (TEL, esc(wa)))
    w('<nav class="menu" aria-label="Prestations"><a href="../">Accueil</a>' + ''.join('<a href="../%s/"%s>%s</a>' % (q['slug'], ' aria-current="page"' if q['slug'] == p['slug'] else '', esc(q['menu'])) for q in PAGES) + '<a href="../#studio">Disponibilités</a></nav>')
    w('<main>')
    w('<nav class="fil" aria-label="Fil d\'Ariane"><a href="../">360FWI</a> › %s</nav>' % esc(p['h1']))
    w('<h1>%s</h1>' % esc(p['h1']))
    w('<p class="lead">%s</p>' % esc(p['lead']))
    if p.get('app'):
        w('<div class="cta">' + STORES + '<a class="btn' + (' ghost' if STORES else '') + '" href="#tarifs">Voir les prix</a><a class="btn wa" href="%s">Écrire sur WhatsApp</a></div>' % esc(wa))
    elif p['room'] == 'salle-livre':
        w('<div class="cta"><a class="btn" href="#commander">Commander mon livre d\'or</a><a class="btn wa" href="%s">Devis sur WhatsApp</a></div>' % esc(wa))
        if p.get('remote'):
            w('<p>Vous préparez un événement en Martinique ? <a href="../livre-or-audio-mariage-martinique/">Voir le livre d’or audio en Martinique et nos animations locales</a>.</p>')
        else:
            w('<p>Vous organisez un événement hors Martinique ? <a href="../livre-or-numerique/">Découvrez le livre d’or numérique disponible à distance</a>.</p>')
    else:
        w('<div class="cta"><a class="btn" href="../#studio">Voir les disponibilités et demander un devis</a><a class="btn wa" href="%s">Devis sur WhatsApp</a><a class="btn ghost" href="../#%s">Voir les vidéos</a></div>' % (esc(wa), p['room']))
    pres = {'app': 'presentation-photobooth-perso', 'salle-livre': 'presentation-livre-or'}.get(p['room'])
    if pres and os.path.exists('media/%s.mp4' % pres):
        w('<h2>La présentation en vidéo</h2>\n<figure class="pres"><video controls preload="none" playsinline width="360" height="640" poster="../media/%s.jpg"><source src="../media/%s.mp4" type="video/mp4"></video></figure>' % (pres, pres))
    if p['room'] == 'salle-livre':
        w(FORM_LIVRE)
    for title, items in p['blocks']:
        w('<h2>%s</h2>\n<div class="grid">' % esc(title))
        for h, t in items:
            w('<div class="card"><h3>%s</h3><p>%s</p></div>' % (esc(h), esc(t)))
        w('</div>')
        if title.startswith('Photographes') and os.path.exists('media/presentation-photographes.mp4'):
            w('<figure class="pres"><video controls preload="none" playsinline width="360" height="640" poster="../media/presentation-photographes.jpg"><source src="../media/presentation-photographes.mp4" type="video/mp4"></video></figure>')
    if p.get('events'):
        et, items = p['events']
        w('<p class="sur">%s</p>' % esc(et))
        for h, t in items:
            w('<h2 class="ev">%s</h2>\n<p>%s</p>' % (esc(h), esc(t)))
    for gh, paras in p.get('guide', []):
        w('<h2>%s</h2>' % esc(gh))
        for para in paras:
            w('<p>%s</p>' % esc(para))
    if p.get('app'):
        w(TARIFS_APP.replace('GALERIE', GALERIE))
    if p['prices']:
        w('<h2>%s</h2>\n<div class="grid">' % esc(p.get('prices_h2') or 'Tarifs ' + p['service'].lower()))
    for name, d, rows in p['prices']:
        w('<div class="card"><h3>%s</h3><p>%s</p><table>' % (esc(name), esc(d)))
        for lab, price in rows:
            w('<tr><td>%s</td><td>%s</td></tr>' % (esc(lab), esc(price)))
        w('</table></div>')
    if p['prices']:
        w('</div>')
    w('<h2>Comment ça se passe</h2>\n<ol class="steps">')
    for h, t in p['steps']:
        w('<li><b>%s</b>%s</li>' % (esc(h), esc(t)))
    w('</ol>')
    if p.get('refs'):
        rt, items = p['refs']
        w('<h2>%s</h2>\n<div class="grid">' % esc(rt))
        for h, t in items:
            w('<div class="card"><h3>%s</h3><p>%s</p></div>' % (esc(h), esc(t)))
        w('</div>')
    if p.get('videos'):
        w('<h2>%s</h2>\n<div class="vids">' % esc(p['videos_h2']))
        for v, cap in p['videos']:
            w('<figure><video controls preload="none" playsinline width="360" height="640" poster="../media/%s.jpg"><source src="../media/%s.mp4" type="video/mp4"></video><figcaption>%s</figcaption></figure>' % (v, v, esc(cap)))
        w('</div>')
    w('<h2>%s</h2>\n<div class="gal">' % esc(p.get('gal_h2', 'Nos réalisations')))
    for src, alt in p['gal']:
        if p.get('gal_large'):
            w('<figure style="grid-column:1/-1"><img src="../media/%s.jpg" alt="%s" loading="lazy" width="1200" height="630" style="aspect-ratio:1200/630"><figcaption>%s</figcaption></figure>' % (src, esc(alt), esc(alt)))
        else:
            w('<figure><img src="../media/%s.jpg" alt="%s" loading="lazy" width="480" height="600"><figcaption>%s</figcaption></figure>' % (src, esc(alt), esc(alt)))
    w('</div>')
    if p.get('zone'):
        zt, zp = p['zone']
        if p.get('remote'):
            w('<h2>%s</h2>\n<p>%s</p>' % (esc(zt), esc(zp)))
        else:
            w('<h2>%s</h2>\n<p>%s%s. Nous sommes basés à La Trinité.</p>' % (esc(zt), esc(zp), esc(', '.join(COMMUNES))))
    if p.get('events'):
        for gh, paras in PRATIQUE:
            w('<h2>%s</h2>' % esc(gh))
            for para in paras:
                w('<p>%s</p>' % esc(para))
        w('<p>Tous les détails dans nos <a href="../conditions-generales.html">conditions générales</a> et nos catalogues : <a href="../docs/360FWI-Catalogue-des-prestations.pdf">catalogue complet (PDF)</a>, <a href="../docs/360FWI-Catalogue-express.pdf">catalogue express (PDF)</a>.</p>')
    w('<h2>Questions fréquentes</h2>')
    for q, a in p['faq']:
        w('<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)))
    w('<h2>%s</h2>' % ('Une question sur l’application ?' if p.get('app') else 'Réservez ou demandez votre devis'))
    if p.get('app'):
        w('<div class="cta">' + STORES + '<a class="btn' + (' ghost' if STORES else '') + '" href="#tarifs">Voir les prix</a><a class="btn wa" href="%s">Écrire sur WhatsApp</a></div>' % esc(wa))
    elif p['room'] == 'salle-livre':
        w('<p>Téléphone et WhatsApp : <a href="tel:+596696968984"><b>%s</b></a> · E-mail : <a href="mailto:%s"><b>%s</b></a> · Retrouvez les modalités dans nos <a href="../conditions-generales.html#livre-or">conditions générales</a>.</p>' % (TEL, MAIL, MAIL))
        w('<div class="cta"><a class="btn" href="#commander">Commander mon livre d\'or</a><a class="btn wa" href="%s">Écrire sur WhatsApp</a></div>' % esc(wa))
    else:
        w('<p>Téléphone et WhatsApp : <a href="tel:+596696968984"><b>%s</b></a> · E-mail : <a href="mailto:%s"><b>%s</b></a> · Fermé le lundi · Acompte de 50 %% pour bloquer la date.</p>' % (TEL, MAIL, MAIL))
        w('<div class="cta"><a class="btn" href="../#studio">Calendrier des disponibilités et devis</a><a class="btn wa" href="%s">Écrire sur WhatsApp</a></div>' % esc(wa))
    w('<h2>Nos autres prestations</h2>\n<div class="autres">')
    for q in PAGES:
        if q['slug'] != p['slug']:
            w('<a href="../%s/">%s</a>' % (q['slug'], esc(q['h1'])))
    w('<a href="../">Toutes les prestations 360FWI</a></div>')
    w('</main>')
    w('<footer><nav class="fnav" aria-label="Plan du site"><a href="../">Accueil 360FWI</a>' + ''.join('<a href="../%s/">%s</a>' % (q['slug'], esc(q['h1'])) for q in PAGES) +
      '<a href="../docs/360FWI-Catalogue-des-prestations.pdf">Catalogue complet (PDF)</a><a href="https://wa.me/c/596696968984">Catalogue WhatsApp</a>'
      '<a href="https://www.instagram.com/360fwi972/">Instagram</a><a href="https://www.facebook.com/360FWI972">Facebook</a><a href="https://www.tiktok.com/@nicoss360fwi">TikTok</a><a href="https://www.youtube.com/channel/UChfnWVyU5j67QOXFi10gZew">YouTube</a><a href="https://g.page/r/CbViviHOiM9UEBM/review">Laisser un avis Google</a></nav>'
      '<p>360°FWI · 35 Lotissement L\'Autre Bord, 97220 La Trinité, Martinique · %s · <a href="../mentions-legales.html">Mentions légales</a> · <a href="../conditions-generales.html">Conditions générales</a></p></footer>' % TEL)
    w('</body>\n</html>\n')
    os.makedirs(p['slug'], exist_ok=True)
    open(os.path.join(p['slug'], 'index.html'), 'w', encoding='utf-8').write('\n'.join(o))
    return url

if __name__ == '__main__':
    for p in PAGES:
        print(page(p))
