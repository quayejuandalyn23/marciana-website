/* =====================================================
   CIANNA - Marciana's helper
   A simple FAQ assistant: it looks for keywords in the
   question and answers with texts we wrote ourselves.
   She speaks the language of the page (en, fr, es, nl).
   ===================================================== */

// Images are found relative to this script (works in /fr/, /es/, /nl/ too)
const ciannaImg = new URL("../images/cianna.svg", document.currentScript.src).href;

// Which language is this page in? (from <html lang="...">)
const pageLang = (document.documentElement.lang || "en").slice(0, 2);

// 1. Everything Cianna says, per language
const texts = {
    en: {
        ask: "Ask Cianna",
        role: "Marciana's helper &middot; online",
        chatLabel: "Chat with Cianna",
        close: "Close chat",
        typeLabel: "Type your question",
        placeholder: "Type your question...",
        send: "Send",
        welcome: ["Hi there, I'm Cianna! 👋 Welcome to Marciana.", "What brings you here today? 😊"],
        quick: ["I want more clients", "I'm just looking around", "What services do you offer?", "How much does it cost?", "I want to talk to someone"],
        fallback: "Hmm, I'm not sure I understood that one, sorry! 😊 You can ask me about our services, prices or how we work, or send your question through the <a href=\"index.html#contact\">contact form</a>.",
        answers: [
            { keywords: ["how are you", "how r u", "how are u", "how is it going", "how's it going", "you good", "how you doing"],
              reply: "I'm good, thank you for asking! 😊 How are you? And what brings you to Marciana today?" },
            { keywords: ["i'm good", "im good", "i am good", "i'm fine", "im fine", "i am fine", "doing well", "not bad", "great thanks"],
              reply: "Glad to hear that! 😊 How can I help you today? Are you looking for more clients, or just having a look around?" },
            { keywords: ["more clients", "more customers", "grow my business", "get clients", "need clients", "need customers", "want more"],
              reply: "Then you're in the right place! 🙌 That's exactly what we do. Can I ask what kind of business you have? For example a shop, a salon, a restaurant or a construction company?" },
            { keywords: ["just looking", "looking around", "just browsing", "browsing", "curious"],
              reply: "No problem at all, take your time! 😊 If anything is unclear, just ask me. A good place to start is our <a href=\"services.html\">Services page</a>." },
            { keywords: ["talk to someone", "real person", "human", "speak to"],
              reply: "Of course! Leave your details in our <a href=\"index.html#contact\">contact form</a> and someone from Marciana will get back to you within two working days. 😊" },
            { keywords: ["who are you", "your name", "are you a bot", "are you real", "are you ai"],
              reply: "I'm Cianna, Marciana's little helper. 😊 I'm not a real person, but I know a lot about our services. What would you like to know?" },
            { keywords: ["bye", "goodbye", "see you", "later"],
              reply: "Bye for now, and have a lovely day! 👋 I'm here whenever you need me." },
            { keywords: ["service", "offer", "do you do", "what do you", "help with"],
              reply: "We offer five things: Facebook & Instagram ads, social media marketing, lead generation, campaign management and digital marketing strategy. You can read about each one on our <a href=\"services.html\">Services page</a>." },
            { keywords: ["ad", "ads", "facebook", "instagram", "advert"],
              reply: "We create and run Facebook and Instagram ads that reach people nearby who are already thinking about a project. We use your best photos and videos, set a budget you're happy with and test what works best." },
            { keywords: ["social", "post", "content", "page"],
              reply: "We keep your social media active with real posts of your work: before and after photos, reels and stories. That way people trust you before they even call." },
            { keywords: ["lead", "quote", "request", "enquir", "inquir"],
              reply: "Lead generation means turning interest into real quote requests: names, numbers and messages from people who actually want to hire you. We build simple forms and offers for that." },
            { keywords: ["price", "cost", "how much", "budget", "pay", "expensive", "cheap"],
              reply: "It depends on your project and your goals, so there's no fixed price. The easiest way is a free call: we'll listen and tell you honestly what makes sense. <a href=\"index.html#contact\">Book a free call</a>." },
            { keywords: ["how", "work", "process", "step", "start"],
              reply: "It's four steps: 1) we talk about your business, 2) we make a plan with a budget you agree on, 3) we launch your ads, 4) every week we check the numbers and improve them." },
            { keywords: ["construction", "builder", "renovat", "property", "shop", "store", "salon", "restaurant", "cafe", "café", "gym", "clinic", "small business", "who do you"],
              reply: "Great, we'd love to help a business like yours! ✨ Whatever you do, we make sure the right people see it. Would you like to know about our services, or book a free call?" },
            { keywords: ["result", "example", "portfolio", "client", "work"],
              reply: "We're a new agency, so we won't pretend to have a long client list. On our <a href=\"portfolio.html\">Our work page</a> you'll find three examples of how we'd tackle a project." },
            { keywords: ["contact", "call", "email", "talk", "reach", "touch"],
              reply: "The best way is our contact form. Tell us a bit about your business and we'll get back to you within two working days. <a href=\"index.html#contact\">Go to the form</a>." },
            { keywords: ["instagram page", "follow", "socials"],
              reply: "You can follow Marciana on <a href=\"https://www.instagram.com/themarciana.co.uk\" target=\"_blank\" rel=\"noopener\">Instagram</a>." },
            { keywords: ["hello", "hi", "hey", "good morning", "good afternoon"],
              reply: "Hi there! 👋 Nice to meet you. How are you today? And what brings you to Marciana?" },
            { keywords: ["thanks", "thank you", "cheers"],
              reply: "You're very welcome! 😊 Is there anything else I can help you with?" }
        ]
    },

    fr: {
        ask: "Demander à Cianna",
        role: "L'assistante de Marciana &middot; en ligne",
        chatLabel: "Discuter avec Cianna",
        close: "Fermer la discussion",
        typeLabel: "Écrivez votre question",
        placeholder: "Écrivez votre question...",
        send: "Envoyer",
        welcome: ["Bonjour, je suis Cianna ! 👋 Bienvenue chez Marciana.", "Qu'est-ce qui vous amène aujourd'hui ? 😊"],
        quick: ["Je veux plus de clients", "Je regarde simplement", "Quels services proposez-vous ?", "Combien ça coûte ?", "Je veux parler à quelqu'un"],
        fallback: "Hmm, je ne suis pas sûre d'avoir compris, désolée ! 😊 Vous pouvez me poser des questions sur nos services, nos prix ou notre façon de travailler, ou envoyer votre question via le <a href=\"index.html#contact\">formulaire de contact</a>.",
        answers: [
            { keywords: ["comment allez-vous", "comment vas-tu", "ça va ?", "ca va ?", "tu vas bien", "vous allez bien"],
              reply: "Je vais bien, merci de demander ! 😊 Et vous ? Qu'est-ce qui vous amène chez Marciana aujourd'hui ?" },
            { keywords: ["je vais bien", "ça va bien", "ca va bien", "très bien", "tres bien", "pas mal", "bien merci"],
              reply: "Ravie de l'entendre ! 😊 Comment puis-je vous aider ? Vous cherchez plus de clients, ou vous regardez simplement ?" },
            { keywords: ["plus de clients", "trouver des clients", "besoin de clients", "développer mon entreprise", "developper mon entreprise"],
              reply: "Alors vous êtes au bon endroit ! 🙌 C'est exactement ce que nous faisons. Je peux vous demander quel type d'entreprise vous avez ? Par exemple une boutique, un salon, un restaurant ou une entreprise de construction ?" },
            { keywords: ["je regarde", "simplement", "coup d'oeil", "coup d'œil", "curieux", "curieuse"],
              reply: "Aucun problème, prenez votre temps ! 😊 Si quelque chose n'est pas clair, demandez-moi. Notre <a href=\"services.html\">page Services</a> est un bon point de départ." },
            { keywords: ["parler à quelqu'un", "parler a quelqu'un", "vraie personne", "humain"],
              reply: "Bien sûr ! Laissez vos coordonnées dans notre <a href=\"index.html#contact\">formulaire de contact</a> et quelqu'un de Marciana vous répondra sous deux jours ouvrables. 😊" },
            { keywords: ["qui es-tu", "qui êtes-vous", "qui etes-vous", "ton nom", "votre nom", "un robot", "une ia"],
              reply: "Je suis Cianna, la petite assistante de Marciana. 😊 Je ne suis pas une vraie personne, mais je connais bien nos services. Que voulez-vous savoir ?" },
            { keywords: ["au revoir", "à bientôt", "a bientot", "bye"],
              reply: "Au revoir et belle journée ! 👋 Je suis là dès que vous avez besoin de moi." },
            { keywords: ["service", "propose", "vous faites", "que faites"],
              reply: "Nous proposons cinq choses : publicités Facebook et Instagram, marketing sur les réseaux sociaux, génération de prospects, gestion de campagnes et stratégie de marketing digital. Vous trouverez le détail sur notre <a href=\"services.html\">page Services</a>." },
            { keywords: ["pub", "publicité", "publicite", "facebook", "instagram", "annonce"],
              reply: "Nous créons et gérons des publicités Facebook et Instagram qui touchent les gens près de chez vous qui pensent déjà à un projet. Nous utilisons vos plus belles photos et vidéos, fixons un budget qui vous convient et testons ce qui marche le mieux." },
            { keywords: ["réseaux", "reseaux", "publication", "contenu", "page"],
              reply: "Nous gardons vos réseaux sociaux actifs avec de vraies publications de votre travail : photos avant/après, reels et stories. Ainsi, les gens vous font confiance avant même d'appeler." },
            { keywords: ["prospect", "devis", "demande"],
              reply: "La génération de prospects, c'est transformer l'intérêt en vraies demandes de devis : des noms, des numéros et des messages de gens qui veulent vraiment faire appel à vous. Nous créons pour cela des formulaires et des offres simples." },
            { keywords: ["prix", "coût", "cout", "combien", "budget", "payer", "cher"],
              reply: "Cela dépend de votre projet et de vos objectifs, il n'y a donc pas de prix fixe. Le plus simple, c'est un appel gratuit : nous vous écoutons et vous disons honnêtement ce qui a du sens. <a href=\"index.html#contact\">Réserver un appel gratuit</a>." },
            { keywords: ["comment", "fonctionne", "étape", "etape", "commencer"],
              reply: "Il y a quatre étapes : 1) on discute de votre entreprise, 2) on fait un plan avec un budget que vous validez, 3) on lance vos publicités, 4) chaque semaine, on regarde les chiffres et on améliore." },
            { keywords: ["construction", "bâtiment", "batiment", "rénovation", "renovation", "immobilier", "boutique", "magasin", "salon", "restaurant", "café", "coiffure", "commerce"],
              reply: "Super, nous serions ravis d'aider une entreprise comme la vôtre ! ✨ Quoi que vous fassiez, nous faisons en sorte que les bonnes personnes le voient. Vous voulez en savoir plus sur nos services, ou réserver un appel gratuit ?" },
            { keywords: ["résultat", "resultat", "exemple", "réalisation", "realisation", "client"],
              reply: "Nous sommes une nouvelle agence, alors nous n'allons pas faire semblant d'avoir une longue liste de clients. Sur notre page <a href=\"portfolio.html\">Nos réalisations</a>, vous trouverez trois exemples de notre façon d'aborder un projet." },
            { keywords: ["contact", "appel", "appeler", "email", "e-mail", "joindre"],
              reply: "Le mieux, c'est notre formulaire de contact. Parlez-nous un peu de votre entreprise et nous vous répondrons sous deux jours ouvrables. <a href=\"index.html#contact\">Aller au formulaire</a>." },
            { keywords: ["suivre", "page instagram", "abonner"],
              reply: "Vous pouvez suivre Marciana sur <a href=\"https://www.instagram.com/themarciana.co.uk\" target=\"_blank\" rel=\"noopener\">Instagram</a>." },
            { keywords: ["bonjour", "salut", "coucou", "bonsoir"],
              reply: "Bonjour ! 👋 Ravie de vous rencontrer. Comment allez-vous aujourd'hui ? Et qu'est-ce qui vous amène chez Marciana ?" },
            { keywords: ["merci"],
              reply: "Avec plaisir ! 😊 Puis-je vous aider pour autre chose ?" }
        ]
    },

    es: {
        ask: "Pregunta a Cianna",
        role: "La asistente de Marciana &middot; en línea",
        chatLabel: "Chatea con Cianna",
        close: "Cerrar el chat",
        typeLabel: "Escribe tu pregunta",
        placeholder: "Escribe tu pregunta...",
        send: "Enviar",
        welcome: ["¡Hola, soy Cianna! 👋 Te doy la bienvenida a Marciana.", "¿Qué te trae por aquí hoy? 😊"],
        quick: ["Quiero más clientes", "Solo estoy mirando", "¿Qué servicios ofrecéis?", "¿Cuánto cuesta?", "Quiero hablar con alguien"],
        fallback: "Mmm, no estoy segura de haberlo entendido, ¡lo siento! 😊 Puedes preguntarme por nuestros servicios, precios o cómo trabajamos, o enviar tu pregunta mediante el <a href=\"index.html#contact\">formulario de contacto</a>.",
        answers: [
            { keywords: ["cómo estás", "como estas", "qué tal", "que tal", "cómo va", "como va"],
              reply: "¡Estoy bien, gracias por preguntar! 😊 ¿Y tú? ¿Qué te trae hoy a Marciana?" },
            { keywords: ["estoy bien", "muy bien", "todo bien", "bien gracias", "genial"],
              reply: "¡Me alegra oírlo! 😊 ¿En qué puedo ayudarte hoy? ¿Buscas más clientes o solo estás echando un vistazo?" },
            { keywords: ["más clientes", "mas clientes", "conseguir clientes", "necesito clientes", "hacer crecer"],
              reply: "¡Entonces estás en el lugar adecuado! 🙌 Eso es justo lo que hacemos. ¿Puedo preguntarte qué tipo de negocio tienes? Por ejemplo, una tienda, un salón de belleza, un restaurante o una constructora." },
            { keywords: ["solo estoy mirando", "mirando", "echando un vistazo", "curiosidad"],
              reply: "¡Ningún problema, tómate tu tiempo! 😊 Si algo no está claro, pregúntame. Un buen punto de partida es nuestra <a href=\"services.html\">página de Servicios</a>." },
            { keywords: ["hablar con alguien", "persona real", "humano"],
              reply: "¡Claro! Deja tus datos en nuestro <a href=\"index.html#contact\">formulario de contacto</a> y alguien de Marciana te responderá en un plazo de dos días laborables. 😊" },
            { keywords: ["quién eres", "quien eres", "cómo te llamas", "como te llamas", "eres un robot", "eres una ia"],
              reply: "Soy Cianna, la pequeña asistente de Marciana. 😊 No soy una persona real, pero conozco bien nuestros servicios. ¿Qué te gustaría saber?" },
            { keywords: ["adiós", "adios", "hasta luego", "chao", "bye"],
              reply: "¡Hasta pronto y que tengas un gran día! 👋 Aquí estoy cuando me necesites." },
            { keywords: ["servicio", "ofrecéis", "ofreceis", "ofrecen", "qué hacéis", "que haceis"],
              reply: "Ofrecemos cinco cosas: anuncios en Facebook e Instagram, marketing en redes sociales, generación de clientes potenciales, gestión de campañas y estrategia de marketing digital. Puedes leer sobre cada una en nuestra <a href=\"services.html\">página de Servicios</a>." },
            { keywords: ["anuncio", "publicidad", "facebook", "instagram"],
              reply: "Creamos y gestionamos anuncios en Facebook e Instagram que llegan a personas cercanas que ya están pensando en un proyecto. Usamos tus mejores fotos y vídeos, fijamos un presupuesto con el que te sientas cómodo y probamos qué funciona mejor." },
            { keywords: ["redes", "publicación", "publicacion", "contenido", "página", "pagina"],
              reply: "Mantenemos tus redes sociales activas con publicaciones reales de tu trabajo: fotos de antes y después, reels y stories. Así la gente confía en ti antes incluso de llamar." },
            { keywords: ["clientes potenciales", "solicitud", "lead"],
              reply: "Generar clientes potenciales significa convertir el interés en solicitudes de presupuesto reales: nombres, teléfonos y mensajes de personas que de verdad quieren contratarte. Para eso creamos formularios y ofertas sencillas." },
            { keywords: ["precio", "cuesta", "cuánto", "cuanto", "presupuesto", "pagar", "caro", "barato"],
              reply: "Depende de tu proyecto y de tus objetivos, así que no hay un precio fijo. Lo más fácil es una llamada gratuita: te escuchamos y te decimos con sinceridad qué tiene sentido. <a href=\"index.html#contact\">Reserva una llamada gratuita</a>." },
            { keywords: ["cómo funciona", "como funciona", "cómo trabajáis", "como trabajais", "pasos", "empezar"],
              reply: "Son cuatro pasos: 1) hablamos de tu negocio, 2) hacemos un plan con un presupuesto que tú apruebas, 3) lanzamos tus anuncios, 4) cada semana revisamos los números y los mejoramos." },
            { keywords: ["construcción", "construccion", "constructora", "reforma", "inmobiliaria", "tienda", "salón", "salon", "restaurante", "cafetería", "peluquería", "peluqueria"],
              reply: "¡Genial, nos encantaría ayudar a un negocio como el tuyo! ✨ Hagas lo que hagas, nosotros hacemos que las personas adecuadas lo vean. ¿Quieres saber más sobre nuestros servicios o reservar una llamada gratuita?" },
            { keywords: ["resultado", "ejemplo", "trabajos", "portafolio", "cliente"],
              reply: "Somos una agencia nueva, así que no vamos a fingir que tenemos una larga lista de clientes. En nuestra página <a href=\"portfolio.html\">Nuestro trabajo</a> encontrarás tres ejemplos de cómo abordaríamos un proyecto." },
            { keywords: ["contacto", "contactar", "llamar", "llamada", "correo", "email"],
              reply: "Lo mejor es nuestro formulario de contacto. Cuéntanos un poco sobre tu negocio y te responderemos en dos días laborables. <a href=\"index.html#contact\">Ir al formulario</a>." },
            { keywords: ["seguir", "página de instagram", "pagina de instagram"],
              reply: "Puedes seguir a Marciana en <a href=\"https://www.instagram.com/themarciana.co.uk\" target=\"_blank\" rel=\"noopener\">Instagram</a>." },
            { keywords: ["hola", "buenos días", "buenos dias", "buenas tardes", "buenas"],
              reply: "¡Hola! 👋 Encantada de conocerte. ¿Cómo estás hoy? ¿Y qué te trae a Marciana?" },
            { keywords: ["gracias"],
              reply: "¡De nada! 😊 ¿Hay algo más en lo que pueda ayudarte?" }
        ]
    },

    nl: {
        ask: "Vraag het Cianna",
        role: "De assistent van Marciana &middot; online",
        chatLabel: "Chat met Cianna",
        close: "Chat sluiten",
        typeLabel: "Typ je vraag",
        placeholder: "Typ je vraag...",
        send: "Versturen",
        welcome: ["Hoi, ik ben Cianna! 👋 Welkom bij Marciana.", "Wat brengt je hier vandaag? 😊"],
        quick: ["Ik wil meer klanten", "Ik kijk gewoon rond", "Welke diensten bieden jullie?", "Wat kost het?", "Ik wil iemand spreken"],
        fallback: "Hmm, ik weet niet zeker of ik dat goed begrijp, sorry! 😊 Je kunt me vragen stellen over onze diensten, prijzen of hoe we werken, of je vraag sturen via het <a href=\"index.html#contact\">contactformulier</a>.",
        answers: [
            { keywords: ["hoe gaat het", "hoe is het", "alles goed", "gaat het goed"],
              reply: "Met mij gaat het goed, bedankt dat je het vraagt! 😊 En met jou? Wat brengt je vandaag bij Marciana?" },
            { keywords: ["goed hoor", "het gaat goed", "prima", "goed dank", "niet slecht"],
              reply: "Fijn om te horen! 😊 Waarmee kan ik je helpen? Zoek je meer klanten, of kijk je gewoon even rond?" },
            { keywords: ["meer klanten", "klanten vinden", "klanten nodig", "bedrijf laten groeien"],
              reply: "Dan ben je hier op de juiste plek! 🙌 Dat is precies wat we doen. Mag ik vragen wat voor bedrijf je hebt? Bijvoorbeeld een winkel, een salon, een restaurant of een bouwbedrijf?" },
            { keywords: ["kijk gewoon", "rondkijken", "rond kijken", "even kijken", "nieuwsgierig"],
              reply: "Geen probleem, neem rustig de tijd! 😊 Is iets niet duidelijk, vraag het me gerust. Onze <a href=\"services.html\">Diensten-pagina</a> is een goed begin." },
            { keywords: ["iemand spreken", "echt persoon", "echte persoon", "mens"],
              reply: "Natuurlijk! Laat je gegevens achter in ons <a href=\"index.html#contact\">contactformulier</a> en iemand van Marciana neemt binnen twee werkdagen contact met je op. 😊" },
            { keywords: ["wie ben je", "hoe heet je", "ben je een robot", "ben je echt", "ben je ai"],
              reply: "Ik ben Cianna, de kleine assistent van Marciana. 😊 Ik ben geen echt persoon, maar ik weet veel over onze diensten. Wat wil je weten?" },
            { keywords: ["doei", "tot ziens", "tot later", "bye"],
              reply: "Tot ziens en een fijne dag! 👋 Ik ben er wanneer je me nodig hebt." },
            { keywords: ["dienst", "aanbod", "bieden jullie", "wat doen jullie"],
              reply: "We bieden vijf dingen: Facebook- en Instagram-advertenties, socialemediamarketing, leadgeneratie, campagnebeheer en digitale marketingstrategie. Je leest er meer over op onze <a href=\"services.html\">Diensten-pagina</a>." },
            { keywords: ["advertentie", "reclame", "facebook", "instagram"],
              reply: "We maken en beheren Facebook- en Instagram-advertenties die mensen in de buurt bereiken die al aan een project denken. We gebruiken je beste foto's en video's, kiezen een budget waar je je goed bij voelt en testen wat het best werkt." },
            { keywords: ["social", "post", "inhoud", "pagina"],
              reply: "We houden je socialemediakanalen actief met echte posts van je werk: voor-en-na-foto's, reels en stories. Zo vertrouwen mensen je al voordat ze bellen." },
            { keywords: ["lead", "offerte", "aanvraag"],
              reply: "Leadgeneratie betekent interesse omzetten in echte offerteaanvragen: namen, nummers en berichten van mensen die je echt willen inhuren. Daarvoor maken we eenvoudige formulieren en aanbiedingen." },
            { keywords: ["prijs", "kost", "hoeveel", "budget", "betalen", "duur", "goedkoop"],
              reply: "Dat hangt af van je project en je doelen, dus er is geen vaste prijs. Het makkelijkst is een gratis gesprek: we luisteren en zeggen je eerlijk wat zinvol is. <a href=\"index.html#contact\">Plan een gratis gesprek</a>." },
            { keywords: ["hoe werkt", "hoe werken", "stappen", "beginnen", "werkwijze"],
              reply: "Het zijn vier stappen: 1) we praten over je bedrijf, 2) we maken een plan met een budget waar jij mee instemt, 3) we lanceren je advertenties, 4) elke week bekijken we de cijfers en verbeteren we ze." },
            { keywords: ["bouw", "aannemer", "renovatie", "verbouw", "vastgoed", "winkel", "salon", "kapper", "restaurant", "café", "horeca"],
              reply: "Top, we helpen graag een bedrijf zoals het jouwe! ✨ Wat je ook doet, wij zorgen dat de juiste mensen het zien. Wil je meer weten over onze diensten, of een gratis gesprek plannen?" },
            { keywords: ["resultaat", "voorbeeld", "portfolio", "klant", "ons werk"],
              reply: "We zijn een nieuw bureau, dus we gaan niet doen alsof we een lange klantenlijst hebben. Op onze pagina <a href=\"portfolio.html\">Ons werk</a> vind je drie voorbeelden van hoe we een project zouden aanpakken." },
            { keywords: ["contact", "bellen", "mailen", "e-mail", "bereiken"],
              reply: "De beste manier is ons contactformulier. Vertel ons iets over je bedrijf en we reageren binnen twee werkdagen. <a href=\"index.html#contact\">Naar het formulier</a>." },
            { keywords: ["volgen", "instagrampagina", "instagram pagina"],
              reply: "Je kunt Marciana volgen op <a href=\"https://www.instagram.com/themarciana.co.uk\" target=\"_blank\" rel=\"noopener\">Instagram</a>." },
            { keywords: ["hallo", "hoi", "hey", "goedemorgen", "goedemiddag", "goedenavond"],
              reply: "Hoi! 👋 Leuk je te ontmoeten. Hoe gaat het vandaag? En wat brengt je bij Marciana?" },
            { keywords: ["bedankt", "dank je", "dankjewel", "dank u"],
              reply: "Graag gedaan! 😊 Kan ik je nog ergens anders mee helpen?" }
        ]
    }
};

const t = texts[pageLang] || texts.en;

// 2. Find the best answer for a question
function findAnswer(question) {
    const text = question.toLowerCase();
    let best = null;
    let bestScore = 0;

    for (const item of t.answers) {
        let score = 0;
        for (const word of item.keywords) {
            // short words (like "ad" or "hi") must be a whole word,
            // so "read" does not count as "ad"
            const found = word.length <= 3
                ? new RegExp("(^|[^a-zà-ÿ])" + word + "($|[^a-zà-ÿ])").test(text)
                : text.includes(word);
            if (found) {
                score += word.length;   // longer matches count more
            }
        }
        if (score > bestScore) {
            bestScore = score;
            best = item;
        }
    }
    return best ? best.reply : t.fallback;
}

// 3. Build the chat window
const chat = document.createElement("div");
chat.className = "cianna";
chat.innerHTML = `
    <button class="cianna-toggle" type="button" aria-expanded="false" aria-controls="cianna-panel" aria-label="${t.chatLabel}">
        <img src="${ciannaImg}" alt="" width="64" height="64">
        <span class="cianna-online" aria-hidden="true"></span>
    </button>
    <section class="cianna-panel" id="cianna-panel" hidden aria-label="${t.chatLabel}">
        <header class="cianna-header">
            <img src="${ciannaImg}" alt="" width="40" height="40">
            <div>
                <p class="cianna-name">Cianna</p>
                <p class="cianna-role">${t.role}</p>
            </div>
            <button class="cianna-close" type="button" aria-label="${t.close}">&times;</button>
        </header>
        <div class="cianna-messages" aria-live="polite"></div>
        <div class="cianna-quick"></div>
        <form class="cianna-form">
            <label for="cianna-input" class="sr-only">${t.typeLabel}</label>
            <input id="cianna-input" type="text" placeholder="${t.placeholder}" autocomplete="off">
            <button type="submit" aria-label="${t.send}"><i class="fa-solid fa-paper-plane" aria-hidden="true"></i></button>
        </form>
    </section>
`;
document.body.appendChild(chat);

const toggle = chat.querySelector(".cianna-toggle");
const panel = chat.querySelector(".cianna-panel");
const closeBtn = chat.querySelector(".cianna-close");
const messages = chat.querySelector(".cianna-messages");
const quick = chat.querySelector(".cianna-quick");
const form = chat.querySelector(".cianna-form");
const input = chat.querySelector("#cianna-input");

const listenWord = { en: "Listen", fr: "Écouter", es: "Escuchar", nl: "Luisteren" };

// 4. Show a message in the chat
function addMessage(text, who) {
    const row = document.createElement("div");
    row.className = "cianna-row " + who;
    const bubble = document.createElement("p");
    bubble.className = "cianna-msg " + who;
    if (who === "user") {
        bubble.textContent = text;   // visitor text is shown as plain text (safe)
    } else {
        bubble.innerHTML = text;     // our own answers can contain links
        const face = document.createElement("img");
        face.src = ciannaImg;
        face.alt = "";
        face.className = "cianna-face";
        row.appendChild(face);
    }
    row.appendChild(bubble);
    // speaker button: Cianna reads her answer out loud (uses js/listen.js)
    if (who !== "user" && window.marcianaSpeak) {
        const speak = document.createElement("button");
        speak.type = "button";
        speak.className = "cianna-speak";
        speak.setAttribute("aria-label", listenWord[pageLang] || listenWord.en);
        speak.innerHTML = '<i class="fa-solid fa-volume-high" aria-hidden="true"></i>';
        speak.addEventListener("click", function () {
            window.marcianaSpeak(bubble.textContent);
        });
        row.appendChild(speak);
    }
    messages.appendChild(row);
    messages.scrollTop = messages.scrollHeight;
}

function ask(question) {
    addMessage(question, "user");
    setTimeout(function () {
        addMessage(findAnswer(question), "bot");
    }, 400);
}

// 5. Quick question buttons
t.quick.forEach(function (q) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = q;
    btn.addEventListener("click", function () {
        ask(q);
    });
    quick.appendChild(btn);
});

// 6. "Ask Cianna" button in the menu at the top
const navList = document.querySelector(".nav-links");
if (navList) {
    const li = document.createElement("li");
    const askBtn = document.createElement("button");
    askBtn.type = "button";
    askBtn.className = "ask-cianna";
    askBtn.innerHTML = '<img src="' + ciannaImg + '" alt="" width="26" height="26"> ' + t.ask;
    askBtn.addEventListener("click", function () {
        openChat();
    });
    li.appendChild(askBtn);
    navList.appendChild(li);
}

// 7. Open and close
let started = false;

function openChat() {
    panel.hidden = false;
    toggle.setAttribute("aria-expanded", "true");
    if (!started) {
        addMessage(t.welcome[0], "bot");
        setTimeout(function () {
            addMessage(t.welcome[1], "bot");
        }, 700);
        started = true;
    }
    input.focus();
}

function closeChat() {
    panel.hidden = true;
    toggle.setAttribute("aria-expanded", "false");
    toggle.focus();
}

toggle.addEventListener("click", function () {
    if (panel.hidden) {
        openChat();
    } else {
        closeChat();
    }
});

closeBtn.addEventListener("click", closeChat);

document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !panel.hidden) {
        closeChat();
    }
});

// 8. Typed questions
form.addEventListener("submit", function (e) {
    e.preventDefault();
    const question = input.value.trim();
    if (question === "") {
        return;
    }
    ask(question);
    input.value = "";
});
