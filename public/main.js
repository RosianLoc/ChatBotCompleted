const socket = new WebSocket("ws://192.168.1.5:5002");

const $ = document.querySelector.bind(document)
const msgInput = $('.box_input')
const sendBtn = $('.box_send')
const msgBox  = $('.box_message')

socket.onopen = () => {
  appendMessage("Connected")
}

socket.onclose = () => {
  appendMessage("Disconnect")
}

socket.onmessage = (event) => {
  appendMessage(event.data, "bot")
}

socket.onerror = (error) => {
  appendMessage("Error:" + error.message);
}

sendBtn.onclick = sendMessage

msgInput.addEventListener('keydown', e => {
  if(e.key === 'Enter')
    sendMessage()
})

function sendMessage() {
  const msg = msgInput.value.trim()
  if (!msg)
    return

  appendMessage(msg, "you")
  socket.send(msg)
  msgInput.value = ""
}

// Hien Thi Tin Nhan Len Khung Chat
function appendMessage(text, sender = "bot") {
    const div = document.createElement("div");
    div.classList.add("msg");
    div.textContent = `${sender === "you" ? "You" : sender === "bot" ? "Bot" : ""}: ${text}`
    div.textContent = text;
    msgBox.appendChild(div);
    msgBox.scrollTop = msgBox.scrollHeight;
}