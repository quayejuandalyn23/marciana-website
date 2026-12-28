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
const formStatus = document.getElementById("form-status");

if (contactForm && formStatus) {
    contactForm.addEventListener("submit", async function (e) {
        e.preventDefault();

        const button = contactForm.querySelector("button[type='submit']");
        button.disabled = true;
        button.textContent = "Sending...";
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
                formStatus.textContent = "Thank you! Your message has been sent. We'll get back to you within two working days. 😊";
                contactForm.reset();
                if (otherBox) {
                    otherBox.hidden = true;
                }
            } else {
                throw new Error("Not sent");
            }
        } catch (error) {
            formStatus.classList.add("error");
            formStatus.textContent = "Sorry, something went wrong and your message was not sent. Please try again in a moment.";
        }

        button.disabled = false;
        button.textContent = "Send message";
    });
}
