// 1. Ссылки на элементы формы

const form = document.getElementById("contactForm");
const successMessage = document.getElementById("successMessage");

const fields = {
  name: document.getElementById("name"),
  email: document.getElementById("email"),
  phone: document.getElementById("phone"),
  topic: document.getElementById("topic"),
  message: document.getElementById("message"),
  agree: document.getElementById("agree"),
};

// 2. Показ и очистка ошибок

function showError(fieldName, text) {
  document.getElementById(fieldName + "Error").textContent = text;
  fields[fieldName].classList.add("invalid");
}

function clearErrors() {
  for (const fieldName in fields) {
    document.getElementById(fieldName + "Error").textContent = "";
    fields[fieldName].classList.remove("invalid");
  }
}

// 3. Функции проверки (возвращают текст ошибки или "")

function validateName(value) {
  if (value === "") return "Введите имя";
  if (value.length < 2 || value.length > 50) {
    return "Имя должно содержать от 2 до 50 символов";
  }
  if (!/^[A-Za-zА-Яа-яЁё]+([ -][A-Za-zА-Яа-яЁё]+)*$/.test(value)) {
    return "Имя может содержать только буквы, пробел и дефис";
  }
  return "";
}

function validateEmail(value) {
  if (value === "") return "Введите email";
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value)) {
    return "Некорректный формат email";
  }
  return "";
}

function validatePhone(value) {
  if (value === "") return ""; // поле необязательное
  const digits = value.replace(/[\s()-]/g, "");
  if (!/^(\+7|8)\d{10}$/.test(digits)) {
    return "Телефон должен быть в формате +7XXXXXXXXXX или 8XXXXXXXXXX";
  }
  return "";
}

function validateTopic(value) {
  return value === "" ? "Выберите тему обращения" : "";
}

function validateMessage(value) {
  if (value === "") return "Введите сообщение";
  if (value.length < 10 || value.length > 1000) {
    return "Сообщение должно содержать от 10 до 1000 символов";
  }
  return "";
}

// 4. Отправка формы

form.addEventListener("submit", function (event) {
  event.preventDefault(); // не перезагружать страницу
  clearErrors();
  successMessage.textContent = "";

  const name = fields.name.value.trim();
  const email = fields.email.value.trim();

  const errors = {
    name: validateName(name),
    email: validateEmail(email),
    phone: validatePhone(fields.phone.value.trim()),
    topic: validateTopic(fields.topic.value),
    message: validateMessage(fields.message.value.trim()),
    agree: fields.agree.checked ? "" : "Необходимо согласие на обработку данных",
  };

  let isValid = true;
  for (const fieldName in errors) {
    if (errors[fieldName] !== "") {
      showError(fieldName, errors[fieldName]);
      isValid = false;
    }
  }
  if (!isValid) return;

  form.reset();
  successMessage.textContent =
    `Спасибо, ${name}! Ваше сообщение отправлено. Ответ придёт на ${email}.`;
});
