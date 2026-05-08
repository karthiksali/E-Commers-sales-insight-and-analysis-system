function makeChart(id, labels, data, chartType) {
  const element = document.getElementById(id);
  if (!element) return;
  new Chart(element, {
    type: chartType,
    data: {
      labels: labels,
      datasets: [{
        label: 'Sales Amount',
        data: data,
        borderWidth: 1
      }]
    },
    options: {
      responsive: true,
      plugins: { legend: { display: chartType !== 'bar' } },
      scales: chartType === 'bar' ? { y: { beginAtZero: true } } : {}
    }
  });
}
makeChart('categoryChart', window.categoryLabels || [], window.categoryData || [], 'bar');
makeChart('paymentChart', window.paymentLabels || [], window.paymentData || [], 'doughnut');
