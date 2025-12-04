const chatForm = document.getElementById("chat-form");
const chatInput = document.getElementById("chat-input");
const chatBox = document.getElementById("chat-box");

chatForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const userMessage = chatInput.value;
  chatInput.value = "";

  // Display user message
  const userDiv = document.createElement("div");
  userDiv.className = "user-msg";
  userDiv.innerText = userMessage;
  chatBox.appendChild(userDiv);

  // Send to backend
  const response = await fetch("http://127.0.0.1:8000/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ user_id: "testuser", message: userMessage })
});

  const data = await response.json();

  // Display bot reply
  const botDiv = document.createElement("div");
  botDiv.className = "bot-msg";
  botDiv.innerText = data.reply;
  chatBox.appendChild(botDiv);

  chatBox.scrollTop = chatBox.scrollHeight;
});
