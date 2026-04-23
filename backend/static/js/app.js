document.getElementById("optimize_btn").addEventListener("click", async () => {
    const alpha = parseFloat(document.getElementById("alpha").value);
    const beta = parseFloat(document.getElementById("beta").value);
    const beam_width = parseInt(document.getElementById("beam_width").value);

    document.getElementById("loading").style.display = "block";
    document.getElementById("result_card").style.display = "none";
    document.getElementById("error_card").style.display = "none";

    try {
        const response = await fetch("/optimize", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ alpha, beta, beam_width })
        });
        const data = await response.json();

        if (!response.ok) throw new Error(data.message || "Ошибка сервера");

        // отобразить маршрут
        renderRoute(data);
        document.getElementById("result_card").style.display = "block";
    } catch (err) {
        document.getElementById("error_message").innerText = err.message;
        document.getElementById("error_card").style.display = "block";
    } finally {
        document.getElementById("loading").style.display = "none";
    }
});

function renderRoute(data) {
    const route = data.best_route;
    // Таймлайн
    const timelineDiv = document.getElementById("routeTimeline");
    timelineDiv.innerHTML = route.map(city => `<div class="route-node">${city}</div>`).join('<div class="route-arrow">→</div>');

    // Статистика
    document.getElementById("statsGrid").innerHTML = `
        <div class="stat-card"><div class="stat-value">${data.total_time.toFixed(1)}</div><div class="stat-label">Часов</div></div>
        <div class="stat-card"><div class="stat-value">${data.total_cost.toFixed(0)}</div><div class="stat-label">$</div></div>
        <div class="stat-card"><div class="stat-value">${route.length}</div><div class="stat-label">Гран-при</div></div>
    `;

    // Детали переходов
    const transitionsDiv = document.getElementById("transitionsList");
    transitionsDiv.innerHTML = data.transitions.map((t, i) => `
        <div class="transition-item">
            <div class="transition-num">${i+1}</div>
            <div class="transition-route">${t.from} → ${t.to}</div>
            <div class="transport-badge-small ${getTransportClass(t.transport)}">${t.transport}</div>
            <div class="transition-time">⏱ ${t.time.toFixed(1)} ч</div>
            <div class="transition-cost">💰 ${t.cost.toFixed(0)} $</div>
        </div>
    `).join('');

    // График (Chart.js)
    const ctx = document.getElementById("comparisonChart").getContext("2d");
    if (window.myChart) window.myChart.destroy();
    window.myChart = new Chart(ctx, {
        type: "bar",
        data: {
            labels: data.transitions.map((_, i) => `Переход ${i+1}`),
            datasets: [
                { label: "Время (ч)", data: data.transitions.map(t => t.time), backgroundColor: "#ffaa44" },
                { label: "Стоимость ($)", data: data.transitions.map(t => t.cost), backgroundColor: "#44ffaa" }
            ]
        },
        options: { responsive: true, maintainAspectRatio: true }
    });
}

function getTransportClass(transport) {
    if (transport === "Грузовик") return "truck";
    if (transport === "Самолет") return "plane";
    return "ship";
}