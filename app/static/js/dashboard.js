let severityChart = null;
let eventsTimeChart = null;


async function getJSON(url) {

    const response = await fetch(url);

    if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
    }

    return response.json();
}


function setText(id, value) {

    const element = document.getElementById(id);

    if (element) {
        element.textContent = value;
    }
}


/* ================= OVERVIEW ================= */

async function loadOverview() {

    const response = await getJSON(
        "/api/dashboard/overview"
    );

    const data = response.data;

    setText("events", data.events);
    setText("alerts", data.alerts);
    setText("high-alerts", data.high_alerts);
    setText("critical-alerts", data.critical_alerts);
    setText("iocs", data.active_iocs);
    setText("risk-score", data.average_risk_score);
}


/* ================= SEVERITY CHART ================= */

async function loadSeverity() {

    const response = await getJSON(
        "/api/dashboard/severity"
    );

    const data = response.data;

    const labels = Object.keys(data);
    const values = Object.values(data);

    const canvas = document.getElementById(
        "severityChart"
    );

    if (severityChart) {
        severityChart.destroy();
    }

    severityChart = new Chart(canvas, {

        type: "doughnut",

        data: {

            labels: labels.map(
                item => item.toUpperCase()
            ),

            datasets: [{

                data: values,

                borderWidth: 2

            }]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {

                    position: "bottom",

                    labels: {

                        color: "#c9d4df",

                        padding: 18

                    }

                }

            }

        }

    });
}


/* ================= EVENT TYPES ================= */

async function loadEventTypes() {

    const response = await getJSON(
        "/api/dashboard/event-types"
    );

    const container = document.getElementById(
        "event-types"
    );

    container.innerHTML = Object.entries(
        response.data
    )
        .map(([type, count]) => `

            <div class="item">

                <span>
                    ${formatText(type)}
                </span>

                <span class="item-value">
                    ${count}
                </span>

            </div>

        `)
        .join("");
}


/* ================= SOURCE IPS ================= */

async function loadSourceIPs() {

    const response = await getJSON(
        "/api/dashboard/top-source-ips"
    );

    const container = document.getElementById(
        "source-ips"
    );

    container.innerHTML = response.data
        .map(item => `

            <div class="item">

                <span>
                    ${item.source_ip}
                </span>

                <span class="item-value">
                    ${item.events}
                </span>

            </div>

        `)
        .join("");
}


/* ================= HOSTS ================= */

async function loadHosts() {

    const response = await getJSON(
        "/api/dashboard/top-hosts"
    );

    const container = document.getElementById(
        "hosts"
    );

    container.innerHTML = response.data
        .map(item => `

            <div class="item">

                <span>
                    ${item.hostname}
                </span>

                <span class="item-value">
                    ${item.events}
                </span>

            </div>

        `)
        .join("");
}


/* ================= ALERT TABLE ================= */

async function loadAlerts() {

    const response = await getJSON(
        "/api/dashboard/alerts"
    );

    const alerts = response.data;

    setText(
        "alert-count",
        `${alerts.length} alerts`
    );

    const tbody = document.getElementById(
        "alerts-table-body"
    );

    if (!alerts.length) {

        tbody.innerHTML = `

            <tr>

                <td
                    colspan="9"
                    class="empty"
                >
                    No security alerts found.
                </td>

            </tr>

        `;

        return;
    }


    tbody.innerHTML = alerts
        .map(alert => `

            <tr>

                <td>
                    <strong>
                        #${alert.id}
                    </strong>
                </td>


                <td>

                    <div class="alert-title">
                        ${escapeHTML(
                            alert.title || "Unknown Alert"
                        )}
                    </div>

                    <div class="alert-rule">
                        ${escapeHTML(
                            alert.rule_name || "-"
                        )}
                    </div>

                </td>


                <td>

                    <span class="severity ${getSeverityClass(
                        alert.severity
                    )}">

                        ${escapeHTML(
                            alert.severity || "unknown"
                        )}

                    </span>

                </td>


                <td class="mono">

                    ${escapeHTML(
                        alert.source_ip || "-"
                    )}

                </td>


                <td>

                    ${escapeHTML(
                        alert.hostname || "-"
                    )}

                </td>


                <td>

                    <div class="mitre-technique">

                        ${escapeHTML(
                            alert.mitre_technique || "-"
                        )}

                    </div>

                    <small>

                        ${escapeHTML(
                            alert.mitre_tactic || ""
                        )}

                    </small>

                </td>


                <td>

                    <span class="score">

                        ${formatScore(
                            alert.risk_score
                        )}

                    </span>

                </td>


                <td>

                    <span class="score confidence">

                        ${formatScore(
                            alert.confidence_score
                        )}

                    </span>

                </td>


                <td>

                    <span class="status">

                        ${escapeHTML(
                            alert.status || "detected"
                        )}

                    </span>

                </td>

            </tr>

        `)
        .join("");
}


/* ================= EVENTS OVER TIME ================= */

async function loadEventsOverTime() {

    const response = await getJSON(
        "/api/hunting/search?limit=100"
    );

    const events = response.results || [];

    const grouped = {};

    events.forEach(event => {

        if (!event.timestamp) {
            return;
        }

        const date =
            event.timestamp.substring(0, 10);

        grouped[date] =
            (grouped[date] || 0) + 1;

    });


    const labels = Object.keys(grouped).sort();

    const values = labels.map(
        label => grouped[label]
    );


    const canvas = document.getElementById(
        "eventsTimeChart"
    );


    if (eventsTimeChart) {
        eventsTimeChart.destroy();
    }


    eventsTimeChart = new Chart(canvas, {

        type: "line",

        data: {

            labels: labels,

            datasets: [{

                label: "Security Events",

                data: values,

                tension: 0.35,

                fill: true,

                borderWidth: 2,

                pointRadius: 4

            }]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            scales: {

                x: {

                    ticks: {
                        color: "#7f8c9b"
                    },

                    grid: {
                        color: "#1b2734"
                    }

                },

                y: {

                    beginAtZero: true,

                    ticks: {
                        color: "#7f8c9b"
                    },

                    grid: {
                        color: "#1b2734"
                    }

                }

            },

            plugins: {

                legend: {

                    labels: {
                        color: "#c9d4df"
                    }

                }

            }

        }

    });
}


/* ================= THREAT HUNTING ================= */

async function hunt() {

    const params = new URLSearchParams();

    const ip = document
        .getElementById("hunt-ip")
        .value
        .trim();

    const host = document
        .getElementById("hunt-host")
        .value
        .trim();

    const severity = document
        .getElementById("hunt-severity")
        .value;

    const keyword = document
        .getElementById("hunt-keyword")
        .value
        .trim();


    if (ip) {
        params.set(
            "source_ip",
            ip
        );
    }

    if (host) {
        params.set(
            "hostname",
            host
        );
    }

    if (severity) {
        params.set(
            "severity",
            severity
        );
    }

    if (keyword) {
        params.set(
            "keyword",
            keyword
        );
    }

    params.set(
        "limit",
        "100"
    );


    const container =
        document.getElementById(
            "hunt-results"
        );


    container.innerHTML =
        "Searching...";


    try {

        const response = await getJSON(
            `/api/hunting/search?${params.toString()}`
        );


        if (!response.results.length) {

            container.innerHTML =
                '<div class="result">No matching events found.</div>';

            return;
        }


        container.innerHTML =
            response.results
                .map(event => `

                    <div class="result">

                        <div class="result-title">

                            ${formatText(
                                event.event_type
                            )}

                            ·

                            ${(
                                event.severity || ""
                            ).toUpperCase()}

                        </div>


                        <div class="result-meta">

                            ID:
                            ${event.id}

                            · Host:
                            ${escapeHTML(
                                event.hostname || "N/A"
                            )}

                            · Source:
                            ${escapeHTML(
                                event.source_ip || "N/A"
                            )}

                            ·

                            ${escapeHTML(
                                event.message || ""
                            )}

                        </div>

                    </div>

                `)
                .join("");

    }

    catch (error) {

        container.innerHTML =
            `<div class="result">
                Hunting error: ${escapeHTML(
                    error.message
                )}
            </div>`;

    }

}


/* ================= HELPERS ================= */

function formatText(value) {

    if (!value) {
        return "-";
    }

    return value
        .replaceAll("_", " ")
        .replace(/\b\w/g, c => c.toUpperCase());
}


function escapeHTML(value) {

    if (value === null || value === undefined) {
        return "";
    }

    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}


function getSeverityClass(severity) {

    return String(
        severity || "unknown"
    ).toLowerCase();

}


function formatScore(value) {

    if (
        value === null ||
        value === undefined
    ) {
        return "-";
    }

    return Number(value).toFixed(0);
}


/* ================= MAIN ================= */

async function loadDashboard() {

    try {

        await Promise.all([

            loadOverview(),

            loadSeverity(),

            loadEventTypes(),

            loadSourceIPs(),

            loadHosts(),

            loadAlerts(),

            loadEventsOverTime()

        ]);

    }

    catch (error) {

        console.error(
            "Dashboard loading failed:",
            error
        );

    }

}


document.addEventListener(
    "DOMContentLoaded",
    loadDashboard
);
