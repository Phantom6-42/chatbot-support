import { register, login, createSession, sendMessage, getHistory } from './api.js';

const authBlock = document.getElementById('auth-block');
const chatWindow = document.getElementById('chat-window');
const inputArea = document.getElementById('input-area');
const form = document.getElementById('message-form');
const input = document.getElementById('message-input');
const sendBtn = document.getElementById('send-btn');
const clearBtn = document.getElementById('clear-btn');
const errorBox = document.getElementById('error-message');
const authError = document.getElementById('auth-error');

let token = '';
let sessionId = null;
let busy = false;

function showChat() {
  authBlock.style.display = 'none';
  chatWindow.style.display = 'flex';
  inputArea.style.display = 'block';
}

function showAuth() {
  authBlock.style.display = 'flex';
  chatWindow.style.display = 'none';
  inputArea.style.display = 'none';
}

function add(text, sender, save = true) {
  const row = document.createElement('div');
  row.className = `message-row ${sender}`;
  row.innerHTML = `<div class="sender">${sender === 'user' ? 'Вы' : 'Бот'}</div>`;
  const msg = document.createElement('div');
  msg.className = 'message';
  if (text === '__VIDEO__') {
    msg.innerHTML = `<iframe width="240" height="420" src="https://www.youtube.com/embed/B4kDtKYBerM" frameborder="0" allowfullscreen></iframe>`;
  } else {
    msg.textContent = text;
  }
  row.appendChild(msg);
  chatWindow.appendChild(row);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

async function initSession() {
  try {
    const s = await createSession(token);
    sessionId = s.id;
    const hist = await getHistory(token, sessionId);
    chatWindow.innerHTML = '';
    if (hist.length === 0) {
      add('Здравствуйте! Я бот поддержки. Чем могу помочь?', 'bot', false);
    } else {
      hist.forEach(m => add(m.text, m.sender === 'user' ? 'user' : 'bot', false));
    }
    showChat();
  } catch (e) {
    token = '';
    sessionId = null;
    showAuth();
  }
}

document.getElementById('register-btn').addEventListener('click', async () => {
  authError.textContent = '';
  try {
    const data = await register(document.getElementById('username').value, document.getElementById('password').value);
    token = data.access_token;
    await initSession();
  } catch (e) {
    authError.textContent = e.message;
  }
});

document.getElementById('login-btn').addEventListener('click', async () => {
  authError.textContent = '';
  try {
    const data = await login(document.getElementById('username').value, document.getElementById('password').value);
    token = data.access_token;
    await initSession();
  } catch (e) {
    authError.textContent = e.message;
  }
});

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const text = input.value.trim();
  if (!text || busy) return;
  errorBox.textContent = '';

  add(text, 'user');
  input.value = '';
  busy = true;
  input.disabled = sendBtn.disabled = true;

  const typing = document.createElement('div');
  typing.className = 'message-row bot';
  typing.innerHTML = `<div class="message typing">Бот печатает...</div>`;
  chatWindow.appendChild(typing);
  chatWindow.scrollTop = chatWindow.scrollHeight;

  try {
    const botMsg = await sendMessage(token, sessionId, text);
    typing.remove();
    add(botMsg.text, 'bot');
  } catch (err) {
    typing.remove();
    errorBox.textContent = err.message;
  } finally {
    busy = false;
    input.disabled = sendBtn.disabled = false;
  }
});

clearBtn.addEventListener('click', () => {
  chatWindow.innerHTML = '';
  add('Здравствуйте! Я бот поддержки. Чем могу помочь?', 'bot', false);
});

showAuth();