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
