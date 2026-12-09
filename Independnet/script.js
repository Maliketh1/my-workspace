const btn = document.querySelector(".shape-holder");
const upperStick = document.getElementById("upper-stick");
const middleStick = document.getElementById("middle-stick");
const lowerStick = document.getElementById("lower-stick");

btn.addEventListener("click", () => {
  upperStick.classList.toggle("isOpen");
  middleStick.classList.toggle("isVanish");
  lowerStick.classList.toggle("isOpenOpposite");
});
