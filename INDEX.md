# INDEX — Site 360°FWI
Mis à jour le 05/12/2026 · Adresse : https://360fwi972.com · Dépôt GitHub : nicoqs97220/360fwi

## Fichiers
- index.html : tout le site (intro logo 3D, choix d'univers, carrousels de portes, 7 salles, tarifs, contact). Les tarifs sont dans la liste ROOMS (chercher « cards: »), les galeries dans EXTRA (chercher « gal: »).
- favicon.png : icône d'onglet (logo officiel)
- docs/ : catalogues téléchargeables (complet PDF, express PDF et JPG)
- media/ : logo, vidéos compressées (640 px, sans son) et leurs images d'aperçu (.jpg)

## Règles
- Le catalogue WhatsApp fait foi pour les offres et les tarifs.
- Appareils : Mini-booth = boîtier noir + colonne LED ; Photobooth noir = miroir rectangulaire LED sur chevalet ; Photobooth blanc = miroir en arche LED.

## Préfixes des médias
- n360-*, cap3_*, raid-alizes-360, soiree-360 : salle 360
- npb-*, card-noir/blanc/minibooth : salle Photobooth
- nia-*, tesla, cap1_0x/cap2_1x-2x : salle IA
- nprod-*, boudiniere-*, mariage/immobilier (cap1_05/06, cap2_11/12/15/16/17) : salle Production
- logo-3d.mp4 : fond de la page d'intro

## Origine des médias
- Captures réseaux (30/11/2026) : F:\Archives medias de D - GEEKOM IT13\2026-11-17\360FWI\360\SONS\
- Logo : F:\360FWi\media\LOGO dernière version 2021.12.05\
- Vidéos et photos envoyées par NicosS dans la conversation du 02/12/2026

## Formulaire « Demande de devis » (ajouté le 02/12/2026)
- HTML : section `#devisBox` dans `#studio` (après les catalogues). CSS : bloc `/* devis */` à la fin du `<style>`.
- JS : bloc `/* demande de devis */` à la fin du script (dans le bloc `{ … }` principal, utilise `ROOMS`, `wa()`, `show()`).
- Prestations et forfaits générés depuis `ROOMS` (cartes) — un seul endroit pour les tarifs. « Impression de photos » = case à cocher (prestations Photobooth seulement).
- Questions reprises du message WhatsApp Business : date, heure, durée, prestation, lieu, nom et prénom, e-mail, forfait + téléphone mobile (obligatoire), type d'événement, message.
- Envoi : ouvre WhatsApp du client vers +596 696 96 89 84 avec le récapitulatif prérempli. Lundi signalé (fermé). Boutons `[data-devis="Nom de la carte"]` = ouvre le formulaire présélectionné.

## Domaine (02/12/2026)
- 360fwi972.com acheté chez OVH (compte NICOLAS HAUTERVILLE). Zone DNS : 4 A → 185.199.108/109/110/111.153, CNAME www → nicoqs97220.github.io. MX/SPF OVH conservés (e-mail).
- Fichier `CNAME` = 360fwi972.com. GitHub Pages : domaine vérifié, « Imposer HTTPS » activé.
- SEO : canonical, og:url, données structurées LocalBusiness dans `<head>`, `robots.txt`, `sitemap.xml`.

## Disponibilités (agenda Wix → site)
- `dispo.json` : créneaux occupés lus dans l'agenda Wix (Calendar V3, site Wix 360fwi `e64f094a-…`). Contient UNIQUEMENT début, fin, appareils — jamais les noms des clients.
- Appareil reconnu dans le titre de l'événement Wix : Big360, Little360, Mini-booth, Miroir/Photobooth noir, Miroir/Photobooth blanc. Sans appareil dans le titre → jour rayé + « Autre prestation ce jour-là » avec les horaires (appareils « à confirmer »).
- Front : calendrier `#cal` (case normale = libre, rayée = partiellement réservé ou appareil non précisé, noire = les 5 appareils pris, lundi = fermé) à gauche du formulaire + bloc `#dispo` (détail par appareil), JS `/* disponibilites par appareil */` (constante `DISPO_URL`).
- Programme Wix INSTALLÉ le 02/12/2026 (accord de Nicolas) : `backend/http-functions.js` du site Wix 360fwi (copie : `wix-velo/http-functions.js`), paquets @wix/calendar + @wix/essentials. Adresse : https://360fwi972.wixsite.com/360fwi/_functions/dispo (test : `_functions-dev`). Le site lit cette adresse en direct ; si elle ne répond pas, il lit `dispo.json` (secours, mise à jour manuelle).
- Formulaire : plus de champ Durée (incluse dans le forfait). Vidéos des galeries chargées seulement à l'entrée dans la salle (`data-src`).
- Envoi du devis : bouton WhatsApp (wa.me) ou bouton e-mail (mailto:360fwi972@gmail.com, objet « Demande de devis – prestation – date »). `dispo.json` : 13 prestations au 02/12/2026 (déc. 2026 → juil. 2027).

## Google (02/12/2026)
- Search Console : propriété « domaine » 360fwi972.com validée (compte Google nicoqs97220@gmail.com) par enregistrement TXT `google-site-verification=…` dans la zone DNS OVH — NE PAS SUPPRIMER ce TXT.
- Sitemap envoyé (https://360fwi972.com/sitemap.xml), indexation de la page d'accueil demandée.
- Mots-clés travaillés : photobooth, videobooth / vidéo 360, IA en Martinique, événementiel Martinique / Guadeloupe / Saint-Martin (titre, description, données structurées, section `.seo` avant le pied de page).

## Deux univers (03/12/2026)
- Sous le titre : bandeau `.univ` à glisser ou toucher. « Photo & Vidéo » (`u:'pv'`) = salles 360, Photobooth, IA, Production + catalogues + formulaire devis/calendrier. « Digital & Logiciels » (`u:'dig'`) = salles Sites web, Logiciels, Assistants IA + formulaire `#projetBox` (`#pform`, envoi WhatsApp/e-mail).
- Chaque salle de `ROOMS` porte `u:'pv'` ou `u:'dig'`. Les éléments `data-only="pv|dig"` ne s'affichent que dans leur univers (classe `body.u-pv` / `body.u-dig`). Univers mémorisé dans sessionStorage `fwiU`.
- Salle Sites web : réalisations `EXTRA['salle-web'].real` (media/web-360fwi.jpg et web-360fwi-mobile.jpg). Prix validés par Nicolas : page unique dès 490 €, vitrine dès 990 €, premium dès 2 000 €, catalogue/réservations dès 2 500 €, boutique sur devis, entretien 29 €/mois, Pro dès 79 €/mois, 50 €/h. Logiciels et Assistants IA : sur devis (aucun nom de collectivité affiché).
- Animations (JS « univers » + canvas `#burst`) : choix d'univers = onde + particules qui forment l'anneau du carrousel (`ringGeo`), portes qui se matérialisent (`.doors.mat`). Entrée dans une salle = particules en portail au centre (`burst(...,'portal',couleur)`), ouverture du portail sur la salle. Descente de page lente maison (`slowScroll`).
- Les effets ignorent volontairement « Réduire les animations » (iPhone de Nicolas) ; la règle CSS reduced-motion exclut `.line .uv .rip .doors .ring .uthumb`.
- Intro : phrases dans `<div class="line"><span>…</span></div>` ; logo 3D opacité 0,3.
- Méthode de travail : tester d'abord sur une page `apercu.html` (avec `noindex`), puis copier dans index.html après validation.

## Galeries (03/12/2026)
- `.track` : défilement au doigt/souris géré en JS (bloc « galeries : glisser au doigt »), élan puis arrêt avec la vidéo **centrée** (`goSlide`, `nearest`, `centerOf`). Flèches = vidéo suivante/précédente centrée. Vidéo au centre en avant (`.slide.cur`), voisines atténuées. Initialisation à l'ouverture de chaque salle (`initTrack` dans `show`).

## Scènes animées des salles digitales (03/12/2026)
- `vis` des salles Sites web (chantier : grue, blocs qui tombent, mini-ouvriers), Logiciels (engrenages, code qui s'écrit, tapis roulant) et Assistants IA (robot + borne multilingue). SVG animés en SMIL (pas de CSS), donc visibles même avec « Réduire les animations ». Source : `outils/scenes.py`, aperçu validé par Nicolas.

## Mentions légales, SEO, anglais (03/12/2026)
- `mentions-legales.html` : éditeur Nicolas Hauterville EI (360°FWI), 35 Lotissement L'Autre Bord 97220 La Trinité, SIREN 907 799 944, SIRET 907 799 944 00018, APE 59.11A, TVA FR05907799944 (franchise art. 293 B), hébergeur GitHub, domaine OVH, RGPD (formulaires = message envoyé par le client, rien stocké), Google Fonts + Wix. Lien en pied de page (`.legal`).
- SEO : titre/description/JSON-LD incluent sites web, logiciels, assistants IA ; `hreflang` fr/en/x-default ; sitemap = /, /en/, /mentions-legales.html.
- Version anglaise : `en/index.html`, générée à partir de index.html par le script `outils/en_build.py` : chemins en `../`, dates en-GB, messages WhatsApp/e-mail en anglais. Bouton `.lang` FR/EN dans l'en-tête des deux pages. **Toute modification de index.html doit être reportée dans en/index.html** (relancer la traduction ou modifier les deux).

## Conditions salle IA (03/12/2026)
- Champ `terms` de la salle IA (FR et EN) rendu en « Bon à savoir » avec astérisques sous les formules : corrections, modifications à l'heure (tarif NON affiché, 45 €/h sur les devis vidéo), crédits IA selon le projet, livraison, acompte/validation. Aucun nom de client.
- Correctif : `genOn` (salle IA ouverte directement par l'adresse #salle-ia) ne plante plus.

## Grille photobooths (03/12/2026, option B validée)
- Mini-booth 200/350/560/690/820 € · Photobooth noir 230/410/630/780/930 € · Photobooth blanc 260/440/680/840/1 000 € (100·2 h, 200·3 h, 400·4-5 h, 500·5-6 h, 600·6-7 h). Règle : prix par photo dégressif, chaque forfait moins cher que forfait inférieur + tirages (190 €/100).
- Pack « Photos supplémentaires sur place » (ex « Impression de photos ») : 25/50/100 photos = 47,50/95/190 €, achetable sur place, même prix pour tous les photobooths ; exclu de la liste du formulaire devis (filtre sur le nom de la carte, FR et EN).

## Conditions générales (05/12/2026)
- `conditions-generales.html` : conditions générales de prestation complètes (même style que mentions-legales.html), dont la clause « Conditions météorologiques et sécurité électrique » (ancre `#meteo`) : pas d'utilisation sous la pluie, abri couvert dédié obligatoire en extérieur, prestation due si aucun abri fourni. Tarif horaire des modifications NON affiché (« au tarif indiqué sur le devis »).
- Pied de page FR et EN : ligne « Matériel électrique : pas d'utilisation sous la pluie… » + lien dans « Bon à savoir » et dans `.legal`. Ajoutée au sitemap.
- Attention : `outils/en_build.py` n'est plus synchronisé avec en/index.html (modifications faites à la main depuis) — ne pas le relancer sans vérifier le résultat ; modifier en/index.html directement.
- (05/12/2026) « Bon à savoir » du pied de page (FR et EN) = résumé point par point des conditions générales (réservation, annulation, solde, vidéos IA, sur place, pluie, prolongation, matériel, déplacement, image) + lien. Salle IA : livraison des fichiers de travail/prompts « selon le devis » (comme les conditions générales), lien vers les conditions générales.

## Conditions générales — version du 5 décembre 2026 (texte de Nicolas)
- `conditions-generales.html` = SA version (bloc identité EI, acompte, report, barème d'annulation 25 % / 50 % du total dans les deux sens, force majeure art. 1218, publications avec accord écrit des personnes reconnaissables sur réseaux sociaux ET site, médiation de la consommation sans nom de médiateur, rétractation 14 jours + formulaire en annexe `#formulaire`, météo `#meteo`). Tarif horaire NON affiché : « au tarif indiqué au devis » (45 €/h seulement sur ses devis).
- PDF téléchargeable : `docs/360FWI-Conditions-generales.pdf` (rendu Playwright de la page, CSS d'impression claire, bouton `.dl` masqué). Le régénérer après toute modification de la page.
- « Bon à savoir » du pied de page FR/EN réécrit sur cette version (report, barème, annulation par 360°FWI, rétractation IA, images avec accord, médiation). Salle IA (`terms`) : modifications après estimation et accord écrit + ligne rétractation 14 jours.
- Catalogue `docs/360FWI-Catalogue-des-prestations.pdf` page 6 : paragraphes ANNULATION et PROTECTION DU MATÉRIEL remplacés (ancien texte supprimé du contenu, nouveau texte Helvetica 8,15 pt posé par-dessus). Pas de source du catalogue dans le dépôt.
- Médiateur : Nicolas n'en a pas désigné ; ne citer aucun nom tant qu'il n'a pas adhéré.

## Référencement, correctif du 14/12/2026
- Cause trouvée : l'ancien site Wix était sur www.360fwi.com. Forfait Premium Wix expiré le 15/12/2025 → 360fwi.com affichait une erreur Wix (404) → Google a retiré toutes ses pages.
- 360fwi.com (domaine Wix, payé jusqu'au 12/11/2027) pointe désormais vers GitHub (A 185.199.108-111.153, www CNAME nicoqs97220.github.io) ; dépôt nicoqs97220/360fwi-ancienne-adresse : chaque ancienne page (book-online, service-page/…) renvoie vers 360fwi972.com. Pour revenir à Wix : A 185.230.63.171/.186/.107 + www CNAME cdn3.wixdns.net.
- Code : titre « 360FWI · Location photobooth et videobooth 360 en Martinique », adresse La Trinité + noms alternatifs (360FWI, 360 FWI, 360fwi972, 360fwi.com) dans les données structurées FR/EN.
- Fiche Google « 360FWI, 35 lot l'autre bord » : existe, « Non validé » (business.google.com) → invisible sur Maps tant que Nicolas ne l'a pas validée.
- Pages dédiées (14/12/2026) : /location-photobooth-martinique/, /videobooth-360-martinique/, /video-ia-martinique/, /creation-site-web-martinique/ — générées par `python outils/pages_seo.py` (tarifs recopiés de ROOMS : tout changement de prix dans index.html → mettre aussi à jour le script et relancer). Liées depuis la section `.seo` et le pied de page de l'accueil, présentes dans sitemap.xml.

## Livre d'or, panier, avis, confidentialité (15/12/2026)
- Salle « Livre d'or » (`salle-livre`, icône `livre`) dans ROOMS FR et EN : Essentiel 3 mois 39 €, Classique 12 mois 59 €, Premium 24 mois 69 € (`badge:'Meilleure affaire'`, carte `.top`), puis 3 cartes « Pack wedding planner » Essentiel / Classique / Premium (5 QR −30 %, 10 QR −35 %, 20 QR −40 % : 135/249/469, 205/379/699, 239/449/829 €), réservées aux professionnels, QR sans date limite tant qu'il ne sert pas. Prix validés par Nicolas le 15/12/2026.
- Formulaire devis = **panier** : prestation + forfait + quantité → « Ajouter », plusieurs lignes, total estimé (prix catalogue ; « à partir de » si dès/sur devis). Heure obligatoire sauf si le panier ne contient que du livre d'or. Bouton « Envoyer ma demande » → `POST https://booth360-galerie.360fwi-workflow-mcp.workers.dev/commande` (stockée dans B2 `commandes/`, visible sur la page PC de 360 FWI App « Commandes et avis reçus » ; mail seulement si `COMMANDES_URL` réglé côté Worker). WhatsApp / e-mail : envoient aussi la commande au serveur.
- Section `#avisBox` (FR/EN) : étoiles + prénom + avis → `POST …/avis` ; bouton « Publier aussi sur Google » visible pour tous (pas de tri des avis, règle Google).
- `confidentialite.html` (nouvelle) : devis/commandes, avis, livre d'or, galeries, prestataires Cloudflare + Backblaze (bucket en région us-east-005) + GitHub, cookies, droits. `mentions-legales.html` renvoie vers elle. CG : section 4 « Livre d'or audio et vidéo, galeries en ligne » (`#livre-or`), version du 15/12/2026, PDF régénéré (Chrome headless, CSS claire injectée).
- Aperçu local : launch.json `site-360fwi` (port 8792).
- Page Google `livre-or-audio-mariage-martinique/` (générée par `outils/pages_seo.py`, image `media/livre-or-audio.jpg` faite à partir du dessin de la salle) : mots-clés livre d'or audio / vidéo / QR code / audio guestbook, prix particuliers et packs, FAQ. Liens ajoutés dans le menu des pages Google, le bloc `.seo` et le pied de page de l'accueil FR, le bloc `.seo` EN, `knowsAbout` et `hasOfferCatalog` FR/EN, sitemap.
- Panier : le bouton « Envoyer ma demande » (envoi direct sans message) est retiré le 15/12/2026 ; restent WhatsApp et e-mail. Chaque demande est aussi enregistrée sur le serveur de la galerie (`/commande`, champ `via`) et visible dans l'onglet « Commandes et avis » de 360 FWI App.
    
## SEO local et national (16/12/2026)
- Search Console : les pages Photobooth et Vidéobooth sont indexées. Le site et les pages dédiées répondent HTTP 200 ; aucun changement DNS ni redirection de l'ancien domaine.
- Titres SEO raccourcis sur accueil FR/EN et pages Photobooth, Vidéobooth, livre d'or local. Navigation directe FR/EN au-dessus du carrousel ; intro accessible volontairement via « Revoir l'intro », le studio est visible par défaut. Les animations, univers, réservations, tarifs et formulaires sont conservés.
- Nouvelle page `livre-or-numerique/` pour une clientèle à distance (France, Antilles, étranger), contenu et canonical distincts de `livre-or-audio-mariage-martinique/`. Les tarifs des deux pages proviennent de la même liste dans `outils/pages_seo.py`; liens internes FR/EN, navigation, pied de page, données structurées et sitemap mis à jour.
- En cas d'évolution du livre d'or, modifier les textes et prix dans le générateur puis relancer `python outils/pages_seo.py`. Ne pas utiliser `outils/en_build.py` sans vérifier les modifications faites à la main.

## Mon Photobooth Perso et commande du livre d'or (28/12/2026)
- `mon-photobooth-perso/` : page de l'application. Jamais « Bientôt » (NicosS, 29/12/2026) : boutons « Voir les prix » et WhatsApp ; le jour de la sortie, coller les deux liens dans `LIEN_APP_STORE` et `LIEN_GOOGLE_PLAY` (`outils/pages_seo.py`), relancer, publier : les boutons apparaissent en haut et en bas de la page, la question « Comment obtenir l'application ? » se met à jour (essayé avec de faux liens). Partie photographes avec `media/presentation-photographes.mp4`.
- Formulaire `#commander` sur les deux pages du livre d'or : constante `FORM_LIVRE` de `outils/pages_seo.py`, envoi vers `/livre-commande` du serveur booth360-galerie, puis page de suivi du client. Gestion : page PC de 360 FWI App, onglet « Tous les livres d'or ».
- Vidéos de présentation : `media/presentation-photobooth-perso.mp4` et `media/presentation-livre-or.mp4`, affichées seulement si le fichier existe quand on relance `pages_seo.py`.
- Salle Photobooth (`salle-photobooth` dans ROOMS, FR) : carte « Mon Photobooth Perso » (`app:'mon-photobooth-perso/'`, image `media/card-photobooth-perso.jpg`), bouton « Découvrir l'application », absente du panier de devis. Version anglaise (`en/`) : carte pas encore ajoutée.
- Durées de l'application : 1 jour, 1 semaine, 1 mois, 6 mois, 1 an. Prix : écrits dans la page au moment où l'on lance `pages_seo.py` (lus sur le serveur), puis relus à chaque visite. Accueil FR et EN : écrits en secours dans ROOMS. Ils se saisissent sur la page PC de 360 FWI App (onglet « Accès Mon Photobooth Perso », « Prix affichés sur le site ») et sont lus par `GET …/tarifs`. Une case vide bloque la fabrication. Le paiement se fait dans l'application, pas sur le site.
- Textes : « événement » ou « prestation », jamais « fête » (demande de NicosS).
