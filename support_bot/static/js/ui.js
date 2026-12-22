export const $ = (selector) => document.querySelector(selector);

export function addMessage(sender, text) {
  const item = document.createElement("div");
  item.className = `msg msg--${sender}`;
  item.textContent = text; // textContent защищает от XSS
  $("#messages").append(item);
  $("#messages").scrollTop = $("#messages").scrollHeight;
  return item;
}

export function showError(text = "") {
  $("#error").textContent = text;
}

export function showScreen(isLoggedIn) {
  $("#auth").hidden = isLoggedIn;
  $("#chat").hidden = !isLoggedIn;
  $("#logout").hidden = !isLoggedIn;
}

export function setBusy(busy) {
  for (const element of $("#send").elements) element.disabled = busy;
}
