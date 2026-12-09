const btn = document.querySelector(".menu-toggle");
const menu = document.querySelector(".menu");

btn.addEventListener("click", () => {
  const isOpen = menu.classList.toggle("open");
  btn.classList.toggle("active", isOpen);
  btn.setAttribute("aria-expanded", isOpen);
  btn.setAttribute("aria-label", isOpen ? "Close menu" : "Open menu");
});
