const form = document.getElementById("chat-form");
const input = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const question = input.value.trim();

    if (!question) return;

    // Display user message
    chatBox.innerHTML += `
        <p><b>You:</b> ${question}</p>
    `;

    input.value = "";

    try {
        const response = await fetch(
            "http://localhost:8000/api/assistant/chat",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    message: question
                })
            }
        );

        const data = await response.json();

        // Display AI response
        chatBox.innerHTML += `
            <p><b>Alumni Assistant:</b> ${data.reply}</p>
        `;

    } catch (error) {
        chatBox.innerHTML += `
            <p>Unable to connect to AI server. Check your backend.</p>
        `;

        console.error(error);
    }
});
