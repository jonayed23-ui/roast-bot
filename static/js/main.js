async function getRoast() {
    const username = document.getElementById("username").value.trim();
    const btn = document.getElementById("roastBtn");

    // Validation
    if (!username) {
        showError("⚠️ Username দাও!");
        return;
    }

    // UI reset করো
    hideAll();
    showLoading(true);
    btn.disabled = true;

    try {
        // Backend এ request পাঠাও
        const response = await fetch("/roast", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ username })
        });

        const data = await response.json();

        if (!response.ok) {
            showError(data.error || "কিছু একটা সমস্যা হয়েছে!");
            return;
        }

        // Profile দেখাও
        showProfile(data.profile);

        // Roast দেখাও
        showRoast(data.roast);

        // Result section দেখাও
        document.getElementById("result").style.display = "flex";

    } catch (err) {
        showError("Server এর সাথে connect হচ্ছে না। আবার try করো!");
    } finally {
        showLoading(false);
        btn.disabled = false;
    }
}

function showProfile(profile) {
    document.getElementById("profileName").textContent =
        `${profile.name} (@${profile.username})`;
    document.getElementById("profileBio").textContent = profile.bio;
    document.getElementById("statStars").textContent = profile.total_stars;
    document.getElementById("statFollowers").textContent = profile.followers;
    document.getElementById("statRepos").textContent = profile.public_repos;
    document.getElementById("statLang").textContent = profile.top_language;
}

function showRoast(roast) {
    document.getElementById("roastText").textContent = roast;
}

function showLoading(show) {
    document.getElementById("loading").style.display = show ? "block" : "none";
}

function showError(msg) {
    const box = document.getElementById("errorBox");
    box.textContent = msg;
    box.style.display = "block";
    showLoading(false);
}

function hideAll() {
    document.getElementById("errorBox").style.display = "none";
    document.getElementById("result").style.display = "none";
}

function copyRoast() {
    const text = document.getElementById("roastText").textContent;
    navigator.clipboard.writeText(text).then(() => {
        const btn = document.querySelector(".share-btn");
        btn.textContent = "✅ Copied!";
        setTimeout(() => btn.textContent = "📋 Copy Roast", 2000);
    });
}

// Enter key দিয়েও চালানো যাবে
document.getElementById("username").addEventListener("keypress", function(e) {
    if (e.key === "Enter") getRoast();
});