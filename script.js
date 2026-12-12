
const searchInput = document.getElementById("searchInput");
const suggestionsList = document.getElementById("suggestionsList");
const historyList = document.getElementById("historyList");
const clearButton = document.getElementById("clearButton");
const statusText = document.getElementById("status");

let userId = localStorage.getItem("autocomplete_user_id");

if (!userId) {
    userId = "user_" + Date.now();
    localStorage.setItem("autocomplete_user_id", userId);
}

let controller = null;

async function getSuggestions(prefix) {
    if (controller) {
        controller.abort();
    }

    controller = new AbortController();

    try {
        const response = await fetch(
            `/suggest?prefix=${encodeURIComponent(prefix)}&user_id=${encodeURIComponent(userId)}`,
            { signal: controller.signal }
        );

        if (!response.ok) {
            throw new Error("Could not load suggestions");
        }

        const suggestions = await response.json();

        suggestionsList.innerHTML = "";

        if (suggestions.length === 0) {
            suggestionsList.innerHTML = "<li>No suggestions found</li>";
            return;
        }

        suggestions.forEach(item => {
            const li = document.createElement("li");

            li.className = "suggestion-item";
            li.textContent = `${item.word} (Score: ${item.score})`;

            li.addEventListener("click", () => {
                selectSuggestion(item.word);
            });

            suggestionsList.appendChild(li);
        });

        statusText.textContent =
            `${suggestions.length} suggestions found`;

    } catch (error) {
        if (error.name !== "AbortError") {
            statusText.textContent = "Error loading suggestions";
        }
    }
}

async function selectSuggestion(word) {
    searchInput.value = word;

    await fetch("/record", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            user_id: userId,
            word: word
        })
    });

    statusText.textContent = "Search recorded successfully!";

    loadHistory();
}

async function loadHistory() {
    try {
        const response = await fetch(
            `/history?user_id=${encodeURIComponent(userId)}`
        );

        const history = await response.json();

        historyList.innerHTML = "";

        if (history.length === 0) {
            historyList.innerHTML = "<li>No recent searches</li>";
            return;
        }

        history.forEach(word => {
            const li = document.createElement("li");
            li.textContent = word;
            historyList.appendChild(li);
        });

    } catch (error) {
        historyList.innerHTML = "<li>Could not load history</li>";
    }
}

searchInput.addEventListener("input", () => {
    const prefix = searchInput.value.trim();

    if (prefix.length === 0) {
        suggestionsList.innerHTML = "";
        statusText.textContent = "";
        return;
    }

    getSuggestions(prefix);
});

clearButton.addEventListener("click", () => {
    if (controller) {
        controller.abort();
    }

    searchInput.value = "";
    suggestionsList.innerHTML = "";
    statusText.textContent = "";
    searchInput.focus();
});

loadHistory();
