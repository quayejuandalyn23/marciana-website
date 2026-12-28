/* =====================================================
   CONTACT FORM
   When someone picks "Other", show a box to type
   the service they want.
   ===================================================== */

const serviceSelect = document.getElementById("service");
const otherBox = document.getElementById("other-service-box");
const otherInput = document.getElementById("other-service");

if (serviceSelect && otherBox && otherInput) {
    serviceSelect.addEventListener("change", function () {
        if (serviceSelect.value === "other") {
            otherBox.hidden = false;      // show the box
            otherInput.required = true;   // they must type something
            otherInput.focus();
        } else {
            otherBox.hidden = true;       // hide it again
            otherInput.required = false;
            otherInput.value = "";
        }
    });
}

/* =====================================================
   SENDING THE FORM
   The form is sent to Formspree, which emails it to us.
   We send it in the background so the visitor stays on
   the page and sees a thank-you message.
   ===================================================== */

const contactForm = document.getElementById("contact-form");

// Messages in the language of the page
const formTexts = {
    en: { sending: "Sending...", send: "Send message",
          ok: "Thank you! Your message has been sent. We'll get back to you within two working days. 😊",
          error: "Sorry, something went wrong and your message was not sent. Please try again in a moment." },
    fr: { sending: "Envoi en cours...", send: "Envoyer le message",
          ok: "Merci ! Votre message a bien été envoyé. Nous vous répondrons sous deux jours ouvrables. 😊",
          error: "Désolés, un problème est survenu et votre message n'a pas été envoyé. Veuillez réessayer dans un instant." },
    es: { sending: "Enviando...", send: "Enviar mensaje",
          ok: "¡Gracias! Tu mensaje se ha enviado. Te responderemos en un plazo de dos días laborables. 😊",
          error: "Lo sentimos, algo ha fallado y tu mensaje no se ha enviado. Inténtalo de nuevo en un momento." },
    nl: { sending: "Bezig met versturen...", send: "Bericht versturen",
          ok: "Bedankt! Je bericht is verstuurd. We nemen binnen twee werkdagen contact met je op. 😊",
          error: "Sorry, er ging iets mis en je bericht is niet verstuurd. Probeer het zo meteen opnieuw." }
};
const ft = formTexts[(document.documentElement.lang || "en").slice(0, 2)] || formTexts.en;
const formStatus = document.getElementById("form-status");

if (contactForm && formStatus) {
    contactForm.addEventListener("submit", async function (e) {
        e.preventDefault();

        const button = contactForm.querySelector("button[type='submit']");
        button.disabled = true;
        button.textContent = ft.sending;
        formStatus.className = "form-status";
        formStatus.textContent = "";

        try {
            const response = await fetch(contactForm.action, {
                method: "POST",
                body: new FormData(contactForm),
                headers: { "Accept": "application/json" }
            });

            if (response.ok) {
                formStatus.classList.add("success");
                formStatus.textContent = ft.ok;
                contactForm.reset();
                if (otherBox) {
                    otherBox.hidden = true;
                }
            } else {
                throw new Error("Not sent");
            }
        } catch (error) {
            formStatus.classList.add("error");
            formStatus.textContent = ft.error;
        }

        button.disabled = false;
        button.textContent = ft.send;
    });
}
