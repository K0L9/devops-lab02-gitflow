// Obsługa formularza logowania: walidacja po stronie klienta + wywołanie POST /api/login
const MIN_PASSWORD_LENGTH = 8;
const USERNAME_RE = /^[A-Za-z0-9_.]{3,32}$/;

function validate(username, password) {
  const errors = [];
  if (!USERNAME_RE.test(username)) {
    errors.push("Login: 3-32 znaki, litery, cyfry, '_' lub '.'");
  }
  if (password.length < MIN_PASSWORD_LENGTH) {   // hotfix: było "<="
    errors.push(`Hasło musi mieć co najmniej ${MIN_PASSWORD_LENGTH} znaków`);
  }
  return errors;
}

function show(text, ok) {
  const box = document.getElementById("message");
  box.textContent = text;
  box.className = ok ? "ok" : "error";
}

document.getElementById("login-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const username = document.getElementById("username").value.trim();
  const password = document.getElementById("password").value;

  const errors = validate(username, password);
  if (errors.length) {
    show(errors.join(" • "), false);
    return;
  }

  const resp = await fetch("/api/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });
  const body = await resp.json();
  if (resp.ok) {
    show(body.message, true);
  } else {
    show(body.errors.join(" • "), false);
  }
});
