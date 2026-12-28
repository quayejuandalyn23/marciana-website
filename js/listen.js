/*
  LISTEN BUTTON
  Reads the page out loud for people who find reading hard.
  It uses the voice that is built into the browser (free, no AI service needed).
  It reads in the language of the page: English, French, Spanish or Dutch.
*/

(function () {
    // Some old browsers have no voice: then we show nothing
    if (!("speechSynthesis" in window)) {
        return;
    }

    const synth = window.speechSynthesis;
    const pageLang = (document.documentElement.lang || "en").slice(0, 2);

    const voiceLang = { en: "en-GB", fr: "fr-FR", es: "es-ES", nl: "nl-NL" };

    const words = {
        en: { listen: "Listen", stop: "Stop", label: "Read this page out loud" },
        fr: { listen: "Écouter", stop: "Arrêter", label: "Lire cette page à voix haute" },
        es: { listen: "Escuchar", stop: "Detener", label: "Leer esta página en voz alta" },
        nl: { listen: "Luisteren", stop: "Stoppen", label: "Deze pagina voorlezen" }
    };
    const w = words[pageLang] || words.en;

    // 1. Pick a voice that speaks the page's language
    function findVoice() {
        const voices = synth.getVoices();
        const exact = voices.find(function (v) { return v.lang.replace("_", "-") === voiceLang[pageLang]; });
        const close = voices.find(function (v) { return v.lang.toLowerCase().startsWith(pageLang); });
        return exact || close || null;
    }

    // 2. Say one piece of text
    function makeSpeech(text) {
        const speech = new SpeechSynthesisUtterance(text);
        speech.lang = voiceLang[pageLang] || "en-GB";
        const voice = findVoice();
        if (voice) {
            speech.voice = voice;
        }
        speech.rate = 0.95;   // a little slower, easier to follow
        return speech;
    }

    // Cianna uses this to read one answer out loud
    window.marcianaSpeak = function (text) {
        stopReading();
        synth.speak(makeSpeech(text));
    };

    // 3. Collect the texts of the page, top to bottom
    function pageParts() {
        const main = document.querySelector("main");
        if (!main) {
            return [];
        }
        const parts = main.querySelectorAll("h1, h2, h3, p, li, label, .tag");
        return Array.from(parts).filter(function (el) {
            // skip hidden things and things inside another part we already read
            if (el.offsetParent === null) {
                return false;
            }
            if (el.parentElement.closest("p, li, label")) {
                return false;
            }
            return el.textContent.trim() !== "";
        });
    }

    // 4. The button
    const button = document.createElement("button");
    button.type = "button";
    button.className = "listen-btn";
    button.setAttribute("aria-label", w.label);
    button.innerHTML = '<i class="fa-solid fa-volume-high" aria-hidden="true"></i><span>' + w.listen + "</span>";
    document.body.appendChild(button);

    let reading = false;
    let current = null;

    function highlight(el) {
        if (current) {
            current.classList.remove("being-read");
        }
        current = el;
        if (el) {
            el.classList.add("being-read");
            el.scrollIntoView({ behavior: "smooth", block: "center" });
        }
    }

    function stopReading() {
        reading = false;
        synth.cancel();
        highlight(null);
        button.classList.remove("on");
        button.querySelector("i").className = "fa-solid fa-volume-high";
        button.querySelector("span").textContent = w.listen;
    }

    // Read the parts one after the other, and highlight the one being read
    function readFrom(parts, index) {
        if (!reading || index >= parts.length) {
            stopReading();
            return;
        }
        const el = parts[index];
        const speech = makeSpeech(el.textContent.replace(/\s+/g, " ").trim());
        speech.onstart = function () { highlight(el); };
        speech.onend = function () { readFrom(parts, index + 1); };
        speech.onerror = function () { readFrom(parts, index + 1); };
        synth.speak(speech);
    }

    button.addEventListener("click", function () {
        if (reading) {
            stopReading();
            return;
        }
        synth.cancel();
        reading = true;
        button.classList.add("on");
        button.querySelector("i").className = "fa-solid fa-stop";
        button.querySelector("span").textContent = w.stop;
        readFrom(pageParts(), 0);
    });

    // Stop talking when the visitor leaves the page
    window.addEventListener("pagehide", function () { synth.cancel(); });

    // Some browsers load their voices a bit later
    synth.onvoiceschanged = findVoice;
})();
