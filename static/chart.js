document.addEventListener("DOMContentLoaded", function () {
  const ctx = document.getElementById('accuracyChart').getContext('2d');

  const labels = JSON.parse(document.getElementById('chart-labels').textContent);
  const data = JSON.parse(document.getElementById('chart-data').textContent);

 new Chart(ctx, {
  type: 'bar',
  data: {
    labels: labels,
    datasets: [{
      label: 'Accuracy (%)',
      data: data,
      backgroundColor: 'rgba(7, 31, 46, 0.6)',
      borderColor: 'rgb(124, 105, 47)',
      borderWidth: 1
    }]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    scales: {
      y: {
        beginAtZero: true,
        max: 100,   // scale to 100%
        ticks: {
          callback: function(value) {
            return value + '%';
          }
        }
      }
    }
  }
});
});