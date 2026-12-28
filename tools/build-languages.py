"""
BUILD THE LANGUAGE VERSIONS OF THE MARCIANA SITE
------------------------------------------------
The English pages (index.html, services.html, portfolio.html, about.html)
are the originals. This script makes the French, Spanish and Dutch copies
in the folders fr/, es/ and nl/.

When you change an English text:
  1. change it in the English page
  2. change the same English text in TRANSLATIONS below and update the
     French, Spanish and Dutch versions
  3. run this script again in Git Bash:   python tools/build-languages.py
"""

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ["index.html", "services.html", "portfolio.html", "about.html", "reviews.html"]
LANGS = ["fr", "es", "nl"]
LANG_NAMES = {"en": "English", "fr": "Français", "es": "Español", "nl": "Nederlands"}

# English text -> (French, Spanish, Dutch)
TRANSLATIONS = {
    # ---------- head ----------
    "Marciana is a digital marketing agency that helps businesses like construction and renovation companies get more clients with Facebook and Instagram ads, social media and lead generation.": (
        "Marciana est une agence de marketing digital qui aide les entreprises comme les sociétés de construction et de rénovation à trouver plus de clients grâce aux publicités Facebook et Instagram, aux réseaux sociaux et à la génération de prospects.",
        "Marciana es una agencia de marketing digital que ayuda a empresas como constructoras y empresas de reformas a conseguir más clientes con anuncios en Facebook e Instagram, redes sociales y generación de clientes potenciales.",
        "Marciana is een digitaal marketingbureau dat bedrijven zoals bouw- en renovatiebedrijven helpt aan meer klanten met Facebook- en Instagram-advertenties, social media en leadgeneratie."),
    "Marciana | Digital Marketing Agency": ("Marciana | Agence de marketing digital", "Marciana | Agencia de marketing digital", "Marciana | Digitaal marketingbureau"),
    "Discover Marciana's services: Facebook and Instagram ads, social media marketing, lead generation, campaign management and digital marketing strategy.": (
        "Découvrez les services de Marciana : publicités Facebook et Instagram, marketing sur les réseaux sociaux, génération de prospects, gestion de campagnes et stratégie de marketing digital.",
        "Descubre los servicios de Marciana: anuncios en Facebook e Instagram, marketing en redes sociales, generación de clientes potenciales, gestión de campañas y estrategia de marketing digital.",
        "Ontdek de diensten van Marciana: Facebook- en Instagram-advertenties, socialemediamarketing, leadgeneratie, campagnebeheer en digitale marketingstrategie."),
    "Services | Marciana": ("Services | Marciana", "Servicios | Marciana", "Diensten | Marciana"),
    "Concept campaigns by Marciana, a digital marketing agency for construction, renovation and property businesses.": (
        "Des campagnes concept par Marciana, agence de marketing digital pour les entreprises de construction, de rénovation et de promotion immobilière.",
        "Campañas de ejemplo de Marciana, agencia de marketing digital para empresas de construcción, reformas y promoción inmobiliaria.",
        "Conceptcampagnes van Marciana, een digitaal marketingbureau voor bouw-, renovatie- en vastgoedbedrijven."),
    "Our work | Marciana": ("Nos réalisations | Marciana", "Nuestro trabajo | Marciana", "Ons werk | Marciana"),
    "Learn about Marciana, a digital marketing agency that helps businesses get more clients with honest, targeted marketing.": (
        "Découvrez Marciana, une agence de marketing digital qui aide les entreprises à trouver plus de clients grâce à un marketing honnête et ciblé.",
        "Conoce Marciana, una agencia de marketing digital que ayuda a las empresas a conseguir más clientes con un marketing honesto y bien dirigido.",
        "Leer Marciana kennen, een digitaal marketingbureau dat bedrijven aan meer klanten helpt met eerlijke, gerichte marketing."),
    "About | Marciana": ("À propos | Marciana", "Sobre nosotros | Marciana", "Over ons | Marciana"),

    # ---------- menu ----------
    "Marciana logo": ("Logo de Marciana", "Logotipo de Marciana", "Logo van Marciana"),
    "Home": ("Accueil", "Inicio", "Home"),
    "Services": ("Services", "Servicios", "Diensten"),
    "Our work": ("Nos réalisations", "Nuestro trabajo", "Ons werk"),
    "About": ("À propos", "Sobre nosotros", "Over ons"),
    "Contact": ("Contact", "Contacto", "Contact"),

    # ---------- home: hero ----------
    "Marketing for builders and renovators": ("Le marketing pour les pros du bâtiment et de la rénovation", "Marketing para empresas de construcción y reformas", "Marketing voor bouwers en renovateurs"),
    "You do great work. We make sure people see it.": ("Vous faites du beau travail. Nous faisons en sorte qu'on le voie.", "Tú haces un gran trabajo. Nosotros hacemos que la gente lo vea.", "Jij levert topwerk. Wij zorgen dat mensen het zien."),
    "Marciana runs Facebook and Instagram ads for construction and renovation companies. You keep building, we bring you people who actually want a quote.": (
        "Marciana gère les publicités Facebook et Instagram des entreprises de construction et de rénovation. Vous continuez à bâtir, nous vous amenons des gens qui veulent vraiment un devis.",
        "Marciana gestiona anuncios de Facebook e Instagram para empresas de construcción y reformas. Tú sigues construyendo y nosotros te traemos personas que de verdad quieren un presupuesto.",
        "Marciana beheert Facebook- en Instagram-advertenties voor bouw- en renovatiebedrijven. Jij blijft bouwen, wij brengen je mensen die echt een offerte willen."),
    "Let's talk": ("Parlons-en", "Hablemos", "Laten we praten"),
    "See what we do": ("Voir ce que nous faisons", "Mira lo que hacemos", "Bekijk wat we doen"),
    "A team working together around a laptop in a bright office": ("Une équipe qui travaille ensemble autour d'un ordinateur portable dans un bureau lumineux", "Un equipo trabajando juntos alrededor de un portátil en una oficina luminosa", "Een team dat samenwerkt rond een laptop in een licht kantoor"),

    # ---------- home: services ----------
    "Our services": ("Nos services", "Nuestros servicios", "Onze diensten"),
    "Pick one thing, or let us take care of all of it.": ("Choisissez un service, ou laissez-nous tout gérer.", "Elige un servicio o deja que nos encarguemos de todo.", "Kies één dienst, of laat ons alles regelen."),
    "Facebook & Instagram ads": ("Publicités Facebook et Instagram", "Anuncios en Facebook e Instagram", "Facebook- en Instagram-advertenties"),
    "Ads that reach people nearby who are already thinking about a project.": ("Des publicités qui touchent les gens près de chez vous qui pensent déjà à un projet.", "Anuncios que llegan a personas cercanas que ya están pensando en un proyecto.", "Advertenties die mensen in de buurt bereiken die al aan een project denken."),
    "Learn more": ("En savoir plus", "Más información", "Meer weten"),
    "Social media marketing": ("Marketing sur les réseaux sociaux", "Marketing en redes sociales", "Socialemediamarketing"),
    "Regular posts of your real work, so people trust you before they even call.": ("Des publications régulières de vos vrais chantiers, pour qu'on vous fasse confiance avant même d'appeler.", "Publicaciones regulares de tus trabajos reales, para que la gente confíe en ti antes incluso de llamar.", "Regelmatige posts van je echte werk, zodat mensen je vertrouwen nog voor ze bellen."),
    "Lead generation": ("Génération de prospects", "Generación de clientes potenciales", "Leadgeneratie"),
    "We turn clicks into names, numbers and quote requests.": ("Nous transformons les clics en noms, numéros et demandes de devis.", "Convertimos los clics en nombres, números y solicitudes de presupuesto.", "Wij maken van klikken namen, nummers en offerteaanvragen."),
    "Campaign management": ("Gestion de campagnes", "Gestión de campañas", "Campagnebeheer"),
    "We check your ads every week and fix what isn't working.": ("Nous vérifions vos publicités chaque semaine et corrigeons ce qui ne marche pas.", "Revisamos tus anuncios cada semana y arreglamos lo que no funciona.", "We controleren je advertenties elke week en verbeteren wat niet werkt."),
    "Digital marketing strategy": ("Stratégie de marketing digital", "Estrategia de marketing digital", "Digitale marketingstrategie"),
    "A simple plan: who to reach, where, and how much to spend.": ("Un plan simple : qui toucher, où, et combien dépenser.", "Un plan sencillo: a quién llegar, dónde y cuánto gastar.", "Een eenvoudig plan: wie je bereikt, waar en hoeveel je uitgeeft."),
    "See all services": ("Voir tous les services", "Ver todos los servicios", "Bekijk alle diensten"),

    # ---------- home: how we work ----------
    "How we work": ("Notre méthode", "Cómo trabajamos", "Hoe we werken"),
    "Nothing complicated. Just four steps.": ("Rien de compliqué. Juste quatre étapes.", "Nada complicado. Solo cuatro pasos.", "Niets ingewikkelds. Gewoon vier stappen."),
    "We talk": ("On discute", "Hablamos", "We praten"),
    "We ask about your business, your clients and what has (or hasn't) worked so far.": ("Nous vous posons des questions sur votre entreprise, vos clients et ce qui a (ou n'a pas) marché jusqu'ici.", "Te preguntamos por tu negocio, tus clientes y lo que ha funcionado (o no) hasta ahora.", "We vragen naar je bedrijf, je klanten en wat tot nu toe wel (of niet) werkte."),
    "We plan": ("On planifie", "Planificamos", "We plannen"),
    "You get a clear plan in plain English, with a budget you agree on.": ("Vous recevez un plan clair, en mots simples, avec un budget que vous validez.", "Recibes un plan claro, en palabras sencillas, con un presupuesto que tú apruebas.", "Je krijgt een duidelijk plan in gewone taal, met een budget waar jij mee instemt."),
    "We launch": ("On lance", "Lanzamos", "We lanceren"),
    "Your ads go live and start reaching the right people.": ("Vos publicités sont mises en ligne et commencent à toucher les bonnes personnes.", "Tus anuncios se publican y empiezan a llegar a las personas adecuadas.", "Je advertenties gaan live en bereiken de juiste mensen."),
    "We improve": ("On améliore", "Mejoramos", "We verbeteren"),
    "Every week we look at the numbers and make it better.": ("Chaque semaine, nous regardons les chiffres et nous améliorons.", "Cada semana miramos los números y lo mejoramos.", "Elke week bekijken we de cijfers en maken we het beter."),

    # ---------- home: why ----------
    "Why work with us?": ("Pourquoi travailler avec nous ?", "¿Por qué trabajar con nosotros?", "Waarom met ons werken?"),
    "We only target people who could actually hire you": ("Nous ciblons uniquement les gens qui pourraient vraiment faire appel à vous", "Solo nos dirigimos a personas que de verdad podrían contratarte", "We richten ons alleen op mensen die je echt kunnen inhuren"),
    "Ideas made for your business, not copied": ("Des idées pensées pour votre entreprise, pas copiées", "Ideas pensadas para tu negocio, no copiadas", "Ideeën voor jouw bedrijf, niet gekopieerd"),
    "Decisions based on numbers, not guesses": ("Des décisions fondées sur les chiffres, pas sur des suppositions", "Decisiones basadas en números, no en suposiciones", "Beslissingen op basis van cijfers, niet van gokwerk"),
    "You always see where your money goes": ("Vous voyez toujours où va votre argent", "Siempre ves adónde va tu dinero", "Je ziet altijd waar je geld naartoe gaat"),

    # ---------- home: inside ----------
    "Inside Marciana": ("Dans les coulisses de Marciana", "Dentro de Marciana", "Binnen bij Marciana"),
    "Team planning a marketing strategy on a laptop": ("Équipe qui prépare une stratégie marketing sur un ordinateur portable", "Equipo planificando una estrategia de marketing en un portátil", "Team dat een marketingstrategie plant op een laptop"),
    "Surveyor measuring on a construction site": ("Géomètre qui prend des mesures sur un chantier", "Topógrafo midiendo en una obra", "Landmeter die metingen doet op een bouwplaats"),
    "Coworkers working together around a table in a bright office": ("Collègues qui travaillent ensemble autour d'une table dans un bureau lumineux", "Compañeros trabajando juntos alrededor de una mesa en una oficina luminosa", "Collega's die samenwerken aan een tafel in een licht kantoor"),
    "Two workers discussing plans on a construction site": ("Deux ouvriers qui discutent des plans sur un chantier", "Dos trabajadores comentando planos en una obra", "Twee bouwvakkers die plannen bespreken op een bouwplaats"),
    "Team meeting with coffee and notes": ("Réunion d'équipe avec café et notes", "Reunión de equipo con café y notas", "Teamoverleg met koffie en notities"),

    # ---------- home: contact form ----------
    "Tell us a bit about your business. We'll get back to you within two working days.": ("Parlez-nous un peu de votre entreprise. Nous vous répondrons sous deux jours ouvrables.", "Cuéntanos un poco sobre tu negocio. Te responderemos en un plazo de dos días laborables.", "Vertel ons iets over je bedrijf. We nemen binnen twee werkdagen contact met je op."),
    "Smiling team talking together in a bright office": ("Équipe souriante qui discute dans un bureau lumineux", "Equipo sonriente conversando en una oficina luminosa", "Lachend team in gesprek in een licht kantoor"),
    "First name": ("Prénom", "Nombre", "Voornaam"),
    "Last name": ("Nom", "Apellido", "Achternaam"),
    "Other name": ("Autre prénom", "Segundo nombre", "Tweede voornaam"),
    "(optional)": ("(facultatif)", "(opcional)", "(optioneel)"),
    "Email": ("E-mail", "Correo electrónico", "E-mail"),
    "Phone number": ("Numéro de téléphone", "Número de teléfono", "Telefoonnummer"),
    "What do you need help with?": ("Pour quoi avez-vous besoin d'aide ?", "¿Con qué necesitas ayuda?", "Waarmee kunnen we je helpen?"),
    "Choose a service": ("Choisissez un service", "Elige un servicio", "Kies een dienst"),
    "Not sure yet": ("Je ne sais pas encore", "Aún no lo sé", "Weet ik nog niet"),
    "Other": ("Autre", "Otro", "Anders"),
    "What service are you looking for?": ("Quel service recherchez-vous ?", "¿Qué servicio buscas?", "Welke dienst zoek je?"),
    "Type what you need": ("Écrivez ce dont vous avez besoin", "Escribe lo que necesitas", "Typ wat je nodig hebt"),
    "Tell us a bit more": ("Dites-nous-en un peu plus", "Cuéntanos un poco más", "Vertel ons wat meer"),
    "For example: I run a renovation company in London and want more kitchen projects.": ("Par exemple : je dirige une entreprise de rénovation à Londres et je veux plus de projets de cuisine.", "Por ejemplo: tengo una empresa de reformas en Londres y quiero más proyectos de cocinas.", "Bijvoorbeeld: ik heb een renovatiebedrijf in Londen en wil meer keukenprojecten."),
    "Send message": ("Envoyer le message", "Enviar mensaje", "Bericht versturen"),

    # ---------- footer ----------
    "Marciana on Instagram": ("Marciana sur Instagram", "Marciana en Instagram", "Marciana op Instagram"),
    "Marciana on LinkedIn": ("Marciana sur LinkedIn", "Marciana en LinkedIn", "Marciana op LinkedIn"),
    "Marciana on Facebook": ("Marciana sur Facebook", "Marciana en Facebook", "Marciana op Facebook"),
    "© 2027 Marciana. All rights reserved. Photos from": ("© 2027 Marciana. Tous droits réservés. Photos de", "© 2027 Marciana. Todos los derechos reservados. Fotos de", "© 2027 Marciana. Alle rechten voorbehouden. Foto's van"),
    "© 2027 Marciana. All rights reserved.": ("© 2027 Marciana. Tous droits réservés.", "© 2027 Marciana. Todos los derechos reservados.", "© 2027 Marciana. Alle rechten voorbehouden."),

    # ---------- services page ----------
    "What we can do for you": ("Ce que nous pouvons faire pour vous", "Lo que podemos hacer por ti", "Wat we voor je kunnen doen"),
    "Here's everything we offer, explained without the marketing jargon.": ("Voici tout ce que nous proposons, expliqué sans jargon marketing.", "Aquí tienes todo lo que ofrecemos, explicado sin jerga de marketing.", "Hier is alles wat we aanbieden, uitgelegd zonder marketingjargon."),
    "Imagine a homeowner scrolling at night, thinking about a new kitchen. The next thing they see is your latest project, with a button to ask you for a quote. That is what good ads do: they put your work in front of the right people, at the right moment.": (
        "Imaginez un propriétaire qui fait défiler son téléphone le soir en pensant à une nouvelle cuisine. Juste après, il voit votre dernier projet, avec un bouton pour vous demander un devis. C'est ça, une bonne publicité : elle montre votre travail aux bonnes personnes, au bon moment.",
        "Imagina a un propietario que, por la noche, desliza el móvil pensando en una cocina nueva. Lo siguiente que ve es tu último proyecto, con un botón para pedirte presupuesto. Eso es lo que hace un buen anuncio: muestra tu trabajo a las personas adecuadas, en el momento adecuado.",
        "Stel je een huiseigenaar voor die 's avonds door zijn telefoon scrolt en aan een nieuwe keuken denkt. Het volgende wat hij ziet, is jouw nieuwste project, met een knop om een offerte aan te vragen. Dat doen goede advertenties: ze laten je werk zien aan de juiste mensen, op het juiste moment."),
    "What we do": ("Ce que nous faisons", "Lo que hacemos", "Wat we doen"),
    "Find the people in your area who need your services": ("Trouver les gens de votre région qui ont besoin de vos services", "Encontrar a las personas de tu zona que necesitan tus servicios", "De mensen in jouw regio vinden die jouw diensten nodig hebben"),
    "Create eye-catching ads with your best photos and videos": ("Créer des publicités accrocheuses avec vos meilleures photos et vidéos", "Crear anuncios llamativos con tus mejores fotos y vídeos", "Opvallende advertenties maken met je beste foto's en video's"),
    "Set a budget that fits your business": ("Fixer un budget adapté à votre entreprise", "Fijar un presupuesto que se ajuste a tu negocio", "Een budget bepalen dat bij je bedrijf past"),
    "Test different versions to see what works best": ("Tester différentes versions pour voir ce qui marche le mieux", "Probar distintas versiones para ver qué funciona mejor", "Verschillende versies testen om te zien wat het best werkt"),
    "What you get:": ("Ce que vous obtenez :", "Lo que obtienes:", "Wat je krijgt:"),
    "more people who know your name and ask for your services.": ("plus de gens qui connaissent votre nom et font appel à vos services.", "más personas que conocen tu nombre y piden tus servicios.", "meer mensen die je naam kennen en om je diensten vragen."),
    "Your social media is often the first place a client checks before calling you. A page that is empty or out of date makes people doubt. A page full of finished projects and happy moments makes them trust you before you even meet.": (
        "Vos réseaux sociaux sont souvent le premier endroit qu'un client regarde avant de vous appeler. Une page vide ou pas à jour fait douter. Une page pleine de projets terminés et de beaux moments inspire confiance avant même la première rencontre.",
        "Tus redes sociales suelen ser lo primero que mira un cliente antes de llamarte. Una página vacía o desactualizada genera dudas. Una página llena de proyectos terminados y momentos felices hace que confíen en ti antes incluso de conocerte.",
        "Je socialemediapagina is vaak het eerste wat een klant bekijkt voordat hij belt. Een lege of verouderde pagina doet twijfelen. Een pagina vol afgeronde projecten en mooie momenten zorgt dat mensen je vertrouwen nog voor jullie elkaar ontmoeten."),
    "Plan a posting calendar so your page stays active": ("Planifier un calendrier de publications pour que votre page reste active", "Planificar un calendario de publicaciones para que tu página siga activa", "Een postingkalender plannen zodat je pagina actief blijft"),
    "Turn your projects into before and after posts, reels and stories": ("Transformer vos projets en publications avant/après, reels et stories", "Convertir tus proyectos en publicaciones de antes y después, reels y stories", "Je projecten omzetten in voor-en-na-posts, reels en stories"),
    "Write clear captions that show your skill and personality": ("Rédiger des légendes claires qui montrent votre savoir-faire et votre personnalité", "Escribir textos claros que muestren tu talento y tu personalidad", "Duidelijke bijschriften schrijven die je vakmanschap en persoonlijkheid laten zien"),
    "Keep your brand look the same on every post": ("Garder la même image de marque sur chaque publication", "Mantener la misma imagen de marca en cada publicación", "Je merkstijl op elke post hetzelfde houden"),
    "a professional online image that builds trust every day.": ("une image professionnelle en ligne qui inspire confiance chaque jour.", "una imagen profesional en internet que genera confianza cada día.", "een professionele online uitstraling die elke dag vertrouwen opbouwt."),
    "Likes are nice, but they don't pay the bills. Lead generation is about turning interest into real conversations: names, phone numbers and quote requests from people who really want to work with you.": (
        "Les likes, c'est sympa, mais ça ne paie pas les factures. La génération de prospects, c'est transformer l'intérêt en vraies conversations : des noms, des numéros et des demandes de devis de gens qui veulent vraiment travailler avec vous.",
        "Los «me gusta» están bien, pero no pagan las facturas. Generar clientes potenciales consiste en convertir el interés en conversaciones reales: nombres, teléfonos y solicitudes de presupuesto de personas que de verdad quieren trabajar contigo.",
        "Likes zijn leuk, maar ze betalen de rekeningen niet. Bij leadgeneratie draait het om interesse omzetten in echte gesprekken: namen, telefoonnummers en offerteaanvragen van mensen die echt met je willen werken."),
    "Build simple forms that ask the right questions": ("Créer des formulaires simples qui posent les bonnes questions", "Crear formularios sencillos que hagan las preguntas adecuadas", "Eenvoudige formulieren maken die de juiste vragen stellen"),
    "Create offers that make people take the next step": ("Créer des offres qui donnent envie de passer à l'étape suivante", "Crear ofertas que animen a dar el siguiente paso", "Aanbiedingen maken die mensen de volgende stap laten zetten"),
    "Send new leads straight to you, fast": ("Vous envoyer les nouveaux prospects directement, et vite", "Enviarte los nuevos contactos directamente y rápido", "Nieuwe leads snel en direct naar je sturen"),
    "Filter out people who aren't a good fit": ("Écarter les personnes qui ne correspondent pas", "Filtrar a las personas que no encajan", "Mensen eruit filteren die niet bij je passen"),
    "real quote requests from serious clients, not just followers.": ("de vraies demandes de devis de clients sérieux, pas seulement des abonnés.", "solicitudes de presupuesto reales de clientes serios, no solo seguidores.", "echte offerteaanvragen van serieuze klanten, niet alleen volgers."),
    "An ad that's launched and then forgotten is wasted money. We stay with your campaigns every week: watching the numbers, stopping what doesn't work and putting more power behind what does.": (
        "Une publicité lancée puis oubliée, c'est de l'argent gaspillé. Nous suivons vos campagnes chaque semaine : nous regardons les chiffres, nous arrêtons ce qui ne marche pas et nous misons davantage sur ce qui marche.",
        "Un anuncio que se lanza y luego se olvida es dinero perdido. Seguimos tus campañas cada semana: miramos los números, paramos lo que no funciona y damos más fuerza a lo que sí funciona.",
        "Een advertentie die gelanceerd en daarna vergeten wordt, is weggegooid geld. We volgen je campagnes elke week: we bekijken de cijfers, stoppen wat niet werkt en zetten meer kracht achter wat wel werkt."),
    "Set up and launch your campaigns": ("Configurer et lancer vos campagnes", "Configurar y lanzar tus campañas", "Je campagnes opzetten en lanceren"),
    "Check the results every week": ("Vérifier les résultats chaque semaine", "Revisar los resultados cada semana", "Elke week de resultaten controleren"),
    "Adjust targeting, budget and ads when needed": ("Ajuster le ciblage, le budget et les publicités si nécessaire", "Ajustar la segmentación, el presupuesto y los anuncios cuando haga falta", "Doelgroep, budget en advertenties aanpassen waar nodig"),
    "Keep your spending under control": ("Garder vos dépenses sous contrôle", "Mantener tus gastos bajo control", "Je uitgaven onder controle houden"),
    "campaigns that keep getting better, and a budget that works harder.": ("des campagnes qui s'améliorent sans cesse, et un budget qui travaille davantage pour vous.", "campañas que mejoran sin parar y un presupuesto que rinde más.", "campagnes die steeds beter worden, en een budget dat harder voor je werkt."),
    "Before you spend anything, you need a plan. We look at your business, your clients and your competitors, and map out the clearest road from where you are now to where you want to be.": (
        "Avant de dépenser quoi que ce soit, il vous faut un plan. Nous étudions votre entreprise, vos clients et vos concurrents, et nous traçons le chemin le plus clair entre là où vous êtes et là où vous voulez aller.",
        "Antes de gastar nada, necesitas un plan. Analizamos tu negocio, tus clientes y tu competencia, y trazamos el camino más claro desde donde estás hasta donde quieres llegar.",
        "Voordat je iets uitgeeft, heb je een plan nodig. We kijken naar je bedrijf, je klanten en je concurrenten, en stippelen de duidelijkste route uit van waar je nu staat naar waar je naartoe wilt."),
    "Get to know your business and your goals": ("Apprendre à connaître votre entreprise et vos objectifs", "Conocer tu negocio y tus objetivos", "Je bedrijf en je doelen leren kennen"),
    "Look at what your competitors are doing": ("Regarder ce que font vos concurrents", "Ver lo que hace tu competencia", "Kijken wat je concurrenten doen"),
    "Choose the right channels for your clients": ("Choisir les bons canaux pour vos clients", "Elegir los canales adecuados para tus clientes", "De juiste kanalen kiezen voor je klanten"),
    "Write a clear, step by step marketing plan": ("Rédiger un plan marketing clair, étape par étape", "Redactar un plan de marketing claro, paso a paso", "Een duidelijk marketingplan schrijven, stap voor stap"),
    "a plan you understand, with clear goals and no guesswork.": ("un plan que vous comprenez, avec des objectifs clairs et sans approximation.", "un plan que entiendes, con objetivos claros y sin conjeturas.", "een plan dat je begrijpt, met duidelijke doelen en zonder giswerk."),
    "Not sure where to start?": ("Vous ne savez pas par où commencer ?", "¿No sabes por dónde empezar?", "Weet je niet waar je moet beginnen?"),
    "That's normal. Book a free call and we'll figure it out together.": ("C'est normal. Réservez un appel gratuit et nous trouverons ensemble.", "Es normal. Reserva una llamada gratuita y lo resolvemos juntos.", "Dat is normaal. Plan een gratis gesprek en we zoeken het samen uit."),
    "Book a free call": ("Réserver un appel gratuit", "Reserva una llamada gratuita", "Plan een gratis gesprek"),

    # ---------- our work page ----------
    "What we would do for you": ("Ce que nous ferions pour vous", "Lo que haríamos por ti", "Wat we voor je zouden doen"),
    "We're new, so we won't pretend to have a long list of clients. Instead, here are three examples of how we'd tackle a project like yours.": (
        "Nous sommes nouveaux, alors nous n'allons pas faire semblant d'avoir une longue liste de clients. Voici plutôt trois exemples de la façon dont nous aborderions un projet comme le vôtre.",
        "Somos nuevos, así que no vamos a fingir que tenemos una larga lista de clientes. En su lugar, aquí tienes tres ejemplos de cómo abordaríamos un proyecto como el tuyo.",
        "We zijn nieuw, dus we gaan niet doen alsof we een lange klantenlijst hebben. In plaats daarvan zie je hier drie voorbeelden van hoe we een project zoals het jouwe zouden aanpakken."),
    "Concept campaigns": ("Campagnes concept", "Campañas de ejemplo", "Conceptcampagnes"),
    "Just to be clear: these are examples, not real client results.": ("Pour être clair : ce sont des exemples, pas des résultats de vrais clients.", "Para que quede claro: son ejemplos, no resultados de clientes reales.", "Voor de duidelijkheid: dit zijn voorbeelden, geen resultaten van echte klanten."),
    "Concept example": ("Exemple concept", "Ejemplo", "Conceptvoorbeeld"),
    "Construction group": ("Groupe de construction", "Grupo constructor", "Bouwgroep"),
    "Goal:": ("Objectif :", "Objetivo:", "Doel:"),
    "more quote requests from homeowners and developers.": ("plus de demandes de devis de propriétaires et de promoteurs.", "más solicitudes de presupuesto de propietarios y promotores.", "meer offerteaanvragen van huiseigenaren en projectontwikkelaars."),
    "Idea:": ("Idée :", "Idea:", "Idee:"),
    'before, during and after photos of a build, with a "Request a free quote" form ad.': ("des photos avant, pendant et après un chantier, avec une publicité formulaire « Demander un devis gratuit ».", "fotos de antes, durante y después de una obra, con un anuncio de formulario «Pide un presupuesto gratis».", "foto's van voor, tijdens en na een bouwproject, met een formulieradvertentie 'Vraag een gratis offerte aan'."),
    "Channels:": ("Canaux :", "Canales:", "Kanalen:"),
    "Facebook and Instagram.": ("Facebook et Instagram.", "Facebook e Instagram.", "Facebook en Instagram."),
    "Renovation company": ("Entreprise de rénovation", "Empresa de reformas", "Renovatiebedrijf"),
    "more local renovation bookings.": ("plus de réservations de rénovation dans la région.", "más encargos de reformas en la zona.", "meer lokale renovatieopdrachten."),
    "before and after carousel posts and short videos of the process.": ("des publications carrousel avant/après et de courtes vidéos du chantier.", "publicaciones en carrusel de antes y después y vídeos cortos del proceso.", "carrouselposts van voor en na en korte video's van het proces."),
    "Instagram and Facebook.": ("Instagram et Facebook.", "Instagram y Facebook.", "Instagram en Facebook."),
    "Property developer": ("Promoteur immobilier", "Promotora inmobiliaria", "Projectontwikkelaar"),
    "more viewings for a new housing project.": ("plus de visites pour un nouveau programme immobilier.", "más visitas para una nueva promoción de viviendas.", "meer bezichtigingen voor een nieuw woonproject."),
    'elegant ads with 3D renders and a "Book a viewing" button for people looking in the area.': ("des publicités élégantes avec des rendus 3D et un bouton « Réserver une visite » pour les personnes qui cherchent dans le secteur.", "anuncios elegantes con renders en 3D y un botón «Reserva una visita» para quienes buscan en la zona.", "stijlvolle advertenties met 3D-beelden en een knop 'Plan een bezichtiging' voor mensen die in de buurt zoeken."),
    "Facebook, Instagram and LinkedIn.": ("Facebook, Instagram et LinkedIn.", "Facebook, Instagram y LinkedIn.", "Facebook, Instagram en LinkedIn."),
    "Want to be one of our first clients?": ("Envie de faire partie de nos premiers clients ?", "¿Quieres ser uno de nuestros primeros clientes?", "Wil je een van onze eerste klanten worden?"),
    "We're looking for our first few businesses to work with. You'd get a free strategy call and a launch price.": ("Nous cherchons nos premières entreprises partenaires. Vous bénéficierez d'un appel stratégique gratuit et d'un prix de lancement.", "Buscamos las primeras empresas con las que trabajar. Tendrías una llamada de estrategia gratuita y un precio de lanzamiento.", "We zoeken onze eerste bedrijven om mee samen te werken. Je krijgt een gratis strategiegesprek en een introductieprijs."),

    # ---------- our work page (new texts) ----------
    "Every business is different, so every campaign we build is too. Here's how we'd plan a campaign for three kinds of companies.": (
        "Chaque entreprise est différente, alors chaque campagne que nous créons l'est aussi. Voici comment nous planifierions une campagne pour trois types d'entreprises.",
        "Cada negocio es diferente, así que cada campaña que creamos también lo es. Así planificaríamos una campaña para tres tipos de empresas.",
        "Elk bedrijf is anders, dus elke campagne die we maken ook. Zo zouden we een campagne plannen voor drie soorten bedrijven."),
    "How we'd do it": ("Comment nous ferions", "Cómo lo haríamos", "Hoe we het zouden aanpakken"),
    "Three examples of how we plan a campaign.": ("Trois exemples de la façon dont nous planifions une campagne.", "Tres ejemplos de cómo planificamos una campaña.", "Drie voorbeelden van hoe we een campagne plannen."),
    "Example": ("Exemple", "Ejemplo", "Voorbeeld"),
    "Want a plan like this for your business?": ("Vous voulez un plan comme celui-ci pour votre entreprise ?", "¿Quieres un plan así para tu negocio?", "Wil je zo'n plan voor jouw bedrijf?"),
    "Book a free strategy call and we'll show you what we'd do for you.": ("Réservez un appel stratégique gratuit et nous vous montrerons ce que nous ferions pour vous.", "Reserva una llamada de estrategia gratuita y te mostraremos lo que haríamos por ti.", "Plan een gratis strategiegesprek en we laten je zien wat we voor je zouden doen."),

    # ---------- all types of businesses (new texts) ----------
    "Marciana is a digital marketing agency that helps businesses of all kinds get more clients with Facebook and Instagram ads, social media and lead generation.": (
        "Marciana est une agence de marketing digital qui aide toutes sortes d'entreprises à trouver plus de clients grâce aux publicités Facebook et Instagram, aux réseaux sociaux et à la génération de prospects.",
        "Marciana es una agencia de marketing digital que ayuda a todo tipo de negocios a conseguir más clientes con anuncios en Facebook e Instagram, redes sociales y generación de clientes potenciales.",
        "Marciana is een digitaal marketingbureau dat allerlei bedrijven helpt aan meer klanten met Facebook- en Instagram-advertenties, social media en leadgeneratie."),
    "Marketing for businesses that want to grow": ("Le marketing pour les entreprises qui veulent grandir", "Marketing para negocios que quieren crecer", "Marketing voor bedrijven die willen groeien"),
    "Marciana runs Facebook and Instagram ads for all kinds of businesses. You keep doing what you're good at, we bring you people who actually want to buy.": (
        "Marciana gère les publicités Facebook et Instagram de toutes sortes d'entreprises. Vous continuez à faire ce que vous faites de mieux, nous vous amenons des gens qui veulent vraiment acheter.",
        "Marciana gestiona anuncios de Facebook e Instagram para todo tipo de negocios. Tú sigues haciendo lo que mejor sabes hacer y nosotros te traemos personas que de verdad quieren comprar.",
        "Marciana beheert Facebook- en Instagram-advertenties voor allerlei soorten bedrijven. Jij blijft doen waar je goed in bent, wij brengen je mensen die echt willen kopen."),
    "For example: I run a hair salon in London and want more bookings.": (
        "Par exemple : j'ai un salon de coiffure à Londres et je veux plus de réservations.",
        "Por ejemplo: tengo una peluquería en Londres y quiero más reservas.",
        "Bijvoorbeeld: ik heb een kapsalon in Londen en wil meer boekingen."),
    "Imagine someone scrolling at night, looking for exactly what you offer. The next thing they see is your business, with a button to get in touch. That is what good ads do: they put your work in front of the right people, at the right moment.": (
        "Imaginez quelqu'un qui fait défiler son téléphone le soir, à la recherche exactement de ce que vous proposez. Juste après, il voit votre entreprise, avec un bouton pour vous contacter. C'est ça, une bonne publicité : elle montre votre travail aux bonnes personnes, au bon moment.",
        "Imagina a alguien que, por la noche, desliza el móvil buscando justo lo que tú ofreces. Lo siguiente que ve es tu negocio, con un botón para ponerse en contacto. Eso es lo que hace un buen anuncio: muestra tu trabajo a las personas adecuadas, en el momento adecuado.",
        "Stel je iemand voor die 's avonds door zijn telefoon scrolt, op zoek naar precies wat jij aanbiedt. Het volgende wat hij ziet, is jouw bedrijf, met een knop om contact op te nemen. Dat doen goede advertenties: ze laten je werk zien aan de juiste mensen, op het juiste moment."),
    "Example campaigns by Marciana, a digital marketing agency that helps businesses of all kinds get more clients.": (
        "Exemples de campagnes par Marciana, agence de marketing digital qui aide toutes sortes d'entreprises à trouver plus de clients.",
        "Ejemplos de campañas de Marciana, agencia de marketing digital que ayuda a todo tipo de negocios a conseguir más clientes.",
        "Voorbeeldcampagnes van Marciana, een digitaal marketingbureau dat allerlei bedrijven aan meer klanten helpt."),
    "Beauty salon": ("Salon de beauté", "Salón de belleza", "Schoonheidssalon"),
    "more bookings from new local clients.": ("plus de réservations de nouveaux clients du quartier.", "más reservas de nuevos clientes de la zona.", "meer boekingen van nieuwe klanten uit de buurt."),
    'short reels of real results and a "Book now" button.': ("de courts reels de vrais résultats et un bouton « Réserver ».", "reels cortos con resultados reales y un botón «Reserva ahora».", "korte reels van echte resultaten en een knop 'Nu boeken'."),
    "Local restaurant": ("Restaurant de quartier", "Restaurante local", "Lokaal restaurant"),
    "more tables filled on quiet weeknights.": ("plus de tables remplies les soirs de semaine calmes.", "más mesas llenas en las noches tranquilas entre semana.", "meer bezette tafels op rustige doordeweekse avonden."),
    "mouth-watering food videos and a weeknight offer shown to people nearby.": ("des vidéos de plats qui donnent faim et une offre en semaine montrée aux gens à proximité.", "vídeos de platos que abren el apetito y una oferta entre semana para la gente de la zona.", "video's van gerechten waar je trek van krijgt en een doordeweekse aanbieding voor mensen in de buurt."),
    "Facebook and Instagram.": ("Facebook et Instagram.", "Facebook e Instagram.", "Facebook en Instagram."),
    "A lot of businesses do brilliant work that nobody online ever sees. We want to change that.": (
        "Beaucoup d'entreprises font un travail brillant que personne ne voit en ligne. Nous voulons changer ça.",
        "Muchos negocios hacen un trabajo brillante que nadie ve en internet. Queremos cambiarlo.",
        "Veel bedrijven leveren prachtig werk dat online niemand ziet. Dat willen we veranderen."),

    # ---------- our work: find yours ----------
    'Find yours': ('Trouvez le vôtre', 'Encuentra el tuyo', 'Vind het jouwe'),
    "Don't see your business up there? No worries. Pick it here and see what we'd do for you.": ('Vous ne voyez pas votre entreprise plus haut ? Pas de souci. Choisissez-la ici et découvrez ce que nous ferions pour vous.', '¿No ves tu negocio arriba? No pasa nada. Elígelo aquí y mira lo que haríamos por ti.', 'Zie je jouw bedrijf hierboven niet staan? Geen probleem. Kies het hier en ontdek wat we voor je zouden doen.'),
    'What kind of business do you have?': ("Quel type d'entreprise avez-vous ?", '¿Qué tipo de negocio tienes?', 'Wat voor bedrijf heb je?'),
    'Choose your business': ('Choisissez votre entreprise', 'Elige tu negocio', 'Kies je bedrijf'),
    'Pick your business and your plan shows up right here.': ("Choisissez votre entreprise et votre plan s'affiche juste ici.", 'Elige tu negocio y tu plan aparece justo aquí.', 'Kies je bedrijf en je plan verschijnt meteen hier.'),
    'Instagram and TikTok.': ('Instagram et TikTok.', 'Instagram y TikTok.', 'Instagram en TikTok.'),
    'Instagram, TikTok and Facebook.': ('Instagram, TikTok et Facebook.', 'Instagram, TikTok y Facebook.', 'Instagram, TikTok en Facebook.'),
    'Goal': ('Objectif', 'Objetivo', 'Doel'),
    'Idea': ('Idée', 'Idea', 'Idee'),
    "Services we'd use": ('Les services que nous utiliserions', 'Los servicios que usaríamos', 'De diensten die we zouden inzetten'),
    'Channels': ('Canaux', 'Canales', 'Kanalen'),
    "We'll choose them together.": ('Nous les choisirons ensemble.', 'Los elegiremos juntos.', 'Die kiezen we samen.'),
    'I want this for my business': ('Je veux ça pour mon entreprise', 'Quiero esto para mi negocio', 'Dit wil ik voor mijn bedrijf'),
    'Dog groomer or pet sitter': ("Toiletteur ou garde d'animaux", 'Peluquería canina o cuidador de mascotas', 'Hondentrimmer of dierenoppas'),
    'More regular four-legged clients from your neighbourhood.': ('Plus de clients à quatre pattes réguliers dans votre quartier.', 'Más clientes de cuatro patas fijos en tu barrio.', 'Meer vaste viervoetige klanten uit je buurt.'),
    'Cute before and after grooming videos and a simple booking button for dog owners nearby.': ('Des vidéos avant/après de toilettage trop mignonnes et un bouton de réservation simple pour les propriétaires de chiens à proximité.', 'Vídeos adorables de antes y después del corte y un botón de reserva sencillo para dueños de perros cercanos.', "Schattige voor-en-na-video's van het trimmen en een eenvoudige boekingsknop voor hondenbaasjes in de buurt."),
    'Tattoo studio': ('Salon de tatouage', 'Estudio de tatuajes', 'Tattooshop'),
    'Your artists booked up, week after week.': ('Vos artistes complets, semaine après semaine.', 'Tus artistas con la agenda llena, semana tras semana.', 'Je artiesten volgeboekt, week na week.'),
    'Videos of fresh tattoos and the drawing process, with a quick form to share an idea and book a consultation.': ('Des vidéos de tatouages tout frais et du dessin en cours, avec un formulaire rapide pour partager une idée et réserver une consultation.', 'Vídeos de tatuajes recién hechos y del proceso de dibujo, con un formulario rápido para compartir una idea y reservar una consulta.', "Video's van verse tattoos en het tekenproces, met een snel formulier om een idee te delen en een consult te boeken."),
    'Wedding planner': ('Organisateur de mariages', 'Organizador de bodas', 'Weddingplanner'),
    'More couples asking for a first meeting.': ('Plus de couples qui demandent un premier rendez-vous.', 'Más parejas que piden una primera reunión.', 'Meer koppels die om een eerste gesprek vragen.'),
    'Dreamy photos and videos of real weddings, shown to newly engaged couples in your area.': ('Des photos et vidéos de rêve de vrais mariages, montrées aux couples tout juste fiancés de votre région.', 'Fotos y vídeos de ensueño de bodas reales, mostrados a parejas recién comprometidas de tu zona.', "Dromerige foto's en video's van echte bruiloften, getoond aan pas verloofde koppels in jouw regio."),
    'Driving school': ('Auto-école', 'Autoescuela', 'Rijschool'),
    'More students booking their first lesson.': ("Plus d'élèves qui réservent leur première leçon.", 'Más alumnos que reservan su primera clase.', 'Meer leerlingen die hun eerste les boeken.'),
    'Happy "I passed!" moments and a first lesson offer for young people nearby.': ("Des moments de joie « J'ai réussi ! » et une offre première leçon pour les jeunes à proximité.", 'Momentos felices de «¡He aprobado!» y una oferta de primera clase para jóvenes de la zona.', "Blije 'Ik ben geslaagd!'-momenten en een aanbieding voor de eerste les voor jongeren in de buurt."),
    'Escape room': ('Escape game', 'Escape room', 'Escaperoom'),
    'More groups booking, especially on weekdays.': ('Plus de groupes qui réservent, surtout en semaine.', 'Más grupos que reservan, sobre todo entre semana.', 'Meer groepen die boeken, vooral doordeweeks.'),
    'Short teaser videos of your rooms and offers for birthdays, friends and team outings.': ("De courtes vidéos teasers de vos salles et des offres pour les anniversaires, les amis et les sorties d'équipe.", 'Vídeos cortos de adelanto de tus salas y ofertas para cumpleaños, amigos y salidas de empresa.', "Korte teaservideo's van je kamers en aanbiedingen voor verjaardagen, vrienden en teamuitjes."),
    'Home cake maker': ('Pâtisserie à domicile', 'Repostería casera', 'Taartenmaker aan huis'),
    'More orders for birthdays, weddings and parties.': ('Plus de commandes pour les anniversaires, mariages et fêtes.', 'Más pedidos para cumpleaños, bodas y fiestas.', 'Meer bestellingen voor verjaardagen, bruiloften en feesten.'),
    'Close-up videos of your cakes being made, and an order form with the date of the party.': ('Des vidéos en gros plan de vos gâteaux en préparation, et un formulaire de commande avec la date de la fête.', 'Vídeos de cerca de tus tartas mientras las preparas y un formulario de pedido con la fecha de la fiesta.', "Close-upvideo's van je taarten terwijl je ze maakt, en een bestelformulier met de datum van het feest."),
    'Car detailing': ('Detailing automobile', 'Detallado de coches', 'Autodetailing'),
    'More cars booked in every week.': ('Plus de voitures réservées chaque semaine.', 'Más coches reservados cada semana.', "Elke week meer auto's ingepland."),
    'Satisfying before and after videos of dirty cars turning spotless, with a "Get a price" button.': ('Des vidéos avant/après satisfaisantes de voitures sales qui redeviennent impeccables, avec un bouton « Obtenir un prix ».', 'Vídeos satisfactorios de antes y después de coches sucios que quedan impecables, con un botón «Pide precio».', "Heerlijke voor-en-na-video's van vieze auto's die brandschoon worden, met een knop 'Vraag een prijs'."),
    'Removal company': ('Entreprise de déménagement', 'Empresa de mudanzas', 'Verhuisbedrijf'),
    'More moving jobs from people who are about to move.': ('Plus de déménagements de personnes sur le point de déménager.', 'Más mudanzas de personas que están a punto de mudarse.', 'Meer verhuisklussen van mensen die binnenkort verhuizen.'),
    'Ads for people looking at houses or flats, with a quick form to get a moving quote.': ('Des publicités pour les personnes qui cherchent une maison ou un appartement, avec un formulaire rapide pour obtenir un devis de déménagement.', 'Anuncios para personas que buscan casa o piso, con un formulario rápido para pedir presupuesto de mudanza.', 'Advertenties voor mensen die naar een huis of appartement zoeken, met een snel formulier voor een verhuisofferte.'),
    'Party and event rentals': ('Location pour fêtes et événements', 'Alquiler para fiestas y eventos', 'Verhuur voor feesten en evenementen'),
    'More bookings for birthdays, weddings and events.': ('Plus de réservations pour les anniversaires, mariages et événements.', 'Más reservas para cumpleaños, bodas y eventos.', 'Meer boekingen voor verjaardagen, bruiloften en evenementen.'),
    'Photos of your setups at real parties and a calendar to check which dates are still free.': ('Des photos de vos installations lors de vraies fêtes et un calendrier pour voir quelles dates sont encore libres.', 'Fotos de tus montajes en fiestas reales y un calendario para ver qué fechas siguen libres.', "Foto's van je opstellingen op echte feesten en een kalender om te zien welke data nog vrij zijn."),
    'Private tutor': ('Professeur particulier', 'Profesor particular', 'Bijlesdocent'),
    'More students, especially before exams.': ("Plus d'élèves, surtout avant les examens.", 'Más alumnos, sobre todo antes de los exámenes.', 'Meer leerlingen, vooral voor de examens.'),
    'Short tips videos that show how you teach, and a free first lesson for parents and students.': ("De courtes vidéos de conseils qui montrent votre façon d'enseigner, et un premier cours gratuit pour les parents et les élèves.", 'Vídeos cortos con consejos que muestran cómo enseñas y una primera clase gratis para padres y alumnos.', "Korte tipvideo's die laten zien hoe je lesgeeft, en een gratis eerste les voor ouders en leerlingen."),
    'Pest control': ('Lutte contre les nuisibles', 'Control de plagas', 'Ongediertebestrijding'),
    'More calls from people who need help, fast.': ("Plus d'appels de personnes qui ont besoin d'aide rapidement.", 'Más llamadas de personas que necesitan ayuda rápido.', 'Meer telefoontjes van mensen die snel hulp nodig hebben.'),
    'Clear ads shown to people nearby, with a big "Call us today" button.': ("Des publicités claires montrées aux gens à proximité, avec un grand bouton « Appelez-nous aujourd'hui ».", 'Anuncios claros para la gente de la zona, con un gran botón «Llámanos hoy».', "Duidelijke advertenties voor mensen in de buurt, met een grote knop 'Bel ons vandaag'."),
    'Solar panel installer': ('Installateur de panneaux solaires', 'Instalador de placas solares', 'Installateur van zonnepanelen'),
    'More homeowners asking for a free home check.': ('Plus de propriétaires qui demandent un bilan gratuit de leur maison.', 'Más propietarios que piden una revisión gratuita de su casa.', 'Meer huiseigenaren die een gratis woningcheck aanvragen.'),
    'Ads that show how much people can save on energy bills, with a form to book a free check.': ("Des publicités qui montrent combien les gens peuvent économiser sur leurs factures d'énergie, avec un formulaire pour réserver un bilan gratuit.", 'Anuncios que muestran cuánto puede ahorrar la gente en la factura de la luz, con un formulario para reservar una revisión gratuita.', 'Advertenties die laten zien hoeveel mensen kunnen besparen op hun energierekening, met een formulier om een gratis check te boeken.'),
    'Something else': ('Autre chose', 'Otra cosa', 'Iets anders'),
    "Whatever growing looks like for you, that's our goal too.": ("Quoi que grandir veuille dire pour vous, c'est aussi notre objectif.", 'Sea lo que sea crecer para ti, ese también es nuestro objetivo.', 'Wat groeien voor jou ook betekent, dat is ook ons doel.'),
    "Just tell us what you do, and we'll build a plan around your clients and your budget.": ('Dites-nous ce que vous faites, et nous construirons un plan autour de vos clients et de votre budget.', 'Cuéntanos a qué te dedicas y crearemos un plan según tus clientes y tu presupuesto.', 'Vertel ons wat je doet, en we maken een plan rond jouw klanten en je budget.'),

    # ---------- reviews page ----------
    'Reviews': ('Avis', 'Opiniones', 'Beoordelingen'),
    'Reviews | Marciana': ('Avis | Marciana', 'Opiniones | Marciana', 'Beoordelingen | Marciana'),
    'Read what clients say about Marciana and leave your own review of our digital marketing services.': ('Découvrez ce que les clients disent de Marciana et laissez votre propre avis sur nos services de marketing digital.', 'Lee lo que dicen los clientes de Marciana y deja tu propia opinión sobre nuestros servicios de marketing digital.', 'Lees wat klanten over Marciana zeggen en laat je eigen beoordeling achter over onze digitale marketingdiensten.'),
    'Tell us how we did': ("Dites-nous comment ça s'est passé", 'Cuéntanos qué tal lo hicimos', 'Vertel ons hoe we het deden'),
    "Worked with us? We'd love to hear how it went. Your words help us get better, and help other businesses find us.": ("Vous avez travaillé avec nous ? Nous aimerions savoir comment ça s'est passé. Vos mots nous aident à nous améliorer, et aident d'autres entreprises à nous trouver.", '¿Has trabajado con nosotros? Nos encantaría saber qué tal fue. Tus palabras nos ayudan a mejorar y ayudan a otros negocios a encontrarnos.', 'Met ons gewerkt? We horen graag hoe het ging. Jouw woorden helpen ons beter te worden, en helpen andere bedrijven ons te vinden.'),
    'What our clients say': ('Ce que disent nos clients', 'Lo que dicen nuestros clientes', 'Wat onze klanten zeggen'),
    'No reviews yet. Be one of the first to leave one! 💜': ("Pas encore d'avis. Soyez parmi les premiers à en laisser un ! 💜", 'Todavía no hay opiniones. ¡Sé de los primeros en dejar una! 💜', 'Nog geen beoordelingen. Wees een van de eersten! 💜'),
    'Leave a review': ('Laisser un avis', 'Deja tu opinión', 'Laat een beoordeling achter'),
    'It only takes a minute.': ("Ça ne prend qu'une minute.", 'Solo te llevará un minuto.', 'Het duurt maar een minuutje.'),
    'Your name': ('Votre nom', 'Tu nombre', 'Je naam'),
    'Business name': ("Nom de l'entreprise", 'Nombre del negocio', 'Bedrijfsnaam'),
    'Which service did we do for you?': ('Quel service avons-nous réalisé pour vous ?', '¿Qué servicio hicimos para ti?', 'Welke dienst hebben we voor je gedaan?'),
    'How many stars would you give us?': ("Combien d'étoiles nous donneriez-vous ?", '¿Cuántas estrellas nos darías?', 'Hoeveel sterren geef je ons?'),
    '1 star': ('1 étoile', '1 estrella', '1 ster'),
    '2 stars': ('2 étoiles', '2 estrellas', '2 sterren'),
    '3 stars': ('3 étoiles', '3 estrellas', '3 sterren'),
    '4 stars': ('4 étoiles', '4 estrellas', '4 sterren'),
    '5 stars': ('5 étoiles', '5 estrellas', '5 sterren'),
    'Your review': ('Votre avis', 'Tu opinión', 'Je beoordeling'),
    'What did you like? What could we do better?': ("Qu'avez-vous aimé ? Que pourrions-nous améliorer ?", '¿Qué te gustó? ¿Qué podríamos mejorar?', 'Wat vond je goed? Wat kunnen we beter doen?'),
    'How did you hear about us?': ('Comment avez-vous entendu parler de nous ?', '¿Cómo nos conociste?', 'Hoe heb je over ons gehoord?'),
    'Choose an answer': ('Choisissez une réponse', 'Elige una respuesta', 'Kies een antwoord'),
    'A friend or family member': ('Un ami ou un membre de la famille', 'Un amigo o un familiar', 'Een vriend of familielid'),
    'Someone I work with': ('Une personne avec qui je travaille', 'Alguien con quien trabajo', 'Iemand met wie ik werk'),
    'Where did you hear about us?': ('Où avez-vous entendu parler de nous ?', '¿Dónde nos conociste?', 'Waar heb je over ons gehoord?'),
    'Tell us where': ('Dites-nous où', 'Cuéntanos dónde', 'Vertel ons waar'),
    'Yes, you can show my review on the website (only with my first name and business name).': ('Oui, vous pouvez publier mon avis sur le site (seulement avec mon prénom et le nom de mon entreprise).', 'Sí, podéis mostrar mi opinión en la web (solo con mi nombre y el nombre de mi negocio).', 'Ja, jullie mogen mijn beoordeling op de website tonen (alleen met mijn voornaam en bedrijfsnaam).'),
    'Send review': ('Envoyer mon avis', 'Enviar opinión', 'Beoordeling versturen'),

    # ---------- about page ----------
    "About us": ("À propos de nous", "Sobre nosotros", "Over ons"),
    "Why Marciana exists": ("Pourquoi Marciana existe", "Por qué existe Marciana", "Waarom Marciana bestaat"),
    "A lot of builders and renovators do brilliant work that nobody online ever sees. We want to change that.": ("Beaucoup de professionnels du bâtiment et de la rénovation font un travail brillant que personne ne voit en ligne. Nous voulons changer ça.", "Muchas empresas de construcción y reformas hacen un trabajo brillante que nadie ve en internet. Queremos cambiarlo.", "Veel bouwers en renovateurs leveren prachtig werk dat online niemand ziet. Dat willen we veranderen."),
    "Our story": ("Notre histoire", "Nuestra historia", "Ons verhaal"),
    "It started with a simple thought: good businesses should be easy to find. Too often, a company does amazing work but its Facebook page hasn't been touched in months.": (
        "Tout est parti d'une idée simple : les bonnes entreprises devraient être faciles à trouver. Trop souvent, une entreprise fait un travail incroyable, mais sa page Facebook n'a pas bougé depuis des mois.",
        "Todo empezó con una idea sencilla: los buenos negocios deberían ser fáciles de encontrar. Demasiadas veces, una empresa hace un trabajo increíble, pero su página de Facebook lleva meses sin tocarse.",
        "Het begon met een simpele gedachte: goede bedrijven moeten makkelijk te vinden zijn. Te vaak levert een bedrijf geweldig werk, maar is de Facebookpagina al maanden niet bijgewerkt."),
    "So we keep it simple. We run your ads, post your real work and tell you honestly what's working, so you always know what you're paying for.": (
        "Alors nous restons simples. Nous gérons vos publicités, publions vos vrais chantiers et vous disons honnêtement ce qui fonctionne, pour que vous sachiez toujours ce que vous payez.",
        "Así que lo mantenemos sencillo. Gestionamos tus anuncios, publicamos tus trabajos reales y te decimos con sinceridad qué funciona, para que siempre sepas qué estás pagando.",
        "Dus houden we het simpel. We beheren je advertenties, posten je echte werk en vertellen je eerlijk wat werkt, zodat je altijd weet waar je voor betaalt."),
    "What matters to us": ("Ce qui compte pour nous", "Lo que nos importa", "Wat voor ons belangrijk is"),
    "Being honest, even when it's not what you want to hear": ("Être honnêtes, même quand ce n'est pas ce que vous voulez entendre", "Ser sinceros, aunque no sea lo que quieres oír", "Eerlijk zijn, ook als het niet is wat je wilt horen"),
    "Goals you can actually measure": ("Des objectifs vraiment mesurables", "Objetivos que de verdad puedes medir", "Doelen die je echt kunt meten"),
    "Results, not just likes": ("Des résultats, pas seulement des likes", "Resultados, no solo «me gusta»", "Resultaten, niet alleen likes"),
    "Fewer clients, more attention for each": ("Moins de clients, plus d'attention pour chacun", "Menos clientes, más atención para cada uno", "Minder klanten, meer aandacht voor iedereen"),
    "Want to chat?": ("Envie d'en parler ?", "¿Hablamos?", "Zin in een gesprek?"),
    "No pressure. Tell us about your business and we'll tell you honestly if we can help.": ("Sans pression. Parlez-nous de votre entreprise et nous vous dirons honnêtement si nous pouvons vous aider.", "Sin presión. Cuéntanos sobre tu negocio y te diremos con sinceridad si podemos ayudarte.", "Geen druk. Vertel ons over je bedrijf en we zeggen je eerlijk of we kunnen helpen."),
}


def page_link(page, from_lang, to_lang):
    """Link from a page in from_lang to the same page in to_lang."""
    prefix = "" if from_lang == "en" else "../"
    folder = "" if to_lang == "en" else to_lang + "/"
    return prefix + folder + page


def switcher(page, lang):
    """The EN | FR | ES | NL switcher for the menu."""
    links = []
    for code in ["en", "fr", "es", "nl"]:
        current = ' class="current" aria-current="true"' if code == lang else ""
        links.append(
            f'<a href="{page_link(page, lang, code)}" hreflang="{code}" lang="{code}" '
            f'title="{LANG_NAMES[code]}"{current}>{code.upper()}</a>'
        )
    return ('<li class="lang-switch" aria-label="Language">'
            + "".join(links) + "</li>")


def add_switcher(html, page, lang):
    """Put the language switcher in the menu, right after Contact."""
    html = re.sub(r'\s*<li class="lang-switch".*?</li>', "", html)
    return re.sub(r'(<li><a href="[^"]*#contact">[^<]*</a></li>)',
                  lambda m: m.group(1) + "\n                " + switcher(page, lang),
                  html, count=1)


def variants(text):
    """The ways an English text can be written in the HTML file."""
    v = [text, text.replace("&", "&amp;")]
    v.append(v[1].replace("©", "&copy;"))
    v.append(text.replace("©", "&copy;"))
    return list(dict.fromkeys(v))


def translate(html, index):
    # longest texts first, so nothing gets half-replaced
    for en in sorted(TRANSLATIONS, key=len, reverse=True):
        new = TRANSLATIONS[en][index]
        for old in variants(en):
            # text between tags:  >old<
            html = re.sub(r'(>\s*)' + re.escape(old) + r'(\s*<)',
                          lambda m: m.group(1) + new + m.group(2), html)
            # attribute values:   ="old"
            html = html.replace('="' + old + '"', '="' + new + '"')
    return html


def fix_paths(html):
    """Pages in fr/, es/ and nl/ need ../ in front of css/, js/ and images/."""
    return re.sub(r'(href|src)="(css/|js/|images/)', r'\1="../\2', html)


def build():
    for page in PAGES:
        path = os.path.join(ROOT, page)
        english = open(path, encoding="utf-8").read()

        # English page: make sure it has the switcher
        english = add_switcher(english, page, "en")
        open(path, "w", encoding="utf-8").write(english)

        for i, lang in enumerate(LANGS):
            html = translate(english, i)
            html = html.replace('<html lang="en">', f'<html lang="{lang}">', 1)
            for subject in ["New message from the Marciana website", "New review from the Marciana website"]:
                html = html.replace(f'value="{subject}"', f'value="{subject} ({LANG_NAMES[lang]})"')
            html = fix_paths(html)
            html = add_switcher(html, page, lang)

            folder = os.path.join(ROOT, lang)
            os.makedirs(folder, exist_ok=True)
            open(os.path.join(folder, page), "w", encoding="utf-8").write(html)
            print("made", lang + "/" + page)


if __name__ == "__main__":
    build()
