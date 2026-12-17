// CityPulse AI Navigation

document.addEventListener("DOMContentLoaded", function () {

    console.log("CityPulse AI loaded successfully!");

    // Smooth scrolling
    document.querySelectorAll('nav a[href^="#"]').forEach(link => {
        link.addEventListener("click", function (event) {
            const target = document.querySelector(this.getAttribute("href"));

            if (target) {
                event.preventDefault();
                target.scrollIntoView({
                    behavior: "smooth"
                });
            }
        });
    });

    // Module card interaction
    document.querySelectorAll(".card").forEach(card => {
        card.addEventListener("click", function () {
            this.classList.toggle("active");
        });
    });

});
