# Postman Visualization Scripts

Copy these scripts into the **Tests** or **Visualize** tab of your Postman requests to see the UI.

## 1. Root Endpoint (`GET /`)
Use this for the health check endpoint.

```javascript
const template = `
<style>
    .container { font-family: system-ui; padding: 20px; max-width: 400px; }
    .card { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 12px; padding: 24px; color: white; box-shadow: 0 10px 40px rgba(102, 126, 234, 0.3); }
    .header { display: flex; align-items: center; margin-bottom: 20px; }
    .status-badge { display: inline-flex; align-items: center; padding: 6px 12px; border-radius: 20px; font-size: 12px; font-weight: 600; text-transform: uppercase; }
    .status-ok { background-color: #10b981; color: white; }
    .status-error { background-color: #ef4444; color: white; }
    .service-name { font-size: 24px; font-weight: 700; margin: 16px 0 8px 0; }
    .label { font-size: 11px; text-transform: uppercase; opacity: 0.8; margin-bottom: 4px; }
    .info-row { display: flex; justify-content: space-between; margin-top: 20px; padding-top: 16px; border-top: 1px solid rgba(255,255,255,0.2); }
    .info-value { font-size: 18px; font-weight: 600; }
    .info-label { font-size: 10px; text-transform: uppercase; opacity: 0.7; margin-top: 4px; }
    .pulse { width: 8px; height: 8px; border-radius: 50%; background-color: #10b981; margin-right: 8px; animation: pulse 2s infinite; }
    @keyframes pulse { 0% { opacity: 1; transform: scale(1); } 50% { opacity: 0.5; transform: scale(1.1); } 100% { opacity: 1; transform: scale(1); } }
</style>
<div class="container"><div class="card"><div class="header">{{#if isOk}}<div class="pulse"></div>{{/if}}<span class="status-badge {{statusClass}}">{{status}}</span></div><div class="label">Service</div><div class="service-name">{{service}}</div><div class="info-row"><div class="info-item"><div class="info-value">{{statusCode}}</div><div class="info-label">Status Code</div></div><div class="info-item"><div class="info-value">{{healthStatus}}</div><div class="info-label">Health</div></div></div></div></div>
`;

function createPayload() {
    const response = pm.response.json();
    const isOk = response.status === 'ok';
    return {
        status: response.status || 'N/A',
        service: response.service || 'Unknown Service',
        statusCode: pm.response.code,
        isOk: isOk,
        statusClass: isOk ? 'status-ok' : 'status-error',
        healthStatus: isOk ? 'Healthy' : 'Unhealthy'
    };
}
pm.visualizer.set(template, createPayload());
```

## 2. Analyze Endpoint (`POST /analyze`) - General
Use this for general Q&A visualization.

```javascript
const template = `
<style>
    :root { --primary: #6366f1; --secondary: #a855f7; --bg-card: #1e1e2e; --text-main: #ffffff; --text-muted: #94a3b8; --success: #10b981; }
    body { font-family: 'Inter', system-ui; background-color: #0f172a; margin: 0; padding: 24px; color: var(--text-main); }
    .container { max-width: 800px; margin: 0 auto; display: flex; flex-direction: column; gap: 24px; }
    .answer-card { background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(168, 85, 247, 0.1) 100%); border: 1px solid rgba(99, 102, 241, 0.3); border-radius: 16px; padding: 24px; position: relative; overflow: hidden; }
    .answer-card::before { content: ''; position: absolute; top: 0; left: 0; width: 4px; height: 100%; background: linear-gradient(to bottom, var(--primary), var(--secondary)); }
    .card-label { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 1.5px; color: var(--secondary); margin-bottom: 12px; display: flex; align-items: center; gap: 8px; }
    .answer-text { font-size: 18px; line-height: 1.6; font-weight: 400; }
    .tech-card { background-color: var(--bg-card); border-radius: 12px; padding: 20px; border: 1px solid #334155; }
    .code-block { background-color: #0f172a; padding: 12px; border-radius: 8px; font-family: monospace; font-size: 13px; color: #e2e8f0; margin-top: 8px; white-space: pre-wrap; border: 1px solid #334155; }
    .badge { display: inline-block; padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600; text-transform: uppercase; background-color: rgba(16, 185, 129, 0.2); color: var(--success); margin-left: auto; }
</style>
<div class="container"><div class="answer-card"><div class="card-label"><span>✨ AI Insight</span>{{#if confidence}}<span class="badge">{{confidence}} Confidence</span>{{/if}}</div><div class="answer-text">{{answer}}</div></div><div class="tech-card"><div class="card-label">Generated ShopifyQL</div><div class="code-block">{{generated_query}}</div></div></div>
`;

function createPayload() {
    const response = pm.response.json();
    const details = response.analysis_details || {};
    return {
        answer: response.answer || "No answer generated.",
        generated_query: details.generated_query || "N/A",
        confidence: details.confidence ? details.confidence.toUpperCase() : null
    };
}
pm.visualizer.set(template, createPayload());
```

## 3. Analyze Endpoint - Sales Chart
Use this specifically when asking "How are my sales?" to generate a bar chart.

```javascript
/* Include Chart.js via CDN in Postman first */
var template = `
<div style="padding: 20px; font-family: system-ui;">
    <h2 style="text-align: center; color: #333; margin-bottom: 20px;">Sales by Product</h2>
    <canvas id="salesChart" height="100"></canvas>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/2.5.0/Chart.min.js"></script>
<script>
    var ctx = document.getElementById("salesChart").getContext("2d");
    var salesChart = new Chart(ctx, {
        type: "bar",
        data: { labels: [], datasets: [{ label: "Sales ($)", data: [], backgroundColor: "rgba(102, 126, 234, 0.8)" }] },
        options: { responsive: true, scales: { yAxes: [{ ticks: { beginAtZero: true } }] } }
    });
    pm.getData(function (err, value) {
        if (value && value.products && value.sales) {
            salesChart.data.labels = value.products;
            salesChart.data.datasets[0].data = value.sales;
            salesChart.update();
        }
    });
</script>
`;

function constructVisualizerPayload() {
    var response = pm.response.json();
    var rawData = response.analysis_details && response.analysis_details.raw_data;
    var products = [];
    var sales = [];
    if (rawData && rawData.rows) {
        rawData.rows.forEach(function(row) {
            products.push(row[0]);
            sales.push(row[1]);
        });
    }
    return { products: products, sales: sales };
}
pm.visualizer.set(template, constructVisualizerPayload());
```
