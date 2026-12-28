/*
  FIND YOURS
  On the Our work page: when the visitor picks a business in the dropdown,
  we show the plan for that business and hide the others.
*/

(function () {
    const select = document.getElementById("business-select");
    if (!select) {
        return;
    }
    const plans = document.querySelectorAll(".plan");
    const empty = document.querySelector(".find-empty");

    select.addEventListener("change", function () {
        let shown = null;
        plans.forEach(function (plan) {
            const match = plan.dataset.plan === select.value;
            plan.hidden = !match;
            if (match) {
                shown = plan;
            }
        });
        empty.hidden = shown !== null;

        // on a phone the plan is under the dropdown, so scroll to it
        if (shown && window.innerWidth < 800) {
            shown.scrollIntoView({ behavior: "smooth", block: "start" });
        }
    });
})();
