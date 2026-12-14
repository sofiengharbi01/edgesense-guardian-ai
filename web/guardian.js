const input =
    document.getElementById(
        "guardian-page-input"
    );

const sendButton =
    document.getElementById(
        "guardian-page-send"
    );

const messages =
    document.getElementById(
        "guardian-page-messages"
    );


function escapeHtml(value) {

    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}


function formatMessage(message) {

    return escapeHtml(message)
        .replace(
            /\*\*(.*?)\*\*/g,
            "<strong>$1</strong>"
        )
        .replace(
            /\n/g,
            "<br>"
        );
}


function addMessage(
    type,
    message,
    mode = null
) {

    const wrapper =
        document.createElement("div");

    wrapper.className =
        `guardian-page-message ${type}`;

    if (type === "user") {

        wrapper.innerHTML = `
            <div class="guardian-page-bubble">
                ${formatMessage(message)}
            </div>
        `;

    } else {

        let modeLabel = "";
        let modeClass = "";

        if (mode === "primary") {
            modeLabel = "AI ENGINE · PRIMARY";
            modeClass = "ai-mode";
        } else if (mode === "backup") {
            modeLabel = "AI ENGINE · BACKUP";
            modeClass = "backup-mode";
        } else if (mode === "groq") {
            modeLabel = "AI ENGINE · GROQ";
            modeClass = "groq-mode";
        } else if (mode === "local_fallback") {
            modeLabel = "LOCAL FALLBACK · DEMO MODE";
            modeClass = "fallback-mode";
        }

        const modeBadge = modeLabel
            ? `
                <div class="guardian-response-mode ${modeClass}">
                    <span class="mode-dot"></span>
                    ${modeLabel}
                </div>
            `
            : "";

        wrapper.innerHTML = `
            <div class="guardian-page-message-avatar">
                <i data-lucide="shield-check"></i>
            </div>

            <div class="guardian-page-bubble">
                <strong>Guardian AI</strong>

                ${modeBadge}

                <div>
                    ${formatMessage(message)}
                </div>
            </div>
        `;
    }

    messages.appendChild(wrapper);

    if (
        typeof lucide !== "undefined"
    ) {
        lucide.createIcons();
    }

    messages.scrollTop =
        messages.scrollHeight;
}


function showThinking() {

    const wrapper =
        document.createElement("div");

    wrapper.id =
        "guardian-page-thinking";

    wrapper.className =
        "guardian-page-message assistant";

    wrapper.innerHTML = `
        <div class="guardian-page-message-avatar">
            <i data-lucide="shield-check"></i>
        </div>

        <div class="guardian-page-bubble">

            <strong>Guardian AI</strong>

            <div class="guardian-thinking">
                <span></span>
                <span></span>
                <span></span>
            </div>

        </div>
    `;

    messages.appendChild(wrapper);

    if (
        typeof lucide !== "undefined"
    ) {
        lucide.createIcons();
    }

    messages.scrollTop =
        messages.scrollHeight;
}


function removeThinking() {

    const element =
        document.getElementById(
            "guardian-page-thinking"
        );

    if (element) {
        element.remove();
    }
}


async function sendMessage(
    providedMessage = null
) {

    const message =
        providedMessage ||
        input.value.trim();

    if (!message) {
        return;
    }

    addMessage(
        "user",
        message
    );

    input.value = "";

    input.disabled = true;
    sendButton.disabled = true;

    showThinking();

    try {

        const response =
            await fetch(
                "/api/chat",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({
                        message: message
                    })
                }
            );

        const data =
            await response.json();

        removeThinking();

        addMessage(
            "assistant",
            data.answer ||
            "I was unable to process the request.",
            data.mode
        );

    } catch (error) {

        removeThinking();

        addMessage(
            "assistant",
            "The AI service is temporarily unavailable. Please try again later."
        );

    } finally {

        input.disabled = false;
        sendButton.disabled = false;

        input.focus();
    }
}


sendButton.addEventListener(
    "click",
    () => sendMessage()
);


input.addEventListener(
    "keydown",
    event => {

        if (event.key === "Enter") {

            event.preventDefault();

            sendMessage();
        }

    }
);


document
    .querySelectorAll(
        ".guardian-suggestion-grid button"
    )
    .forEach(button => {

        button.addEventListener(
            "click",
            () => {

                sendMessage(
                    button.dataset.question
                );

            }
        );

    });


if (
    typeof lucide !== "undefined"
) {
    lucide.createIcons();
}
