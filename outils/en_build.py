import re
src='/home/claude/360fwi/index.html'; dst='/home/claude/360fwi/en/index.html'
s=open(src,encoding='utf-8').read()

T=[
# head
('<html lang="fr">','<html lang="en">'),
('<title>360°FWI · Photobooth, vidéo 360, IA et création de sites web en Martinique</title>','<title>360°FWI · Photo booth, 360 video booth, AI videos and websites · Martinique</title>'),
('<meta property="og:title" content="360°FWI · Photobooth, vidéo 360, IA et sites web">','<meta property="og:title" content="360°FWI · Photo booth, 360 video, AI and websites">'),
('<meta property="og:description" content="Vidéos 360, photobooths, photo et vidéo, créations IA, sites web, logiciels et assistants IA sur mesure.">','<meta property="og:description" content="360 videos, photo booths, photo and video, AI creations, websites, custom software and AI assistants.">'),
('<meta property="og:url" content="https://360fwi972.com/">','<meta property="og:url" content="https://360fwi972.com/en/">'),
('<meta property="og:locale" content="fr_FR">','<meta property="og:locale" content="en_US">'),
('<link rel="canonical" href="https://360fwi972.com/">','<link rel="canonical" href="https://360fwi972.com/en/">'),
# intro
('<div class="line"><span>Un studio.</span></div>','<div class="line"><span>One studio.</span></div>'),
('<div class="line"><span>Une caméra qui tourne <b>à 360°</b>.</span></div>','<div class="line"><span>A camera that spins <b>360°</b>.</span></div>'),
('<div class="line"><span>Une <b>intelligence artificielle</b> qui imagine.</span></div>','<div class="line"><span>An <b>artificial intelligence</b> that imagines.</span></div>'),
('<div class="line"><span>Bienvenue chez <b>360°FWI</b>.</span></div>','<div class="line"><span>Welcome to <b>360°FWI</b>.</span></div>'),
('>Entrer dans le studio<','>Enter the studio<'),('>Passer l\'intro<','>Skip intro<'),
('aria-label="360°FWI, retour au studio"','aria-label="360°FWI, back to the studio"'),
('aria-label="Nous contacter"','aria-label="Contact us"'),('>Appeler<br>','>Call<br>'),('>WhatsApp<br><b>Écrire</b>','>WhatsApp<br><b>Message</b>'),
('aria-label="Le studio"','aria-label="The studio"'),
# hero
("Choisissez votre univers","Choose your universe"),
('<b>← Photo &amp; Vidéo</b><span>Événementiel 360, photobooths, production, créations et pubs IA</span><i>Entrer →</i>','<b>← Photo &amp; Video</b><span>360 events, photo booths, production, AI creations and ads</span><i>Enter →</i>'),
('<b>Digital &amp; Logiciels →</b><span>Sites web, logiciels sur mesure, assistants IA, automatisations</span><i>Entrer →</i>','<b>Digital &amp; Software →</b><span>Websites, custom software, AI assistants, automation</span><i>Enter →</i>'),
('Glissez ou touchez pour choisir votre univers','Swipe or tap to choose your universe'),
('Faites tourner le studio, puis entrez par une porte · <a href="#intro" id="replay" style="color:var(--yel)">Revoir l\'intro</a>','Spin the studio, then walk through a door · <a href="#intro" id="replay" style="color:var(--yel)">Replay intro</a>'),
('aria-label="Porte précédente"','aria-label="Previous door"'),('aria-label="Porte suivante"','aria-label="Next door"'),
# catalogues
('aria-label="Catalogues"','aria-label="Catalogues"'),('<h2>Nos catalogues</h2><p>Repartez avec toutes nos formules et nos tarifs.</p>','<h2>Our catalogues</h2><p>Take all our packages and prices with you.</p>'),
('>Catalogue WhatsApp<','>WhatsApp catalogue<'),('>Catalogue complet (PDF)<','>Full catalogue (PDF, French)<'),('>Catalogue express (PDF)<','>Quick catalogue (PDF, French)<'),
# devis
('aria-label="Demande de devis"','aria-label="Quote request"'),('<h2>Demande de <span>devis</span></h2>','<h2>Request a <span>quote</span></h2>'),
("Remplissez ces quelques informations puis choisissez WhatsApp ou e-mail : votre demande s'ouvre déjà rédigée, il ne vous reste qu'à l'envoyer. Nous vous répondons avec votre devis.","Fill in these few details, then choose WhatsApp or e-mail: your request opens already written, you just have to send it. We reply with your quote."),
('aria-label="Disponibilités"','aria-label="Availability"'),('aria-label="Mois précédent"','aria-label="Previous month"'),('aria-label="Mois suivant"','aria-label="Next month"'),
('<li><i class="l1"></i>Tout le matériel est disponible</li><li><i class="l2"></i>Une partie du matériel est réservée, il en reste de disponible</li><li><i class="l3"></i>Complet : plus aucun matériel disponible</li><li><i class="l4"></i>Fermé (lundi) ou date passée</li>','<li><i class="l1"></i>All equipment available</li><li><i class="l2"></i>Some equipment booked, some still available</li><li><i class="l3"></i>Fully booked: no equipment left</li><li><i class="l4"></i>Closed (Monday) or past date</li>'),
('Cliquez sur une date pour voir le détail par appareil.','Tap a date to see availability for each device.'),
('<b>Type de prestation *</b>','<b>Service *</b>'),('<b>Forfait (durée incluse) *</b>','<b>Package (duration included) *</b>'),('<b>Date de l\'événement *</b>','<b>Event date *</b>'),
('<h3>Vérifie si ta date est disponible</h3>','<h3>Check if your date is available</h3>'),
("Un créneau réservé peut laisser libre une autre heure de la journée : précise ton horaire dans la demande.","A booked slot may leave another time of the day free: state your time in the request."),
('<b>Heure de début *</b>','<b>Start time *</b>'),('<b>Lieu de l\'événement *</b>','<b>Event venue *</b>'),('placeholder="Commune, salle, adresse…"','placeholder="Town, venue, address…"'),
('<b>Type d\'événement</b><select name="event"><option value="">Choisir…</option><option>Mariage</option><option>Anniversaire</option><option>Soirée privée</option><option>Événement d\'entreprise</option><option>Baptême / communion</option><option>Festival / événement public</option><option>Autre</option></select>',
 '<b>Type of event</b><select name="event"><option value="">Choose…</option><option>Wedding</option><option>Birthday</option><option>Private party</option><option>Corporate event</option><option>Christening / communion</option><option>Festival / public event</option><option>Other</option></select>'),
('<b>Nom et prénom *</b><input name="nom" autocomplete="name" placeholder="À qui adresser le devis"','<b>Full name *</b><input name="nom" autocomplete="name" placeholder="Who the quote is for"'),
('<b>Adresse e-mail *</b>','<b>E-mail address *</b>'),('<b>Téléphone mobile *</b>','<b>Mobile phone *</b>'),
('Je souhaite des impressions de photos supplémentaires (25 photos 47,50 € · 50 photos 95 € · 100 photos 190 €)','I would like extra photo prints (25 photos €47.50 · 50 photos €95 · 100 photos €190)'),
('<b>Votre message</b><textarea name="msg" placeholder="Nombre d\'invités, thème, questions… Pour une vidéo IA, décrivez votre projet ici."','<b>Your message</b><textarea name="msg" placeholder="Number of guests, theme, questions… For an AI video, describe your project here."'),
('<li>Un acompte est obligatoire pour bloquer votre date et votre créneau</li><li>Fermé le lundi</li><li>Tarifs différents pour les réservations groupées et les événementiels (partenariat)</li>','<li>A deposit is required to secure your date and time slot</li><li>Closed on Mondays</li><li>Special rates for group bookings and event partners</li>'),
('>Envoyer ma demande sur WhatsApp<','>Send my request on WhatsApp<'),('>Envoyer ma demande par e-mail<','>Send my request by e-mail<'),
# projet
('aria-label="Parlez-nous de votre projet"','aria-label="Tell us about your project"'),('<h2>Parlez-nous de votre <span>projet</span></h2>','<h2>Tell us about your <span>project</span></h2>'),
("Site web, logiciel, assistant IA ou automatisation : décrivez votre besoin en quelques lignes, puis choisissez WhatsApp ou e-mail. Votre demande s'ouvre déjà rédigée, nous vous répondons avec une proposition et un devis.","Website, software, AI assistant or automation: describe what you need in a few lines, then choose WhatsApp or e-mail. Your request opens already written, and we reply with a proposal and a quote."),
('<b>Type de projet *</b>','<b>Project type *</b>'),('<b>Votre activité</b><input name="activite" placeholder="Restaurant, artisan, office de tourisme, association…"','<b>Your business</b><input name="activite" placeholder="Restaurant, craftsman, tourist office, association…"'),
('<b>Nom et prénom *</b><input name="nom" autocomplete="name" required>','<b>Full name *</b><input name="nom" autocomplete="name" required>'),
('<b>Société / structure</b>','<b>Company / organisation</b>'),
('<b>Délai souhaité</b><select name="delai"><option value="">Choisir…</option><option>Dès que possible</option><option>Dans le mois</option><option>Dans les 3 mois</option><option>Pas encore défini</option></select>','<b>Timeframe</b><select name="delai"><option value="">Choose…</option><option>As soon as possible</option><option>Within a month</option><option>Within 3 months</option><option>Not decided yet</option></select>'),
('<b>Vous avez déjà…</b><select name="existant"><option value="">Choisir…</option><option>Rien, on part de zéro</option><option>Un logo et des photos</option><option>Un site à refaire</option><option>Un nom de domaine</option></select>','<b>You already have…</b><select name="existant"><option value="">Choose…</option><option>Nothing, starting from scratch</option><option>A logo and photos</option><option>A website to redo</option><option>A domain name</option></select>'),
('<b>Votre projet *</b><textarea name="msg" required placeholder="Ce que vous voulez faire, pour qui, les pages ou les fonctions souhaitées, des exemples de sites qui vous plaisent…"','<b>Your project *</b><textarea name="msg" required placeholder="What you want to do, for whom, the pages or features you need, examples of websites you like…"'),
('<li>Premier échange et devis gratuits</li><li>Le site, le domaine et les accès restent à votre nom</li><li>Entretien et mises à jour possibles par abonnement mensuel</li>','<li>First call and quote are free</li><li>The website, domain and access stay in your name</li><li>Maintenance and updates available as a monthly plan</li>'),
('>Envoyer mon projet sur WhatsApp<','>Send my project on WhatsApp<'),('>Envoyer mon projet par e-mail<','>Send my project by e-mail<'),
# seo section
('aria-label="Nos prestations"','aria-label="Our services"'),
('<h2>Animation événementielle, création IA et développement web en Martinique, Guadeloupe et Saint-Martin</h2>','<h2>Event entertainment, AI creation and web development in Martinique, Guadeloupe, Saint-Martin and worldwide</h2>'),
('<h3>Videobooth 360 pour vos événements</h3><p>Location de videobooth et de plateforme vidéo 360 en Martinique et en Guadeloupe : la Big360 (jusqu\'à 6 personnes) et la Little360 (2 personnes). Bras motorisé, vidéos ralenties d\'environ 15 secondes, partage immédiat par QR code. Forfaits de 1 h à 3 h, dès 200 €.</p>',
 '<h3>360 video booth for your events</h3><p>360 video booth and platform rental in Martinique and Guadeloupe: the Big360 (up to 6 people) and the Little360 (2 people). Motorised arm, slow-motion videos of about 15 seconds, instant sharing by QR code. Packages from 1 to 3 hours, from €200.</p>'),
('<h3>Photobooth miroir et Mini-booth</h3><p>Photobooth miroir noir ou blanc et Mini-booth pour mariage, anniversaire, baptême, soirée privée ou événement d\'entreprise. Impression photo instantanée sur place ou formule 100 % numérique. Forfaits de 100 à 400 photos.</p>',
 '<h3>Mirror photo booth and Mini-booth</h3><p>Black or white mirror photo booth and Mini-booth for weddings, birthdays, christenings, private parties or corporate events. Instant on-site prints or a 100% digital option. Packages from 100 to 400 photos.</p>'),
('<h3>Photographe et vidéaste</h3><p>Photographe événementiel, vidéaste et montage vidéo pour vos événements, vos réseaux sociaux et votre entreprise. Mise en valeur immobilière avec photos, vidéo et visite virtuelle 360°.</p>',
 '<h3>Photographer and videographer</h3><p>Event photographer, videographer and video editing for your events, social media and business. Real estate photos, video and 360° virtual tours.</p>'),
("<h3>Création de sites web et logiciels avec l'IA</h3><p>Création de sites internet en Martinique et à distance : site vitrine, site premium avec photos et vidéos, site avec catalogue ou réservations. Développement de logiciels et d'applications sur mesure, assistants IA et chatbots pour les entreprises et les collectivités, automatisations. Site, domaine et accès au nom du client.</p>",
 "<h3>Websites and software built with AI</h3><p>Website creation in Martinique and remotely: showcase site, premium site with photos and video, site with a catalogue or bookings. Custom software and apps, AI assistants and chatbots for businesses and public bodies, automation. Website, domain and access in the client's name.</p>"),
('<h3>IA en Martinique : vidéos et images IA</h3><p>Studio d\'intelligence artificielle en Martinique : création de vidéos IA, images IA, publicités, clips, personnages et visuels sur mesure pour les entreprises et les marques, en Martinique, en Guadeloupe et partout dans le monde. Projet simple dès 90 € la minute.</p>',
 '<h3>AI videos and images</h3><p>Artificial intelligence studio: AI videos, AI images, ads, music videos, characters and custom visuals for businesses and brands, worldwide. Simple project from €90 per minute.</p>'),
('Devis gratuit et disponibilités en ligne · Téléphone et WhatsApp +596 696 96 89 84 · 360fwi972@gmail.com','Free quote and online availability · Phone and WhatsApp +596 696 96 89 84 · 360fwi972@gmail.com'),
# footer
('<h3>Parlons de votre projet</h3>','<h3>Let\'s talk about your project</h3>'),('Réservations et devis sur WhatsApp : réponse rapide, formules et disponibilités.','Bookings and quotes on WhatsApp: fast reply, packages and availability.'),
('>Demander un devis</a><a class="btn ghost" href="tel:+596696968984">Appeler le +596 696 96 89 84</a><a class="btn wa" id="footWa" href="#">Écrire sur WhatsApp</a>','>Request a quote</a><a class="btn ghost" href="tel:+596696968984">Call +596 696 96 89 84</a><a class="btn wa" id="footWa" href="#">Message on WhatsApp</a>'),
('<li>Téléphone et WhatsApp : <b>+596 696 96 89 84</b></li><li>E-mail : ','<li>Phone and WhatsApp: <b>+596 696 96 89 84</b></li><li>E-mail: '),
('<h3>Bon à savoir</h3><ul><li>Acompte de 50 % · date et créneau validés au préalable · solde avant la prestation (particuliers)</li><li>Annulation 7 jours ou plus avant : 50 % de l\'acompte remboursé · moins de 7 jours : non remboursé</li><li>Prévoir une prise électrique, un stationnement proche et un espace sec et couvert (environ 200 kg de matériel)</li></ul>',
 '<h3>Good to know</h3><ul><li>50% deposit · date and time slot confirmed beforehand · balance before the event (private clients)</li><li>Cancellation 7 days or more before: 50% of the deposit refunded · less than 7 days: not refunded</li><li>Please provide a power outlet, nearby parking and a dry, covered space (about 200 kg of equipment)</li></ul>'),
('<h3>Où</h3><ul><li>Événements : Martinique, Guadeloupe, Saint-Martin</li><li>Production IA, sites web et logiciels : partout dans le monde</li></ul>','<h3>Where</h3><ul><li>Events: Martinique, Guadeloupe, Saint-Martin</li><li>AI production, websites and software: worldwide</li></ul>'),
('<h3>Suivez-nous</h3>','<h3>Follow us</h3>'),('>Catalogue WhatsApp</a></li>','>WhatsApp catalogue</a></li>'),
('>Mentions légales et confidentialité</a>','>Legal notice and privacy (French)</a>'),
# JS
("const wa=t=>","const wa=t=>"),
("tag:'Vidéos 360 au ralenti'","tag:'Slow-motion 360 videos'"),("title:'La salle <span>360</span>'","title:'The <span>360</span> room'"),
("text:\"Vos invités montent sur la plateforme, la caméra tourne autour d'eux au ralenti et vos vidéos 360 sont prêtes à partager en quelques secondes. Livraison, installation et animation incluses.\"","text:\"Your guests step onto the platform, the camera circles them in slow motion and your 360 videos are ready to share in seconds. Delivery, setup and hosting included.\""),
("p:'Ø 1,15 m · 5 à 6 personnes. Bras motorisé, vidéo d\\'environ 15 s, partage par QR code.'","p:'Ø 1.15 m · 5 to 6 people. Motorised arm, about 15 s per video, QR code sharing.'"),
("p:'Ø 80 cm · 2 personnes maximum. Idéale pour les espaces plus intimes.'","p:'Ø 80 cm · 2 people max. Ideal for smaller spaces.'"),
("tag:'Mini-booth et photobooths miroir'","tag:'Mini-booth and mirror photo booths'"),("title:'La salle <span>Photobooth</span>'","title:'The <span>Photo booth</span> room'"),
("text:\"Des photobooths qui font sourire tout le monde : écran tactile, animations personnalisées, impression instantanée ou photos envoyées directement sur les smartphones.\"","text:\"Photo booths that make everyone smile: touch screen, custom animations, instant prints or photos sent straight to smartphones.\""),
("p:'Photos imprimées sur place.'","p:'Photos printed on site.'"),("p:'Le miroir interactif, photos de plain-pied.'","p:'The interactive mirror, full-length photos.'"),("p:'Grand miroir lumineux, photos de plain-pied.'","p:'Large illuminated mirror, full-length photos.'"),
("{h:'Mini-booth 100 % numérique',img:'card-minibooth',p:'Aucune impression papier : fichiers numériques, QR code si Wi-Fi.',rows:[['2 heures','175 €'],['3 heures','225 €'],['4 heures','285 €']]}","{h:'Mini-booth 100% digital',img:'card-minibooth',p:'No paper prints: digital files, QR code if Wi-Fi is available.',rows:[['2 hours','€175'],['3 hours','€225'],['4 hours','€285']]}"),
("{h:'Impression de photos',p:'Tirages supplémentaires de vos photos.',rows:[['25 photos','47,50 €'],['50 photos','95 €'],['100 photos','190 €']]}","{h:'Photo prints',p:'Extra prints of your photos.',rows:[['25 photos','€47.50'],['50 photos','€95'],['100 photos','€190']]}"),
("tag:'Vidéos, pubs et images IA'","tag:'AI videos, ads and images'"),("title:'La salle <span>IA</span>'","title:'The <span>AI</span> room'"),
("text:\"Publicités, films courts, personnages, clips : nous imaginons et produisons vos vidéos IA avec un vrai regard de vidéaste. Plusieurs de nos créations ont dépassé les 100 000 vues.\"","text:\"Ads, short films, characters, music videos: we imagine and produce your AI videos with a true filmmaker's eye. Several of our creations have passed 100,000 views.\""),
("{h:'Projet simple',p:'Image IA, vidéo IA ou montage pour les réseaux sociaux.',rows:[['Par minute','dès 90 €']]}","{h:'Simple project',p:'AI image, AI video or social media edit.',rows:[['Per minute','from €90']]}"),
("{h:'Projet intermédiaire',p:'Personnages, plusieurs scènes, script, voix off.',rows:[['Par minute','150 à 250 €']]}","{h:'Intermediate project',p:'Characters, several scenes, script, voice-over.',rows:[['Per minute','€150 to €250']]}"),
("{h:'Projet avancé',p:'Publicité ou clip ambitieux, rendu cinéma.',rows:[['Par minute','250 à 500 € et plus']]}","{h:'Advanced project',p:'Ambitious ad or music video, cinematic finish.',rows:[['Per minute','€250 to €500 and more']]}"),
("{h:'Images IA et projets spécifiques',p:'Visuels, affiches, personnages, créations sur mesure.',rows:[['Tarif','sur devis']]}","{h:'AI images and special projects',p:'Visuals, posters, characters, custom creations.',rows:[['Price','on quote']]}"),
("name:'Salle Production',c:'#ffffff',icon:'prod',tag:'Photo, vidéo, immobilier'","name:'Salle Production',c:'#ffffff',icon:'prod',tag:'Photo, video, real estate'"),
("title:'La salle <span>Production</span>'","title:'The <span>Production</span> room'"),
("text:\"Photographes, tournage, montage et mise en valeur de biens immobiliers, jusqu'à la visite virtuelle 360°.\"","text:\"Photographers, filming, editing and real estate showcases, up to 360° virtual tours.\""),
("{h:'Photographe',p:'Notre réseau de photographes partenaires.',rows:[['Par heure','90 €']]}","{h:'Photographer',p:'Our network of partner photographers.',rows:[['Per hour','€90']]}"),
("{h:'Vidéaste et montage',p:'Tournage et montage de vos vidéos.',rows:[['Montage, par minute','75 €'],['Rush, par heure','100 €']]}","{h:'Videographer and editing',p:'Filming and editing of your videos.',rows:[['Editing, per minute','€75'],['Footage, per hour','€100']]}"),
("{h:'Immobilier',p:'Photos et vidéos qui mettent votre bien en valeur, visite virtuelle 360° possible.',rows:[['Essentielle','150 €'],['Pro','220 €'],['Premium','300 €']]}","{h:'Real estate',p:'Photos and videos that showcase your property, 360° virtual tour available.',rows:[['Essential','€150'],['Pro','€220'],['Premium','€300']]}"),
("tag:'Sites vitrines et sur mesure'","tag:'Showcase and custom websites'"),("title:'La salle <span>Sites web</span>'","title:'The <span>Websites</span> room'"),
("text:\"Des sites rapides, beaux sur téléphone et bien référencés sur Google, sans abonnement de plateforme : vous payez votre site, puis seulement votre nom de domaine. Le site, le domaine et les accès restent à votre nom.\"","text:\"Fast websites that look great on phones and rank well on Google, with no platform subscription: you pay for your site, then only your domain name. The website, domain and access stay in your name.\""),
("{h:'Page unique',p:'Votre carte de visite en ligne : présentation, services, contact WhatsApp et e-mail, plan d\\'accès, référencement de base.',rows:[['Création','dès 490 €']]}","{h:'One-page site',p:'Your online business card: presentation, services, WhatsApp and e-mail contact, map, basic SEO.',rows:[['Creation','from €490']]}"),
("{h:'Site vitrine',p:'3 à 6 pages, formulaire de devis, référencement Google, fiche Google Business, mentions légales.',rows:[['Création','dès 990 €']]}","{h:'Showcase website',p:'3 to 6 pages, quote form, Google SEO, Google Business profile, legal notice.',rows:[['Creation','from €990']]}"),
("{h:'Vitrine premium',p:'Design sur mesure, photos et vidéo de présentation tournées par nos soins, deux langues, agenda de disponibilités.',rows:[['Création','dès 2 000 €']]}","{h:'Premium showcase',p:'Custom design, photos and presentation video shot by us, two languages, availability calendar.',rows:[['Creation','from €2,000']]}"),
("{h:'Site avec catalogue ou réservations',p:'Produits, menu, biens ou prestations, avec un espace pour modifier vous-même vos contenus.',rows:[['Création','dès 2 500 €']]}","{h:'Website with catalogue or bookings',p:'Products, menu, properties or services, with a space to edit your content yourself.',rows:[['Creation','from €2,500']]}"),
("{h:'Boutique en ligne',p:'Montée sur une plateforme de paiement spécialisée, pour des paiements sûrs.',rows:[['Création','sur devis']]}","{h:'Online shop',p:'Built on a specialised payment platform for secure payments.',rows:[['Creation','on quote']]}"),
("{h:'Entretien du site',p:'Sauvegardes, nom de domaine, vérifications et vos petites modifications chaque mois.',rows:[['Essentiel','29 € / mois'],['Pro','dès 79 € / mois'],['Sans abonnement','50 € / heure']]}","{h:'Website maintenance',p:'Backups, domain name, checks and your small changes every month.',rows:[['Essential','€29 / month'],['Pro','from €79 / month'],['No plan','€50 / hour']]}"),
("tag:'Applis et outils sur mesure'","tag:'Custom apps and tools'"),("title:'La salle <span>Logiciels</span>'","title:'The <span>Software</span> room'"),
("text:\"Des logiciels et des applications conçus avec l'IA pour votre entreprise : un outil qui fait gagner du temps, une appli pour vos clients ou une expérience interactive pour vos événements. Nous construisons, testons et sécurisons avant toute mise en ligne.\"","text:\"Software and apps built with AI for your business: a tool that saves time, an app for your customers or an interactive experience for your events. We build, test and secure everything before it goes live.\""),
("{h:'Outil métier sur mesure',p:'Gestion, suivi, devis, planning : l\\'outil qui colle exactement à votre façon de travailler.',rows:[['Tarif','sur devis']]}","{h:'Custom business tool',p:'Management, tracking, quotes, scheduling: the tool that fits exactly how you work.',rows:[['Price','on quote']]}"),
("{h:'Application pour vos clients',p:'Réservation, fidélité, catalogue, espace client : une appli à votre marque.',rows:[['Tarif','sur devis']]}","{h:'App for your customers',p:'Bookings, loyalty, catalogue, customer area: an app with your brand.',rows:[['Price','on quote']]}"),
("{h:'Expérience interactive',p:'Jeux, bornes et animations connectées pour vos événements et vos lieux.',rows:[['Tarif','sur devis']]}","{h:'Interactive experience',p:'Games, kiosks and connected activities for your events and venues.',rows:[['Price','on quote']]}"),
("tag:'Assistants IA et automatisations'","tag:'AI assistants and automation'"),("title:'La salle <span>Assistants IA</span>'","title:'The <span>AI assistants</span> room'"),
("text:\"Une IA qui connaît votre activité et votre territoire : elle répond à vos clients ou à vos visiteurs en plusieurs langues, 24 h sur 24, avec des informations tenues à jour automatiquement. Pour les entreprises, les offices de tourisme et les collectivités.\"","text:\"An AI that knows your business and your area: it answers your customers or visitors in several languages, 24/7, with information kept up to date automatically. For businesses, tourist offices and public bodies.\""),
("{h:'Chatbot pour votre site',p:'Répond aux questions de vos clients à partir de vos informations, et vous transmet les demandes.',rows:[['Tarif','sur devis']]}","{h:'Chatbot for your website',p:'Answers your customers\\' questions from your information and forwards requests to you.',rows:[['Price','on quote']]}"),
("{h:'Assistant IA sur mesure',p:'Guide touristique multilingue, accueil, information : sur le web, sur téléphone ou sur borne.',rows:[['Tarif','sur devis']]}","{h:'Custom AI assistant',p:'Multilingual tourist guide, reception, information: on the web, on phones or on kiosks.',rows:[['Price','on quote']]}"),
("{h:'Automatisations',p:'Réponses, relances, devis, publications : les tâches répétitives faites automatiquement.',rows:[['Tarif','sur devis']]}","{h:'Automation',p:'Replies, follow-ups, quotes, posts: repetitive tasks done automatically.',rows:[['Price','on quote']]}"),
# EXTRA steps
("[['Montez','Vos invités montent sur la plateforme, seuls ou en groupe.'],['Ça tourne','Le bras motorisé fait le tour à 360° et filme au ralenti.'],['Récupérez','Les vidéos 360 sont prêtes en quelques secondes, avec musique et habillage.'],['Partagez','Un QR code et vos invités les postent tout de suite.']]",
 "[['Step up','Your guests step onto the platform, alone or in a group.'],['It spins','The motorised arm circles 360° and films in slow motion.'],['Get it','The 360 videos are ready in seconds, with music and branding.'],['Share','One QR code and your guests post them right away.']]"),
("[['Posez','Écran tactile et animations guident vos invités.'],['Flash','Photo de plain-pied, cadre personnalisé à votre événement.'],['Repartez','Impression instantanée ou envoi direct sur les téléphones.']]",
 "[['Pose','A touch screen and animations guide your guests.'],['Flash','Full-length photo with a frame customised for your event.'],['Take it home','Instant print or sent straight to phones.']]"),
("[['Votre idée','Vous nous expliquez votre projet, votre message, votre public.'],['La création','Écriture, personnages, images et vidéos générées par IA.'],['Le rendu','Montage, son et finitions de vidéaste professionnel.']]",
 "[['Your idea','You tell us about your project, your message, your audience.'],['Creation','Writing, characters, AI-generated images and videos.'],['Final cut','Editing, sound and professional finishing.']]"),
("[['On échange','Votre activité, vos clients, ce que le site doit leur faire faire.'],['La maquette','Une première version en ligne en quelques jours, que vous commentez.'],['Les finitions','Textes, photos, vidéo, référencement Google, mentions légales.'],['En ligne','Votre site à votre nom, et nous restons là pour le faire vivre.']]",
 "[['We talk','Your business, your customers, what the site should get them to do.'],['The mock-up','A first version online within days, for your feedback.'],['Finishing','Texts, photos, video, Google SEO, legal notice.'],['Live','Your website in your name, and we stay on to keep it alive.']]"),
("{src:'media/web-360fwi.jpg',cap:'<b>360fwi972.com</b> · studio à portes, agenda de disponibilités en direct, demande de devis'},{src:'media/web-360fwi-mobile.jpg',cap:'<b>360fwi972.com</b> · version téléphone'}",
 "{src:'media/web-360fwi.jpg',cap:'<b>360fwi972.com</b> · studio with doors, live availability calendar, quote request'},{src:'media/web-360fwi-mobile.jpg',cap:'<b>360fwi972.com</b> · mobile version'}"),
("[['Le besoin','Vous nous montrez comment vous travaillez aujourd\\'hui.'],['Le prototype','Une première version à tester rapidement.'],['Les tests','Sécurité vérifiée avant toute mise en ligne.'],['La livraison','Prise en main, accès à votre nom, suivi.']]",
 "[['The need','You show us how you work today.'],['Prototype','A first version to test quickly.'],['Testing','Security checked before anything goes live.'],['Delivery','Hands-on training, access in your name, follow-up.']]"),
("[['Vos données','Vos informations, vos lieux, vos réponses habituelles.'],['L\\'assistant','Une IA qui répond avec vos mots, en plusieurs langues.'],['Toujours à jour','Les informations sont mises à jour automatiquement.']]",
 "[['Your data','Your information, your places, your usual answers.'],['The assistant','An AI that answers in your words, in several languages.'],['Always up to date','Information is updated automatically.']]"),
# captions
("cap:'Vidéo 360 au ralenti'","cap:'Slow-motion 360 video'"),("cap:'Plateforme 360 en terrasse'","cap:'360 platform on a terrace'"),("cap:'Plateforme 360 en extérieur'","cap:'360 platform outdoors'"),
("cap:'Anniversaire · plateforme 360'","cap:'Birthday · 360 platform'"),("cap:'Plateforme 360 au bord de la piscine'","cap:'360 platform by the pool'"),("cap:'Plateforme 360 en plein air'","cap:'360 platform in the open air'"),
("cap:'Installation 360 en salle'","cap:'Indoor 360 setup'"),("cap:'Bacchafestival · stand Karibea'","cap:'Bacchafestival · Karibea stand'"),("cap:'Carnaval · vidéo 360 Orange'","cap:'Carnival · Orange 360 video'"),("cap:'Plateforme 360 sur un bateau'","cap:'360 platform on a boat'"),
("cap:'Le Mini-booth'","cap:'The Mini-booth'"),("cap:'Le Photobooth noir'","cap:'The black photo booth'"),("cap:'Le Photobooth blanc'","cap:'The white photo booth'"),
("cap:'Photobooth noir · Saint-Valentin'","cap:'Black photo booth · Valentine\\'s Day'"),("cap:'Photobooth noir · les invités posent'","cap:'Black photo booth · guests posing'"),("cap:'Photobooth noir en soirée'","cap:'Black photo booth at a party'"),
("cap:'Photobooth blanc'","cap:'White photo booth'"),("cap:'Photobooth blanc en soirée'","cap:'White photo booth at a party'"),("cap:'Photobooth noir en extérieur'","cap:'Black photo booth outdoors'"),
("cap:'Du jouet à la voiture · IA'","cap:'From toy to car · AI'"),("cap:'Shooting mode · IA'","cap:'Fashion shoot · AI'"),("cap:'Pub SAGA Caraïbes · IA'","cap:'SAGA Caraïbes ad · AI'"),("cap:'La méthode Justin'","cap:'The Justin method'"),
("cap:'Pub IA · Mada Mix'","cap:'AI ad · Mada Mix'"),("cap:'Carte animée IA'","cap:'AI animated map'"),("cap:'Villa IA'","cap:'AI villa'"),("cap:'Fusée IA'","cap:'AI rocket'"),("cap:'Personnage IA'","cap:'AI character'"),("cap:'Création IA'","cap:'AI creation'"),
("cap:'Pub SAGA Caraïbes'","cap:'SAGA Caraïbes ad'"),("cap:'La Boudinière · montage'","cap:'La Boudinière · edit'"),("cap:'Mariage'","cap:'Wedding'"),("cap:'Immobilier'","cap:'Real estate'"),
# templates
("<div class=\"slide ph\">Exemple ${i}<br>vidéo à venir</div>","<div class=\"slide ph\">Example ${i}<br>video coming soon</div>"),
("<h3>En images</h3>","<h3>Gallery</h3>"),('aria-label="Précédent"','aria-label="Previous"'),('aria-label="Suivant"','aria-label="Next"'),
(">Nos réalisations</h3>",">Our work</h3>"),(">Comment ça marche</h3>",">How it works</h3>"),(">Nos formules</h3>",">Our packages</h3>"),
("<span class=\"go\">Entrer →</span>","<span class=\"go\">Enter →</span>"),("← Retour au studio","← Back to the studio"),
("'Parler de mon projet':'Demander un devis'","'Discuss my project':'Request a quote'"),
("'Prix de départ, hors options. Chaque projet fait l\\'objet d\\'un devis gratuit.':'Tarifs identiques à notre catalogue WhatsApp Business.'","'Starting prices, options extra. Every project gets a free quote.':'Same prices as our WhatsApp Business catalogue.'"),
("wa('Bonjour 360°FWI !')","wa('Hello 360°FWI!')"),("wa('Bonjour 360°FWI, j\\'aimerais un devis.')","wa('Hello 360°FWI, I would like a quote.')"),
# HERO dict
("pv:['Vidéos 360, photobooths, photo, vidéo et <em>créations IA</em>','Animations pour vos événements, productions vidéo et créations IA pour vos marques. Entrez dans le studio : chaque porte ouvre une salle avec ses exemples et ses formules.']",
 "pv:['360 videos, photo booths, photo, video and <em>AI creations</em>','Entertainment for your events, video production and AI creations for your brands. Step into the studio: each door opens a room with examples and packages.']"),
("dig:['Sites web, logiciels et <em>assistants IA</em> sur mesure','Des outils numériques conçus avec l\\'intelligence artificielle pour les entreprises, les indépendants et les collectivités. Entrez par une porte : chaque salle présente nos offres et nos réalisations.']",
 "dig:['Custom websites, software and <em>AI assistants</em>','Digital tools built with artificial intelligence for businesses, freelancers and public bodies. Walk through a door: each room shows our offers and our work.']"),
("g.fillText(cid==='gen'?'Génération en cours…':'Assistant IA · en ligne',","g.fillText(cid==='gen'?'Generating…':'AI assistant · online',"),
# devis JS
("'<option value=\"\">Choisir…</option>'+ROOMS.filter(r=>r.u==='pv')","'<option value=\"\">Choose…</option>'+ROOMS.filter(r=>r.u==='pv')"),
("'<option>Autre / à préciser</option>':'<option value=\"\">Choisissez d\\'abord la prestation</option>'","'<option>Other / to be specified</option>':'<option value=\"\">Choose a service first</option>'"),
("'Nous sommes fermés le lundi : choisissez une autre date ou précisez-le dans votre message.'","'We are closed on Mondays: choose another date or mention it in your message.'"),
("toLocaleDateString('fr-FR',{weekday:'long',day:'numeric',month:'long',year:'numeric'})","toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric'})"),
("['Bonjour 360FWI, voici ma demande de devis :','','• Prestation : '+c.h,'• Forfait : '+v('forfait'),'• Date : '+dt,'• Heure de début : '+v('heure'),'• Lieu : '+v('lieu')]","['Hello 360FWI, here is my quote request:','','• Service: '+c.h,'• Package: '+v('forfait'),'• Date: '+dt,'• Start time: '+v('heure'),'• Venue: '+v('lieu')]"),
("L.push('• Type d\\'événement : '+v('event'))","L.push('• Type of event: '+v('event'))"),("L.push('• Impressions de photos supplémentaires : oui')","L.push('• Extra photo prints: yes')"),
("L.push('','• Nom et prénom : '+v('nom'),'• Téléphone mobile : '+v('tel'),'• E-mail : '+v('email'));\n  if(v('msg'))L.push('','Message : '+v('msg'));","L.push('','• Name: '+v('nom'),'• Mobile: '+v('tel'),'• E-mail: '+v('email'));\n  if(v('msg'))L.push('','Message: '+v('msg'));"),
("encodeURIComponent('Demande de devis – '+c.h+' – '+dt)","encodeURIComponent('Quote request – '+c.h+' – '+dt)"),(".replace('Bonjour 360FWI,','Bonjour 360FWI,')",""),
# projet JS
("'<option value=\"\">Choisir…</option>'+ROOMS.filter(r=>r.u==='dig')","'<option value=\"\">Choose…</option>'+ROOMS.filter(r=>r.u==='dig')"),("'<option>Autre / je ne sais pas encore</option>'","'<option>Other / not sure yet</option>'"),
("['Bonjour 360FWI, voici mon projet :','','• Type de projet : '+v('type')]","['Hello 360FWI, here is my project:','','• Project type: '+v('type')]"),
("L.push('• Activité : '+v('activite'))","L.push('• Business: '+v('activite'))"),("L.push('• Société / structure : '+v('societe'))","L.push('• Company: '+v('societe'))"),
("L.push('• Délai souhaité : '+v('delai'))","L.push('• Timeframe: '+v('delai'))"),("L.push('• Déjà en place : '+v('existant'))","L.push('• Already have: '+v('existant'))"),
("L.push('','• Nom et prénom : '+v('nom'),'• Téléphone mobile : '+v('tel'),'• E-mail : '+v('email'),'','Projet : '+v('msg'))","L.push('','• Name: '+v('nom'),'• Mobile: '+v('tel'),'• E-mail: '+v('email'),'','Project: '+v('msg'))"),
("encodeURIComponent('Projet digital – '+v('type'))","encodeURIComponent('Digital project – '+v('type'))"),
# dispo JS
("' · réservé '","' · booked '"),("' · disponible'+(nc.length?' (à confirmer)':'')","' · available'+(nc.length?' (to be confirmed)':'')"),("'Autre prestation ce jour-là · '","'Other booking that day · '"),
("toLocaleDateString('fr-FR',{month:'long',year:'numeric'})","toLocaleDateString('en-GB',{month:'long',year:'numeric'})"),("['L','M','M','J','V','S','D']","['M','T','W','T','F','S','S']"),
("'<small>fermé</small>","'<small>closed</small>"),("'complet':e.n?'partiellement réservé':'disponible'","'fully booked':e.n?'partly booked':'available'"),
("d.toLocaleDateString('fr-FR',{day:'numeric',month:'long'})","d.toLocaleDateString('en-GB',{day:'numeric',month:'long'})"),
]
miss=[]
for a,b in T:
    if a in s: s=s.replace(a,b)
    else: miss.append(a[:80])
# room names shown on doors: 'Salle X' -> strip in doors; names also used in optgroups via replace('Salle ','')
for fr,en in [("name:'Salle 360'","name:'Salle 360'")]: pass
s=s.replace(".replace('Salle ','')",".replace('Salle ','').replace('Sites web','Websites').replace('Logiciels','Software').replace('Assistants IA','AI assistants').replace('IA','AI').replace('Photobooth','Photo booth')")
s=s.replace('aria-label="${r.name}"','aria-label="${r.name.replace(\'Salle \',\'\')} room"')
# meta description + json-ld description (english)
s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="360°FWI: event entertainment in Martinique, Guadeloupe and Saint-Martin (360 video booth Big360 and Little360, mirror photo booth, Mini-booth), photo and video, AI videos and images, websites, custom software and AI assistants for businesses worldwide. Online quote, WhatsApp +596 696 96 89 84.">',s,count=1)
# paths
for a,b in [('src="media/','src="../media/'),("'media/","'../media/"),('href="docs/','href="../docs/'),('href="favicon.png"','href="../favicon.png"'),("DISPO_URL='dispo.json'","DISPO_URL='../dispo.json'"),('href="mentions-legales.html"','href="../mentions-legales.html"'),('src="media/${k.img}','src="../media/${k.img}')]:
    s=s.replace(a,b)
s=s.replace('src="../media/${k.img}','src="../media/${k.img}')
s=s.replace('<img class="dev" src="media/','<img class="dev" src="../media/')
import os; os.makedirs('/home/claude/360fwi/en',exist_ok=True)
open(dst,'w',encoding='utf-8').write(s)
print('missing',len(miss)); [print(' -',m) for m in miss]
