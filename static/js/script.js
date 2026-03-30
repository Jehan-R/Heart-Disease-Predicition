document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const resultContainer = document.getElementById('result-container');
    const resultMsg = document.getElementById('result-msg');
    const confidenceMsg = document.getElementById('confidence-msg');
    const loader = document.getElementById('loader');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Show loader and hide previous result
        loader.style.display = 'block';
        resultContainer.style.display = 'none';

        const formData = new FormData(form);
        const data = {};
        formData.forEach((value, key) => {
            data[key] = value;
        });

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data),
            });

            const result = await response.json();

            if (result.error) {
                alert('Error: ' + result.error);
            } else {
                resultMsg.textContent = result.prediction;
                confidenceMsg.textContent = 'Confidence: ' + result.confidence;
                
                // Color coding
                if (result.prediction.includes("No")) {
                    resultContainer.style.backgroundColor = '#e8f5e9';
                    resultMsg.style.color = '#27ae60';
                } else {
                    resultContainer.style.backgroundColor = '#fdeaea';
                    resultMsg.style.color = '#e74c3c';
                }
                
                resultContainer.style.display = 'block';
            }
        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred during prediction.');
        } finally {
            loader.style.display = 'none';
        }
    });

    // Data Visualization Logic
    async function loadStats() {
        try {
            const response = await fetch('/api/stats');
            const data = await response.json();

            if (data.error) {
                console.error('Stats Error:', data.error);
                return;
            }

            // Age Distribution Chart
            const ageCtx = document.getElementById('ageChart').getContext('2d');
            new Chart(ageCtx, {
                type: 'bar',
                data: {
                    labels: Object.keys(data.ageDistribution),
                    datasets: [{
                        label: 'Number of Patients',
                        data: Object.values(data.ageDistribution),
                        backgroundColor: '#3498db',
                        borderRadius: 5
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: { display: false }
                    },
                    scales: {
                        y: { beginAtZero: true }
                    }
                }
            });

            // Heart Disease Prevalence Chart
            const diseaseCtx = document.getElementById('diseaseChart').getContext('2d');
            new Chart(diseaseCtx, {
                type: 'doughnut',
                data: {
                    labels: Object.keys(data.overallDistribution),
                    datasets: [{
                        data: Object.values(data.overallDistribution),
                        backgroundColor: ['#27ae60', '#e74c3c'],
                        hoverOffset: 4
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: { position: 'bottom' }
                    }
                }
            });

        } catch (error) {
            console.error('Error loading stats:', error);
        }
    }

    loadStats();
});
