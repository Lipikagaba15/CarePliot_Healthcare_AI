const chatBox = document.getElementById("chat-box");
const input = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const newChatBtn = document.querySelector(".new-chat");
const suggestionBtns = document.querySelectorAll(".suggestion");

// -----------------------------

function addUserMessage(message) {

    const div = document.createElement("div");

    div.className = "user-message";

    div.innerHTML = `<p>${message}</p>`;

    chatBox.appendChild(div);

    scrollBottom();

}

// -----------------------------

function addBotMessage(agent, message) {

    const div = document.createElement("div");

    div.className = "bot-message";

    div.innerHTML = `
        <span class="agent">${agent}</span>
        <p>${message}</p>
    `;

    chatBox.appendChild(div);

    scrollBottom();

}

// -----------------------------

function showTyping() {

    const div = document.createElement("div");

    div.className = "bot-message";

    div.id = "typing";

    div.innerHTML = `
        <span class="agent">Assistant</span>
        <p>Typing...</p>
    `;

    chatBox.appendChild(div);

    scrollBottom();

}

// -----------------------------

function removeTyping() {

    const typing = document.getElementById("typing");

    if (typing) {

        typing.remove();

    }

}

// -----------------------------

function scrollBottom() {

    chatBox.scrollTop = chatBox.scrollHeight;

}

// -----------------------------

async function sendMessage() {

    const message = input.value.trim();

    if (message === "") return;

    addUserMessage(message);

    input.value = "";

    showTyping();

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });

        const data = await response.json();

        removeTyping();

        let answer = data.answer;

        if (data.agent === "SQL Agent" && data.sql) {

            answer += `
            <br><br>
            <b>Generated SQL</b>
            <pre>${data.sql}</pre>
            `;

        }

        if (data.agent === "RAG Agent" && data.sources) {

            answer += "<br><br><b>Sources</b><br>";

            data.sources.forEach(src => {

                answer += `${src.file} (Page ${src.page})<br>`;

            });

        }

        addBotMessage(data.agent, answer);

    }

    catch (error) {

        removeTyping();

        addBotMessage(
            "System",
            "Server Error"
        );

        console.error(error);

    }

}

// -----------------------------

sendBtn.addEventListener("click", sendMessage);

// -----------------------------

input.addEventListener("keypress", function(event){

    if(event.key==="Enter"){

        sendMessage();

    }

});

// -----------------------------

suggestionBtns.forEach(btn=>{

    btn.addEventListener("click",()=>{

        input.value=btn.innerText;

        sendMessage();

    });

});

// -----------------------------

newChatBtn.addEventListener("click",()=>{

    chatBox.innerHTML=`
    <div class="bot-message">

        <span class="agent">
        Assistant
        </span>

        <p>

        Hello 👋

        Ask me anything about patient records or hospital policies.

        </p>

    </div>
    `;

});