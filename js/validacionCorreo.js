console.log("Empieza el ejercicio");

let botonSubmit = document.getElementById("botonSubmit");

let botonReset = document.getElementById("botonReset");

let primerForm = document.forms[0];

botonSubmit.addEventListener("click", (event) => {
  event.preventDefault();
  console.log("Boton submit pulsado");
  // comprobamos si el formularoo tiene un email valido

  if (primerForm.elements[0].value.includes("@")) {
    primerForm.submit();
  } else {
    alert("El email introducido no es valido, debe añadir un @");
  }
});

botonReset.addEventListener("click", (event) => {
  event.preventDefault();
  console.log("Boton reset pulsado");
  primerForm.reset();
});
