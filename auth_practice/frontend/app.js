const API_URL = "http://127.0.0.1:8000";

async function register() {
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    const res = await fetch(`${API_URL}/register`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
    });
    const data = await res.json();
    alert(res.ok ? "Registered! Now click Login." : data.detail);
}

async function login() {
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    const res = await fetch(`${API_URL}/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        credentials: "include", // Allows browser to accept the HttpOnly cookie
        body: JSON.stringify({ email, password })
    });
    const data = await res.json();
    if (res.ok) {
        document.getElementById("status").innerText = "Status: Logged In (Cookie Set)";
        getProfile();
    } else {
        alert(data.detail);
    }
}

async function getProfile() {
    const res = await fetch(`${API_URL}/me`, {
        method: "GET",
        credentials: "include" // Sends the HttpOnly cookie automatically
    });
    const data = await res.json();
    if (res.ok) {
        document.getElementById("status").innerText = `Status: Authenticated as ${data.email}`;
        document.getElementById("profile-data").innerText = JSON.stringify(data, null, 2);
    } else {
        document.getElementById("status").innerText = "Status: Not Logged In";
        document.getElementById("profile-data").innerText = data.detail;
    }
}

async function logout() {
    await fetch(`${API_URL}/logout`, {
        method: "POST",
        credentials: "include"
    });
    document.getElementById("status").innerText = "Status: Logged Out";
    document.getElementById("profile-data").innerText = "";
}

// Check login state on page load
getProfile();
