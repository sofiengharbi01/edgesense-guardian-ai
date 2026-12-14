const state = {
    devices: {},
    selectedDevice: null,
};


/* ================================
   API
================================ */

async function apiRequest(url, options = {}) {
    const response = await fetch(url, options);

    const data = await response.json();

    if (!response.ok) {
        throw new Error(
            data.detail || "Request failed."
        );
    }

    return data;
}


/* ================================
   DEVICE DATA
================================ */

async function loadDevices() {
    const grid = document.getElementById("device-grid");

    try {
        const devices = await apiRequest("/api/devices");

        state.devices = devices;

        renderStatistics(devices);
        renderDevices(devices);

        if (
            state.selectedDevice &&
            devices[state.selectedDevice]
        ) {
            renderDeviceDetail(
                devices[state.selectedDevice]
            );
        }

    } catch (error) {
        grid.innerHTML = `
            <div class="loading">
                Unable to load device data.
                <br>
                <small>${escapeHtml(error.message)}</small>
            </div>
        `;
    }
}


function renderStatistics(devices) {
    const readings = Object.values(devices);

    const normal = readings.filter(
        device => device.status === "NORMAL"
    ).length;

    const warning = readings.filter(
        device => device.status === "WARNING"
    ).length;

    const critical = readings.filter(
        device => device.status === "CRITICAL"
    ).length;

    document.getElementById(
        "total-devices"
    ).textContent = readings.length;

    document.getElementById(
        "normal-devices"
    ).textContent = normal;

    document.getElementById(
        "warning-devices"
    ).textContent = warning;

    document.getElementById(
        "critical-devices"
    ).textContent = critical;
}


function renderDevices(devices) {
    const grid = document.getElementById("device-grid");

    grid.innerHTML = "";

    Object.values(devices).forEach(device => {

        const card = document.createElement("div");

        card.className = "device-card";

        if (
            state.selectedDevice === device.device_id
        ) {
            card.classList.add("selected");
        }

        card.innerHTML = `
            <div class="device-card-top">

                <div>
                    <div class="device-id">
                        ${escapeHtml(device.device_id)}
                    </div>

                    <div class="device-type">
                        ${escapeHtml(device.device_type)}
                    </div>
                </div>

                <span class="status-badge ${statusClass(device.status)}">
                    ${escapeHtml(device.status)}
                </span>

            </div>

            <div class="device-location">
                ${escapeHtml(device.location)}
            </div>

            <div class="device-metric">
                <span>Temperature</span>
                <span>${device.temperature_c} °C</span>
            </div>

            <div class="device-metric">
                <span>Vibration</span>
                <span>${device.vibration_mm_s} mm/s</span>
            </div>

            <div class="device-metric">
                <span>Battery</span>
                <span>${device.battery_percent}%</span>
            </div>

            <div class="device-metric">
                <span>RSSI</span>
                <span>${device.rssi_dbm} dBm</span>
            </div>
        `;

        card.addEventListener(
            "click",
            () => selectDevice(device.device_id)
        );

        grid.appendChild(card);
    });
}


/* ================================
   DEVICE DETAILS
================================ */

async function selectDevice(deviceId) {
    state.selectedDevice = deviceId;

    renderDevices(state.devices);

    try {
        const device = await apiRequest(
            `/api/devices/${encodeURIComponent(deviceId)}`
        );

        state.devices[device.device_id] = device;

        renderStatistics(state.devices);
        renderDevices(state.devices);
        renderDeviceDetail(device);

    } catch (error) {
        showDeviceError(error.message);
    }
}


function renderDeviceDetail(device) {

    document.getElementById(
        "selected-device-name"
    ).textContent = device.device_id;

    const statusElement =
        document.getElementById(
            "selected-device-status"
        );

    statusElement.textContent = device.status;

    statusElement.className =
        `status-badge ${statusClass(device.status)}`;

    document.getElementById(
        "device-detail"
    ).innerHTML = `

        <div class="detail-grid">

            <div class="detail-item">
                <div class="detail-label">
                    Device Type
                </div>
                <div class="detail-value">
                    ${escapeHtml(device.device_type)}
                </div>
            </div>

            <div class="detail-item">
                <div class="detail-label">
                    Location
                </div>
                <div class="detail-value">
                    ${escapeHtml(device.location)}
                </div>
            </div>

            <div class="detail-item">
                <div class="detail-label">
                    Temperature
                </div>
                <div class="detail-value">
                    ${device.temperature_c} °C
                </div>
            </div>

            <div class="detail-item">
                <div class="detail-label">
                    Vibration
                </div>
                <div class="detail-value">
                    ${device.vibration_mm_s} mm/s
                </div>
            </div>

            <div class="detail-item">
                <div class="detail-label">
                    Battery
                </div>
                <div class="detail-value">
                    ${device.battery_percent}%
                </div>
            </div>

            <div class="detail-item">
                <div class="detail-label">
                    Signal
                </div>
                <div class="detail-value">
                    ${device.rssi_dbm} dBm
                </div>
            </div>

            <div
                class="detail-item"
                style="grid-column: 1 / -1;"
            >
                <div class="detail-label">
                    Latest Reading
                </div>
                <div class="detail-value">
                    ${escapeHtml(device.timestamp)}
                </div>
            </div>

        </div>
    `;
}


function showDeviceError(message) {

    document.getElementById(
        "device-detail"
    ).innerHTML = `
        <div class="empty-state">
            ${escapeHtml(message)}
        </div>
    `;
}


/* ================================
   SIMULATION
================================ */

async function advanceSimulation() {

    const button =
        document.getElementById("advance-btn");

    button.disabled = true;
    button.textContent = "Advancing...";

    try {

        await apiRequest(
            "/api/simulation/advance",
            {
                method: "POST"
            }
        );

        await loadDevices();

    } catch (error) {

        alert(
            `Unable to advance simulation: ${error.message}`
        );

    } finally {

        button.disabled = false;
        button.textContent = "Advance simulation";
    }
}


/* ================================
   GUARDIAN AI CHAT
================================ */

async function sendChatMessage() {

    const input =
        document.getElementById("chat-input");

    const message = input.value.trim();

    if (!message) {
        return;
    }

    addChatMessage(
        "user",
        message
    );

    input.value = "";

    const sendButton =
        document.getElementById("chat-send");

    sendButton.disabled = true;
    sendButton.textContent = "Analyzing...";

    try {

        const result = await apiRequest(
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

        addChatMessage(
            "assistant",
            result.answer
        );

    } catch (error) {

        addChatMessage(
            "assistant",
            "Guardian AI is temporarily unavailable. " +
            "Please try again later."
        );

    } finally {

        sendButton.disabled = false;
        sendButton.textContent = "Send";
    }
}


function addChatMessage(
    type,
    message
) {

    const container =
        document.getElementById(
            "chat-messages"
        );

    const wrapper =
        document.createElement("div");

    wrapper.className =
        `message ${
            type === "user"
                ? "user-message"
                : "assistant-message"
        }`;

    if (type === "user") {

        wrapper.innerHTML = `
            <div class="message-content">
                <p>${escapeHtml(message)}</p>
            </div>

            <div class="message-avatar">
                U
            </div>
        `;

    } else {

        wrapper.innerHTML = `
            <div class="message-avatar">
                G
            </div>

            <div class="message-content">
                <strong>Guardian AI</strong>

                <p>
                    ${formatAssistantMessage(message)}
                </p>
            </div>
        `;
    }

    container.appendChild(wrapper);

    container.scrollTop =
        container.scrollHeight;
}


/* ================================
   HELPERS
================================ */

function statusClass(status) {

    return String(status)
        .toLowerCase();
}


function escapeHtml(value) {

    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}


function formatAssistantMessage(message) {

    return escapeHtml(message)
        .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
        .replace(/\n/g, "<br>");
}


/* ================================
   EVENTS
================================ */

document
    .getElementById("refresh-btn")
    .addEventListener(
        "click",
        loadDevices
    );


document
    .getElementById("advance-btn")
    .addEventListener(
        "click",
        advanceSimulation
    );


/* ================================
   INITIAL LOAD
================================ */

loadDevices();

/* =========================================================
   FLOATING GUARDIAN AI
========================================================= */

const guardianChatToggle =
    document.getElementById(
        "guardian-chat-toggle"
    );

const guardianChatWindow =
    document.getElementById(
        "guardian-chat-window"
    );

const guardianChatClose =
    document.getElementById(
        "guardian-chat-close"
    );

const floatingChatInput =
    document.getElementById(
        "floating-chat-input"
    );

const floatingChatSend =
    document.getElementById(
        "floating-chat-send"
    );

const floatingChatMessages =
    document.getElementById(
        "floating-chat-messages"
    );


function toggleGuardianChat() {

    guardianChatWindow.classList.toggle(
        "open"
    );

    if (
        guardianChatWindow.classList.contains(
            "open"
        )
    ) {
        setTimeout(
            () => floatingChatInput.focus(),
            200
        );
    }
}


function closeGuardianChat() {

    guardianChatWindow.classList.remove(
        "open"
    );
}


function addFloatingMessage(
    type,
    message
) {

    const wrapper =
        document.createElement("div");

    wrapper.className =
        `floating-message ${type}`;

    if (type === "user") {

        wrapper.innerHTML = `
            <div class="floating-message-content">
                <p>${escapeHtml(message)}</p>
            </div>
        `;

    } else {

        wrapper.innerHTML = `
            <div class="floating-message-avatar">
                <i data-lucide="shield-check"></i>
            </div>

            <div class="floating-message-content">

                <strong>Guardian AI</strong>

                <p>
                    ${formatAssistantMessage(message)}
                </p>

            </div>
        `;
    }

    floatingChatMessages.appendChild(
        wrapper
    );

    if (
        typeof lucide !== "undefined"
    ) {
        lucide.createIcons();
    }

    floatingChatMessages.scrollTop =
        floatingChatMessages.scrollHeight;
}


function showGuardianThinking() {

    const wrapper =
        document.createElement("div");

    wrapper.id =
        "guardian-thinking-message";

    wrapper.className =
        "floating-message assistant";

    wrapper.innerHTML = `
        <div class="floating-message-avatar">
            <i data-lucide="shield-check"></i>
        </div>

        <div class="floating-message-content">

            <strong>Guardian AI</strong>

            <p>
                <span class="guardian-thinking">
                    <span></span>
                    <span></span>
                    <span></span>
                </span>
            </p>

        </div>
    `;

    floatingChatMessages.appendChild(
        wrapper
    );

    if (
        typeof lucide !== "undefined"
    ) {
        lucide.createIcons();
    }

    floatingChatMessages.scrollTop =
        floatingChatMessages.scrollHeight;
}


function removeGuardianThinking() {

    const thinking =
        document.getElementById(
            "guardian-thinking-message"
        );

    if (thinking) {
        thinking.remove();
    }
}


async function sendFloatingChatMessage(
    providedMessage = null
) {

    const message =
        providedMessage ||
        floatingChatInput.value.trim();

    if (!message) {
        return;
    }

    addFloatingMessage(
        "user",
        message
    );

    floatingChatInput.value = "";

    floatingChatSend.disabled = true;

    showGuardianThinking();

    try {

        const result =
            await apiRequest(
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

        removeGuardianThinking();

        addFloatingMessage(
            "assistant",
            result.answer
        );

    } catch (error) {

        removeGuardianThinking();

        addFloatingMessage(
            "assistant",
            "The AI service is temporarily unavailable. Please try again later."
        );

    } finally {

        floatingChatSend.disabled = false;

        floatingChatInput.focus();
    }
}


if (guardianChatToggle) {

    guardianChatToggle.addEventListener(
        "click",
        toggleGuardianChat
    );
}


if (guardianChatClose) {

    guardianChatClose.addEventListener(
        "click",
        closeGuardianChat
    );
}


if (floatingChatSend) {

    floatingChatSend.addEventListener(
        "click",
        () => sendFloatingChatMessage()
    );
}


if (floatingChatInput) {

    floatingChatInput.addEventListener(
        "keydown",
        event => {

            if (event.key === "Enter") {

                event.preventDefault();

                sendFloatingChatMessage();
            }

        }
    );
}


document
    .querySelectorAll(
        ".floating-chat-suggestions button"
    )
    .forEach(button => {

        button.addEventListener(
            "click",
            () => {

                const question =
                    button.dataset.question;

                sendFloatingChatMessage(
                    question
                );

            }
        );

    });


/* Initialize Lucide */

if (
    typeof lucide !== "undefined"
) {
    lucide.createIcons();
}
