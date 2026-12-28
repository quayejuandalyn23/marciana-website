/* =====================================================
   CIANNA - Marciana's helper
   A simple FAQ assistant: it looks for keywords in the
   question and answers with texts we wrote ourselves.
   ===================================================== */

// 1. The answers Cianna knows
const answers = [
    {
        keywords: ["how are you", "how r u", "how are u", "how is it going", "how's it going", "you good", "how you doing"],
        reply: "I'm good, thank you for asking! 😊 How are you? And what brings you to Marciana today?"
    },
    {
        keywords: ["i'm good", "im good", "i am good", "i'm fine", "im fine", "i am fine", "doing well", "not bad", "great thanks"],
        reply: "Glad to hear that! 😊 How can I help you today? Are you looking for more clients, or just having a look around?"
    },
    {
        keywords: ["more clients", "more customers", "grow my business", "get clients", "need clients", "need customers", "want more"],
        reply: "Then you're in the right place! 🙌 That's exactly what we do. Can I ask what kind of business you have? For example construction, renovation or property?"
    },
    {
        keywords: ["just looking", "looking around", "just browsing", "browsing", "curious"],
        reply: "No problem at all, take your time! 😊 If anything is unclear, just ask me. A good place to start is our <a href=\"services.html\">Services page</a>."
    },
    {
        keywords: ["talk to someone", "real person", "human", "speak to"],
        reply: "Of course! Leave your details in our <a href=\"index.html#contact\">contact form</a> and someone from Marciana will get back to you within two working days. 😊"
    },
    {
        keywords: ["who are you", "your name", "are you a bot", "are you real", "are you ai"],
        reply: "I'm Cianna, Marciana's little helper. 😊 I'm not a real person, but I know a lot about our services. What would you like to know?"
    },
    {
        keywords: ["bye", "goodbye", "see you", "later"],
        reply: "Bye for now, and have a lovely day! 👋 I'm here whenever you need me."
    },
    {
        keywords: ["service", "offer", "do you do", "what do you", "help with"],
        reply: "We offer five things: Facebook & Instagram ads, social media marketing, lead generation, campaign management and digital marketing strategy. You can read about each one on our <a href=\"services.html\">Services page</a>."
    },
    {
        keywords: ["ad", "ads", "facebook", "instagram", "advert"],
        reply: "We create and run Facebook and Instagram ads that reach people nearby who are already thinking about a project. We use your best photos and videos, set a budget you're happy with and test what works best."
    },
    {
        keywords: ["social", "post", "content", "page"],
        reply: "We keep your social media active with real posts of your work: before and after photos, reels and stories. That way people trust you before they even call."
    },
    {
        keywords: ["lead", "quote", "request", "enquir", "inquir"],
        reply: "Lead generation means turning interest into real quote requests: names, numbers and messages from people who actually want to hire you. We build simple forms and offers for that."
    },
    {
        keywords: ["price", "cost", "how much", "budget", "pay", "expensive", "cheap"],
        reply: "It depends on your project and your goals, so there's no fixed price. The easiest way is a free call: we'll listen and tell you honestly what makes sense. <a href=\"index.html#contact\">Book a free call</a>."
    },
    {
        keywords: ["how", "work", "process", "step", "start"],
        reply: "It's four steps: 1) we talk about your business, 2) we make a plan with a budget you agree on, 3) we launch your ads, 4) every week we check the numbers and improve them."
    },
    {
        keywords: ["construction", "builder", "renovat", "property", "who do you"],
        reply: "Great, that's exactly who we love working with! 🏗️ You do great work, and we make sure the right people see it. Would you like to know about our services, or book a free call?"
    },
    {
        keywords: ["result", "example", "portfolio", "client", "work"],
        reply: "We're a new agency, so we won't pretend to have a long client list. On our <a href=\"portfolio.html\">Our work page</a> you'll find three examples of how we'd tackle a project."
    },
    {
        keywords: ["contact", "call", "email", "talk", "reach", "touch"],
        reply: "The best way is our contact form. Tell us a bit about your business and we'll get back to you within two working days. <a href=\"index.html#contact\">Go to the form</a>."
    },
    {
        keywords: ["instagram page", "follow", "socials"],
        reply: "You can follow Marciana on <a href=\"https://www.instagram.com/themarciana.co.uk\" target=\"_blank\" rel=\"noopener\">Instagram</a>."
    },
    {
        keywords: ["hello", "hi", "hey", "good morning", "good afternoon"],
        reply: "Hi there! 👋 Nice to meet you. How are you today? And what brings you to Marciana?"
    },
    {
        keywords: ["thanks", "thank you", "cheers"],
        reply: "You're very welcome! 😊 Is there anything else I can help you with?"
    }
];

// 2. The quick questions shown as buttons
const quickQuestions = [
    "I want more clients",
    "I'm just looking around",
    "What services do you offer?",
    "How much does it cost?",
    "I want to talk to someone"
];

const fallback = "Hmm, I'm not sure I understood that one, sorry! 😊 You can ask me about our services, prices or how we work, or send your question through the <a href=\"index.html#contact\">contact form</a>.";

// 3. Find the best answer for a question
function findAnswer(question) {
    const text = question.toLowerCase();
    let best = null;
    let bestScore = 0;

    for (const item of answers) {
        let score = 0;
        for (const word of item.keywords) {
            // short words (like "ad" or "hi") must be a whole word,
            // so "read" does not count as "ad"
            const found = word.length <= 3
                ? new RegExp("\\b" + word + "\\b").test(text)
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
    return best ? best.reply : fallback;
}

// 4. Build the chat window
const chat = document.createElement("div");
chat.className = "cianna";
chat.innerHTML = `
    <button class="cianna-toggle" type="button" aria-expanded="false" aria-controls="cianna-panel" aria-label="Chat with Cianna">
        <img src="images/cianna.svg" alt="" width="64" height="64">
        <span class="cianna-online" aria-hidden="true"></span>
    </button>
    <section class="cianna-panel" id="cianna-panel" hidden aria-label="Chat with Cianna">
        <header class="cianna-header">
            <img src="images/cianna.svg" alt="" width="40" height="40">
            <div>
                <p class="cianna-name">Cianna</p>
                <p class="cianna-role">Marciana's helper &middot; online</p>
            </div>
            <button class="cianna-close" type="button" aria-label="Close chat">&times;</button>
        </header>
        <div class="cianna-messages" aria-live="polite"></div>
        <div class="cianna-quick"></div>
        <form class="cianna-form">
            <label for="cianna-input" class="sr-only">Type your question</label>
            <input id="cianna-input" type="text" placeholder="Type your question..." autocomplete="off">
            <button type="submit" aria-label="Send"><i class="fa-solid fa-paper-plane" aria-hidden="true"></i></button>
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

// 5. Show a message in the chat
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
        face.src = "images/cianna.svg";
        face.alt = "";
        face.className = "cianna-face";
        row.appendChild(face);
    }
    row.appendChild(bubble);
    messages.appendChild(row);
    messages.scrollTop = messages.scrollHeight;
}

function ask(question) {
    addMessage(question, "user");
    setTimeout(function () {
        addMessage(findAnswer(question), "bot");
    }, 400);
}

// 6. Quick question buttons
quickQuestions.forEach(function (q) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = q;
    btn.addEventListener("click", function () {
        ask(q);
    });
    quick.appendChild(btn);
});

// 7. "Ask Cianna" button in the menu at the top
const navList = document.querySelector(".nav-links");
if (navList) {
    const li = document.createElement("li");
    const askBtn = document.createElement("button");
    askBtn.type = "button";
    askBtn.className = "ask-cianna";
    askBtn.innerHTML = '<img src="images/cianna.svg" alt="" width="26" height="26"> Ask Cianna';
    askBtn.addEventListener("click", function () {
        openChat();
    });
    li.appendChild(askBtn);
    navList.appendChild(li);
}

// 8. Open and close
let started = false;

function openChat() {
    panel.hidden = false;
    toggle.setAttribute("aria-expanded", "true");
    if (!started) {
        addMessage("Hi there, I'm Cianna! 👋 Welcome to Marciana.", "bot");
        setTimeout(function () {
            addMessage("What brings you here today? 😊", "bot");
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

// 9. Typed questions
form.addEventListener("submit", function (e) {
    e.preventDefault();
    const question = input.value.trim();
    if (question === "") {
        return;
    }
    ask(question);
    input.value = "";
});
