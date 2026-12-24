const form = document.querySelector("#lead-form");
const status = document.querySelector("#status");

const API_BASE = window.API_BASE || "http://127.0.0.1:8000";


form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const formData = new FormData(form);
    const name = String(formData.get("name") || "").trim();
    const email = String(formData.get("email") || "").trim();

    status.textContent = "Sending…";

    try {
        const res = await fetch(`${API_BASE}/api/leads`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ name, email }),
        });

        if (res.ok) {
            const data = await res.json();
            status.textContent = `Thanks, ${data.name}! We will be in touch at ${data.email} (ID: ${data.id}).`;
            form.reset();
        } else {
            status.textContent = "Something went wrong. Please check your details and try again.";
        }
    } catch (error) {
        status.textContent = "Unable to reach the server. Make sure the backend is running.";
    }
});