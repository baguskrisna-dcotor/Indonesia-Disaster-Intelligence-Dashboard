// Dashboard-specific JavaScript for Indonesia Disaster Intelligence Dashboard

// Table functionality (moved from main animations.js for dashboard-specific features)
document.addEventListener('DOMContentLoaded', function() {
    // Only initialize table if it exists on this page
    const tableBody = document.getElementById('table-body');
    if (!tableBody) return; // Not on dashboard page

    const data = window.dashboardData || [];
    let filteredData = [...data];

    // Populate filters
    const years = [...new Set(data.map(item => item.Tahun))].sort((a, b) => b - a);
    const types = [...new Set(data.map(item => item['JENIS BENCANA']))].sort();

    const yearFilter = document.getElementById('year-filter');
    if (yearFilter) {
        years.forEach(year => {
            const option = document.createElement('option');
            option.value = year;
            option.textContent = year;
            yearFilter.appendChild(option);
        });
    }

    const typeFilter = document.getElementById('type-filter');
    if (typeFilter) {
        types.forEach(type => {
            const option = document.createElement('option');
            option.value = type;
            option.textContent = type;
            typeFilter.appendChild(option);
        });
    }

    // Render table
    function renderTable(data) {
        const tbody = document.getElementById('table-body');
        if (!tbody) return;

        tbody.innerHTML = '';

        const startIndex = 0;
        const endIndex = Math.min(data.length, 100); // Limit to 100 rows for performance
        const displayData = data.slice(startIndex, endIndex);

        displayData.forEach(item => {
            const row = document.createElement('tr');
            row.className = 'hover:bg-cyan/5 transition-colors duration-200';
            row.innerHTML = `
                <td class="px-6 py-4">${item['JENIS BENCANA']}</td>
                <td class="px-6 py-4">${item.Tahun}</td>
                <td class="px-6 py-4 font-semibold text-cyan">${item.Jumlah.toLocaleString()}</td>
            `;
            tbody.appendChild(row);
        });

        const showingCount = document.getElementById('showing-count');
        const totalCount = document.getElementById('total-count');
        if (showingCount) showingCount.textContent = displayData.length;
        if (totalCount) totalCount.textContent = data.length;
    }

    // Filter function
    function filterData() {
        const search = document.getElementById('search');
        const yearFilter = document.getElementById('year-filter');
        const typeFilter = document.getElementById('type-filter');

        if (!search || !yearFilter || !typeFilter) return;

        const searchTerm = search.value.toLowerCase();
        const year = yearFilter.value;
        const type = typeFilter.value;

        filteredData = data.filter(item => {
            const matchesSearch = item['JENIS BENCANA'].toLowerCase().includes(searchTerm) ||
                                item.Tahun.toString().includes(searchTerm) ||
                                item.Jumlah.toString().includes(searchTerm);
            const matchesYear = !year || item.Tahun == year;
            const matchesType = !type || item['JENIS BENCANA'] === type;
            return matchesSearch && matchesYear && matchesType;
        });
        renderTable(filteredData);
    }

    // Event listeners
    const searchInput = document.getElementById('search');
    const yearSelect = document.getElementById('year-filter');
    const typeSelect = document.getElementById('type-filter');

    if (searchInput) searchInput.addEventListener('input', filterData);
    if (yearSelect) yearSelect.addEventListener('change', filterData);
    if (typeSelect) typeSelect.addEventListener('change', filterData);

    // Initial render
    if (data.length > 0) {
        renderTable(data);
    }
});