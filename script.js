// Global Charts
let frequencyChart, rulesChart, heatmapChart;

// Initialize Dashboard
document.addEventListener('DOMContentLoaded', function() {
    initCharts();
    loadData();
});

// Initialize Empty Charts
function initCharts() {
    const ctx1 = document.getElementById('frequencyChart').getContext('2d');
    frequencyChart = new Chart(ctx1, {
        type: 'bar',
        options: { responsive: true, maintainAspectRatio: false, scales: { y: { beginAtZero: true } } }
    });

    const ctx2 = document.getElementById('rulesChart').getContext('2d');
    rulesChart = new Chart(ctx2, {
        type: 'bar',
        options: { responsive: true, maintainAspectRatio: false, scales: { y: { beginAtZero: true, max: 1 } } }
    });

    const ctx3 = document.getElementById('heatmapChart').getContext('2d');
    heatmapChart = new Chart(ctx3, {
        type: 'matrix',
        options: { responsive: true, maintainAspectRatio: false }
    });
}

// Load Data from Python API
async function loadData() {
    try {
        const response = await fetch('/api/analysis');
        const data = await response.json();
        
        updateCharts(data);
        updateMetrics(data);
    } catch (error) {
        console.error('Error loading data:', error);
        // Mock data for demo
        updateCharts(mockData());
    }
}

// Update Charts with Apriori Results
function updateCharts(data) {
    // Product Frequency
    frequencyChart.data = {
        labels: data.product_frequency.map(item => `P${item.product_id}`),
        datasets: [{
            label: 'Frequency',
            data: data.product_frequency.map(item => item.count),
            backgroundColor: 'rgba(99, 102, 241, 0.8)',
            borderColor: 'rgba(99, 102, 241, 1)',
            borderRadius: 12
        }]
    };
    frequencyChart.update('none');

    // Top Rules
    rulesChart.data = {
        labels: data.top_rules.map(rule => rule.antecedents.join(' → ')),
        datasets: [{
            label: 'Confidence',
            data: data.top_rules.map(rule => rule.confidence),
            backgroundColor: 'rgba(34, 197, 94, 0.8)',
            borderColor: 'rgba(34, 197, 94, 1)',
            borderRadius: 12
        }]
    };
    rulesChart.update('none');

    // Heatmap (simplified correlation matrix)
    heatmapChart.data = {
        datasets: [{
            label: 'Association Strength',
            data: data.heatmap_data.flatMap(row => row.map((val, j) => ({x: j, y: row.index, value: val}))),
            backgroundColor(ctx) {
                const value = ctx.dataset.data[ctx.dataIndex].value;
                const alpha = value * 0.8;
                return `rgba(239, 68, 68, ${alpha})`;
            },
            width: ({chart}) => (chart.chartArea || {}).width / 12 - 2,
            height: ({chart}) => (chart.chartArea || {}).height / 12 - 2
        }]
    };
    heatmapChart.update('none');
}

// Update KPI Metrics
function updateMetrics(data) {
    document.querySelector('[data-metric="total_items"]').textContent = data.total_items;
    document.querySelector('[data-metric="total_transactions"]').textContent = data.total_transactions.toLocaleString();
    document.querySelector('[data-metric="top_support"]').textContent = (data.top_support || 0).toFixed(3);
    document.querySelector('[data-metric="top_confidence"]').textContent = (data.top_confidence || 0).toFixed(2);
}

// Refresh Button
function refreshData() {
    loadData();
}

// Mock Data (for demo without backend)
function mockData() {
    return {
        product_frequency: [
            {product_id: 123, count: 847}, {product_id: 456, count: 723}, 
            {product_id: 789, count: 692}, {product_id: 101, count: 583},
            // ... more
        ],
        top_rules: [
            {antecedents: ['P123', 'P456'], confidence: 0.92},
            {antecedents: ['P789'], confidence: 0.87},
            // ... more
        ],
        total_items: 2847,
        total_transactions: 12547,
        top_support: 0.285,
        top_confidence: 0.92,
        heatmap_data: Array(10).fill().map(() => Array(10).fill().map(() => Math.random()))
    };
}