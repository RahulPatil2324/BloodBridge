/**
 * BloodBridge Client-Side Interactions
 */

document.addEventListener('DOMContentLoaded', () => {
    // 1. Mobile Sidebar Toggle Logic
    const toggleBtn = document.getElementById('sidebar-toggle');
    const sidebar = document.querySelector('.sidebar');
    
    // Create overlay element dynamically if not present
    let overlay = document.querySelector('.sidebar-overlay');
    if (!overlay && sidebar) {
        overlay = document.createElement('div');
        overlay.className = 'sidebar-overlay';
        document.body.appendChild(overlay);
    }
    
    if (toggleBtn && sidebar && overlay) {
        toggleBtn.addEventListener('click', () => {
            sidebar.classList.toggle('open');
            overlay.classList.toggle('show');
        });
        
        overlay.addEventListener('click', () => {
            sidebar.classList.remove('open');
            overlay.classList.remove('show');
        });
    }

    // 2. Real-time Client-Side Table Search (Filter)
    const tableSearch = document.getElementById('table-search-input');
    const dataTable = document.querySelector('table');
    
    if (tableSearch && dataTable) {
        const rows = dataTable.querySelectorAll('tbody tr:not(.header-row)'); // exclude headers if headers are in tbody
        const headers = dataTable.querySelectorAll('th');
        
        tableSearch.addEventListener('input', (e) => {
            const val = e.target.value.toLowerCase().trim();
            
            rows.forEach(row => {
                if (row.querySelector('th')) return; // skip header row if any
                
                const cells = row.querySelectorAll('td');
                let found = false;
                
                cells.forEach(cell => {
                    if (cell.textContent.toLowerCase().includes(val)) {
                        found = true;
                    }
                });
                
                if (found) {
                    row.style.display = '';
                } else {
                    row.style.display = 'none';
                }
            });
        });
    }

    // 3. Dynamic Priority & Status Badge Accent Colors (for modern visual cues)
    const badges = document.querySelectorAll('.badge');
    badges.forEach(badge => {
        const text = badge.textContent.toLowerCase().trim();
        if (text.includes('high') || text.includes('emergency')) {
            badge.classList.add('priority-high');
        } else if (text.includes('medium')) {
            badge.classList.add('priority-medium');
        } else if (text.includes('low')) {
            badge.classList.add('priority-low');
        } else if (text.includes('pending')) {
            badge.classList.add('status-pending');
        } else if (text.includes('accepted') || text.includes('approved')) {
            badge.classList.add('status-accepted');
        } else if (text.includes('completed')) {
            badge.classList.add('status-completed');
        }
    });

    // 4. Animate Stat Cards on load
    const cards = document.querySelectorAll('.stat-card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(15px)';
        card.style.transition = 'all 0.4s ease-out';
        
        setTimeout(() => {
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, 100 * index);
    });
});
