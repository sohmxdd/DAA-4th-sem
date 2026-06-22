// ===== GLOBAL VARIABLES =====

const MAX_HISTORY = 5;

// ===== FORM SUBMISSION HANDLER =====

document.addEventListener('DOMContentLoaded', function () {
    // Load history on page load
    loadHistory();

    // Form submission
    const form = document.getElementById('routeForm');
    if (form) {
        form.addEventListener('submit', handleFormSubmit);
    }
});

async function handleFormSubmit(e) {
    e.preventDefault();

    const source = document.getElementById('source').value.trim();
    const destination = document.getElementById('destination').value.trim();
    const errorDiv = document.getElementById('error');

    // Validation
    if (!source || !destination) {
        showError('Please select both source and destination cities');
        return;
    }

    if (source === destination) {
        showError('Source and destination cannot be the same');
        return;
    }

    // Send request to backend
    try {
        const response = await fetch('/find-route', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                source: source,
                destination: destination
            })
        });

        const data = await response.json();

        if (data.status === 'success') {
            // Save to history
            saveToHistory(source, destination, data.distance);

            // Redirect to result page
            displayResult(data.path, data.distance, data.cities_visited);
        } else {
            showError(data.message || 'An error occurred');
        }
    } catch (error) {
        showError('Network error: ' + error.message);
    }
}

// ===== ERROR HANDLING =====

function showError(message) {
    const errorDiv = document.getElementById('error');
    if (errorDiv) {
        errorDiv.textContent = message;
        errorDiv.style.display = 'block';
        setTimeout(() => {
            errorDiv.style.display = 'none';
        }, 5000);
    }
}

// ===== RESULT DISPLAY =====

function displayResult(path, distance, citiesVisited) {
    // Create result HTML
    let pathDisplay = path.join(' → ');

    const resultHTML = `
        <div class="result-item">
            <div class="result-label">📍 Route Path:</div>
            <div class="path-display">${pathDisplay}</div>
        </div>
        <div class="result-item">
            <div class="result-label">📏 Total Distance:</div>
            <div class="result-value">${distance} km</div>
        </div>
        <div class="result-item">
            <div class="result-label">🏙️ Cities Visited:</div>
            <div class="result-value">${citiesVisited} cities</div>
        </div>
    `;

    // If we're on result page, show results
    const resultContent = document.getElementById('resultContent');
    if (resultContent) {
        resultContent.innerHTML = resultHTML;
    } else {
        // On home page, redirect to result page with data
        // Store in session storage and redirect
        sessionStorage.setItem('result', JSON.stringify({
            path: path,
            distance: distance,
            citiesVisited: citiesVisited
        }));
        window.location.href = '/result';
    }
}

// ===== HISTORY MANAGEMENT =====

function saveToHistory(source, destination, distance) {
    let history = JSON.parse(localStorage.getItem('routeHistory')) || [];

    // Create history entry
    const entry = {
        source: source,
        destination: destination,
        distance: distance,
        timestamp: new Date().toLocaleTimeString()
    };

    // Add to beginning
    history.unshift(entry);

    // Keep only last 5
    if (history.length > MAX_HISTORY) {
        history = history.slice(0, MAX_HISTORY);
    }

    localStorage.setItem('routeHistory', JSON.stringify(history));
}

function loadHistory() {
    const historyDiv = document.getElementById('history');
    if (!historyDiv) return;

    let history = JSON.parse(localStorage.getItem('routeHistory')) || [];

    if (history.length === 0) {
        historyDiv.innerHTML = '<p style="color: var(--text-secondary);">No search history yet</p>';
        return;
    }

    let historyHTML = '';
    history.forEach((entry, index) => {
        historyHTML += `
            <div class="history-item" onclick="useHistoryEntry(${index})">
                ${entry.source} → ${entry.destination}
                <br>
                <small>${entry.distance} km | ${entry.timestamp}</small>
            </div>
        `;
    });

    historyDiv.innerHTML = historyHTML;
}

function useHistoryEntry(index) {
    let history = JSON.parse(localStorage.getItem('routeHistory')) || [];
    const entry = history[index];

    document.getElementById('source').value = entry.source;
    document.getElementById('destination').value = entry.destination;
}

// ===== UTILITY FUNCTIONS =====

function randomCities() {
    const selects = document.querySelectorAll('select');
    if (selects.length < 2) return;

    const options = Array.from(selects[0].options).map(opt => opt.value).filter(val => val);

    // Get random indices
    let sourceIdx = Math.floor(Math.random() * options.length);
    let destIdx = Math.floor(Math.random() * options.length);

    // Ensure they're different
    while (destIdx === sourceIdx) {
        destIdx = Math.floor(Math.random() * options.length);
    }

    document.getElementById('source').value = options[sourceIdx];
    document.getElementById('destination').value = options[destIdx];
}

function goHome() {
    window.location.href = '/';
}

function resetForm() {
    const form = document.getElementById('routeForm');
    if (form) {
        form.reset();
    }
}

// ===== CHECK FOR RESULT PAGE AND DISPLAY =====

window.addEventListener('load', function () {
    const result = sessionStorage.getItem('result');
    if (result) {
        const data = JSON.parse(result);
        const resultContent = document.getElementById('resultContent');
        if (resultContent) {
            let pathDisplay = data.path.join(' → ');
            const resultHTML = `
                <div class="result-item">
                    <div class="result-label">📍 Route Path:</div>
                    <div class="path-display">${pathDisplay}</div>
                </div>
                <div class="result-item">
                    <div class="result-label">📏 Total Distance:</div>
                    <div class="result-value">${data.distance} km</div>
                </div>
                <div class="result-item">
                    <div class="result-label">🏙️ Cities Visited:</div>
                    <div class="result-value">${data.citiesVisited} cities</div>
                </div>
            `;
            resultContent.innerHTML = resultHTML;
            sessionStorage.removeItem('result');
        }
    }
});
