document.addEventListener("DOMContentLoaded", function () {
  var box = document.getElementById("official");
  var yearSel = document.getElementById("of-year"), unitSel = document.getElementById("of-unit");
  if (!box || !yearSel) { return; }
  var rows = JSON.parse(box.dataset.rows), charts = [];
  var colors = { District: "#6d28d9", City: "#db2777" };
  var labels = { cases: "Registered cases", rape_victims: "Rape victims", population_lakhs: "Population (lakhs)",
                 crime_rate: "Crime rate per lakh", chargesheet_rate: "Charge-sheeting rate %" };

  function get(year, unit, metric) {
    var r = rows.find(function (x) { return x.year === year && x.unit === unit && x.metric === metric; });
    return r ? r.value : null;
  }
  function draw() {
    var year = Number(yearSel.value);
    var units = unitSel.value ? [unitSel.value] : ["District", "City"];
    var cards = document.getElementById("of-cards");
    cards.textContent = "";
    units.forEach(function (unit) {
      Object.keys(labels).forEach(function (metric) {
        var col = document.createElement("div");
        col.className = "col-6 col-lg";
        var value = get(year, unit, metric);
        col.textContent = unit + " " + labels[metric] + " (" + year + ")";
        var big = document.createElement("div");
        big.className = "sr-stat-value";
        big.textContent = value === null ? "n/a" : value;
        col.appendChild(big);
        cards.appendChild(col);
      });
    });
    if (typeof Chart === "undefined") { return; }
    charts.forEach(function (c) { c.destroy(); });
    charts = [["of-trend", "line", [2023, 2024, 2025], "cases", "Trend of registered cases"],
              ["of-compare", "bar", [2023, 2024, 2025], "cases", "District vs City cases"],
              ["of-rape", "bar", [year], "rape_victims", "Rape victims"]].map(function (s) {
      return new Chart(document.getElementById(s[0]), {
        type: s[1],
        data: { labels: s[2], datasets: units.map(function (u) {
          return { label: u, backgroundColor: colors[u], borderColor: colors[u],
                   data: s[2].map(function (y) { return get(y, u, s[3]); }) };
        }) },
        options: { plugins: { title: { display: true, text: s[4] } }, scales: { y: { beginAtZero: true } } }
      });
    });
  }
  yearSel.addEventListener("change", draw);
  unitSel.addEventListener("change", draw);
  draw();
});
