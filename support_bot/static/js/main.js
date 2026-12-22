import { api, storage } from "./api.js";
import { $, addMessage, setBusy, showError, showScreen } from "./ui.js";

const delay = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

function logout(message = "") {
  storage.clear();
  showScreen(false);
  showError(message);
}

function handle(error) {
  if (error.status === 401 && storage.token) logout("Сессия входа истекла, войдите снова");
  else showError(error.message);
}

async function newChat() {
  const chat = await api.createSession();
  storage.set("sessionId", chat.id);
  $("#messages").innerHTML = "";
}

async function openChat() {
  showScreen(true);
  if (!storage.sessionId) return newChat();
  try {
    const history = await api.history(storage.sessionId);
    $("#messages").innerHTML = "";
    history.forEach((m) => addMessage(m.sender, m.text));
  } catch (error) {
    if (error.status !== 403 && error.status !== 404) throw error;
    await newChat();
  }
}

$("#auth").addEventListener("submit", async (event) => {
  event.preventDefault();
  const user = Object.fromEntries(new FormData(event.target));
  if (!/^[\p{L}\p{N}_]{3,64}$/u.test(user.username)) return showError("Логин: от 3 символов, буквы, цифры и _");
  if (user.password.length < 8) return showError("Пароль: минимум 8 символов");
  showError();
  try {
    if (event.submitter?.value === "register") await api.register(user);
    const { access_token } = await api.login(user);
    storage.clear();
    storage.set("token", access_token);
    event.target.reset();
    await openChat();
  } catch (error) {
    handle(error);
  }
});

// submit срабатывает и по кнопке, и по клавише Enter
$("#send").addEventListener("submit", async (event) => {
  event.preventDefault();
  const text = $("#text").value.trim();
  if (!text) return showError("Введите сообщение");
  showError();
  setBusy(true);
  $("#text").value = "";
  const question = addMessage("user", text);
  const typing = addMessage("typing", "Бот печатает");
  try {
    const [reply] = await Promise.all([api.send(storage.sessionId, text), delay(1000)]);
    addMessage("bot", reply.bot_message.text);
  } catch (error) {
    question.remove();
    $("#text").value = text;
    handle(error);
  } finally {
    typing.remove();
    setBusy(false);
    $("#text").focus();
  }
});

$("#clear").addEventListener("click", async () => {
  if (!confirm("Очистить чат?")) return;
  showError();
  try { await newChat(); } catch (error) { handle(error); }
});

$("#logout").addEventListener("click", () => logout());

if (storage.token) openChat().catch(handle);
else showScreen(false);
