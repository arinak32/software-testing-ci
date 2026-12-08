// 1. Учётные записи (имитация базы данных пользователей)

const users = {
  student: "Qwerty123",
  admin: "Admin2026",
};

const SESSION_KEY = "currentUser";

// 2. Страница входа (index.html)

const loginForm = document.getElementById("loginForm");

if (loginForm) {
  const usernameInput = document.getElementById("username");
  const passwordInput = document.getElementById("password");
  const errorMessage = document.getElementById("errorMessage");

  loginForm.addEventListener("submit", function (event) {
    event.preventDefault(); // не перезагружать страницу

    const username = usernameInput.value.trim();
    const password = passwordInput.value;

    if (username === "" || password === "") {
      errorMessage.textContent = "Введите логин и пароль";
      return;
    }

    if (users[username] !== password) {
      errorMessage.textContent = "Неверный логин или пароль";
      passwordInput.value = "";
      return;
    }

    // Вход выполнен: запоминаем пользователя и переходим в личный кабинет
    sessionStorage.setItem(SESSION_KEY, username);
    window.location.href = "profile.html";
  });
}

// 3. Личный кабинет (profile.html)

const logoutButton = document.getElementById("logout");

if (logoutButton) {
  const currentUser = sessionStorage.getItem(SESSION_KEY);

  // Без входа в кабинет попасть нельзя — возвращаем на страницу логина
  if (!currentUser) {
    window.location.href = "index.html";
  } else {
    document.getElementById("welcomeMessage").textContent =
      `Добро пожаловать, ${currentUser}!`;
  }

  logoutButton.addEventListener("click", function () {
    sessionStorage.removeItem(SESSION_KEY);
    window.location.href = "index.html";
  });
}
