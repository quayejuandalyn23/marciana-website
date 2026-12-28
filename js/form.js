/* =====================================================
   FORMS
   - The contact form on the home page
   - The review form on the Reviews page
   Both are sent to Formspree, which emails them to us.
   ===================================================== */

const formLang = (document.documentElement.lang || "en").slice(0, 2);

// When someone picks "Other" in a dropdown, show a box to type in
function setupOther(selectId, boxId, inputId) {
    const select = document.getElementById(selectId);
    const box = document.getElementById(boxId);
    const input = document.getElementById(inputId);
    if (!select || !box || !input) {
        return;
    }
    select.addEventListener("change", function () {
        if (select.value === "other") {
            box.hidden = false;        // show the box
            input.required = true;     // they must type something
            input.focus();
        } else {
            box.hidden = true;         // hide it again
            input.required = false;
            input.value = "";
        }
    });
}

setupOther("service", "other-service-box", "other-service");
setupOther("heard-about", "heard-other-box", "heard-other");

// Messages in the language of the page
const formTexts = {
    contact: {
        en: { sending: "Sending...", send: "Send message",
              ok: "Thank you! Your message has been sent. We'll get back to you within two working days. 😊" },
        fr: { sending: "Envoi en cours...", send: "Envoyer le message",
              ok: "Merci ! Votre message a bien été envoyé. Nous vous répondrons sous deux jours ouvrables. 😊" },
        es: { sending: "Enviando...", send: "Enviar mensaje",
              ok: "¡Gracias! Tu mensaje se ha enviado. Te responderemos en un plazo de dos días laborables. 😊" },
        nl: { sending: "Bezig met versturen...", send: "Bericht versturen",
              ok: "Bedankt! Je bericht is verstuurd. We nemen binnen twee werkdagen contact met je op. 😊" }
    },
    review: {
        en: { sending: "Sending...", send: "Send review",
              ok: "Thank you so much for your review! 💜 It really means a lot to us." },
        fr: { sending: "Envoi en cours...", send: "Envoyer mon avis",
              ok: "Merci beaucoup pour votre avis ! 💜 Ça compte vraiment pour nous." },
        es: { sending: "Enviando...", send: "Enviar opinión",
              ok: "¡Muchas gracias por tu opinión! 💜 Significa mucho para nosotros." },
        nl: { sending: "Bezig met versturen...", send: "Beoordeling versturen",
              ok: "Heel erg bedankt voor je beoordeling! 💜 Het betekent echt veel voor ons." }
    }
};

const errorTexts = {
    en: "Sorry, something went wrong and it was not sent. Please try again in a moment.",
    fr: "Désolés, un problème est survenu et rien n'a été envoyé. Veuillez réessayer dans un instant.",
    es: "Lo sentimos, algo ha fallado y no se ha enviado. Inténtalo de nuevo en un momento.",
    nl: "Sorry, er ging iets mis en het is niet verstuurd. Probeer het zo meteen opnieuw."
};

// Send a form in the background so the visitor stays on the page
function setupForm(formId, statusId, kind) {
    const form = document.getElementById(formId);
    const status = document.getElementById(statusId);
    if (!form || !status) {
        return;
    }
    const t = formTexts[kind][formLang] || formTexts[kind].en;
    const errorText = errorTexts[formLang] || errorTexts.en;

    form.addEventListener("submit", async function (e) {
        e.preventDefault();

        const button = form.querySelector("button[type='submit']");
        button.disabled = true;
        button.textContent = t.sending;
        status.className = "form-status";
        status.textContent = "";

        try {
            const response = await fetch(form.action, {
                method: "POST",
                body: new FormData(form),
                headers: { "Accept": "application/json" }
            });

            if (response.ok) {
                status.classList.add("success");
                status.textContent = t.ok;
                form.reset();
                form.querySelectorAll(".other-service").forEach(function (box) {
                    box.hidden = true;
                });
            } else {
                throw new Error("Not sent");
            }
        } catch (error) {
            status.classList.add("error");
            status.textContent = errorText;
        }

        button.disabled = false;
        button.textContent = t.send;
    });
}

setupForm("contact-form", "form-status", "contact");
setupForm("review-form", "review-status", "review");
