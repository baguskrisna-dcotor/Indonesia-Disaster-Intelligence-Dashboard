// Animations and Interactive Features for Indonesia Disaster Intelligence Dashboard

// Counter animation for statistics
function animateCounter(element, target, duration = 2000) {
    const start = 0;
    const startTime = performance.now();

    function updateCounter(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);

        // Easing function for smooth animation
        const easeOutQuart = 1 - Math.pow(1 - progress, 4);
        const current = Math.floor(start + (target - start) * easeOutQuart);

        element.textContent = current.toLocaleString();

        if (progress < 1) {
            requestAnimationFrame(updateCounter);
        } else {
            element.textContent = target.toLocaleString();
        }
    }

    requestAnimationFrame(updateCounter);
}

// Initialize counter animations
function initCounters() {
    const counters = document.querySelectorAll('.stat-counter');

    counters.forEach(counter => {
        const target = parseInt(counter.getAttribute('data-target'));
        if (target) {
            animateCounter(counter, target);
        }
    });
}

// Loading animation
function showLoading() {
    const overlay = document.createElement('div');
    overlay.className = 'loading-overlay show';
    overlay.innerHTML = `
        <div class="text-center">
            <div class="loading-spinner"></div>
            <p class="text-cyan mt-4">Loading Dashboard...</p>
        </div>
    `;
    document.body.appendChild(overlay);

    setTimeout(() => {
        overlay.classList.remove('show');
        setTimeout(() => overlay.remove(), 300);
    }, 1500);
}

// Fade in elements on scroll
function initScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-fade-in');
            }
        });
    }, observerOptions);

    document.querySelectorAll('.animate-on-scroll').forEach(el => {
        observer.observe(el);
    });
}

// Smooth scroll navigation
function initSmoothScroll() {
    const navLinks = document.querySelectorAll('a[href^="#"]');

    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('href');
            const targetSection = document.querySelector(targetId);

            if (targetSection) {
                // Close mobile sidebar if open
                const sidebar = document.getElementById('sidebar');
                const overlay = document.getElementById('sidebar-overlay');
                if (sidebar && overlay) {
                    sidebar.classList.add('-translate-x-full');
                    overlay.classList.add('hidden');
                }

                // Use scrollIntoView for more reliable smooth scrolling
                targetSection.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start',
                    inline: 'nearest'
                });
            } else {
                console.warn(`Section with id "${targetId}" not found. Available sections:`, document.querySelectorAll('section[id]').forEach(s => console.log(s.id)));
            }
        });
    });
}

// Sidebar functionality
function initSidebar() {
    const sidebar = document.getElementById('sidebar');
    const toggle = document.getElementById('sidebar-toggle');
    const overlay = document.getElementById('sidebar-overlay');

    if (toggle && overlay) {
        toggle.addEventListener('click', () => {
            sidebar.classList.toggle('-translate-x-full');
            overlay.classList.toggle('hidden');
        });

        overlay.addEventListener('click', () => {
            sidebar.classList.add('-translate-x-full');
            overlay.classList.add('hidden');
        });
    }

    // Highlight active page
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('#sidebar nav a');

    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('bg-cyan/20', 'text-cyan');
            link.classList.remove('text-gray-300');
        }
    });
}

// Tech stack hover effects
function initTechStackAnimations() {
    const techCards = document.querySelectorAll('.tech-card');

    techCards.forEach(card => {
        card.addEventListener('mouseenter', () => {
            card.style.transform = 'translateY(-10px) scale(1.05)';
            card.style.boxShadow = '0 20px 40px rgba(6, 182, 212, 0.3)';
        });

        card.addEventListener('mouseleave', () => {
            card.style.transform = 'translateY(0) scale(1)';
            card.style.boxShadow = '0 8px 32px rgba(0, 0, 0, 0.3)';
        });
    });
}

// Timeline animations
function initTimelineAnimations() {
    const timelineItems = document.querySelectorAll('.animate-on-scroll');

    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry, index) => {
            if (entry.isIntersecting) {
                setTimeout(() => {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }, index * 200); // Staggered animation
            }
        });
    }, { threshold: 0.1 });

    timelineItems.forEach(item => {
        item.style.opacity = '0';
        item.style.transform = 'translateY(30px)';
        item.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(item);
    });
}

// Achievement card animations
function initAchievementAnimations() {
    const achievementCards = document.querySelectorAll('.achievement-card');

    achievementCards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
        card.classList.add('animate-fade-in');
    });
}

// Scroll reveal animations
function initScrollReveal() {
    const revealElements = document.querySelectorAll('.animate-on-scroll');

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-fade-in');
            }
        });
    }, {
        threshold: 0.1,
        rootMargin: '0px 0px -100px 0px'
    });

    revealElements.forEach(el => {
        observer.observe(el);
    });
}

// Chart enhancements
function enhanceCharts() {
    // Add loading state to charts
    const chartContainers = document.querySelectorAll('.chart-container');

    chartContainers.forEach(container => {
        const chart = container.querySelector('[id^="chart-"]');
        if (chart) {
            chart.style.opacity = '0';
            chart.style.transition = 'opacity 0.5s ease';

            // Simulate loading
            setTimeout(() => {
                chart.style.opacity = '1';
            }, 500);
        }
    });
}

// Export functionality
function initExportFeatures() {
    // CSV Download
    const csvButton = document.getElementById('download-csv');
    if (csvButton) {
        csvButton.addEventListener('click', () => {
            window.location.href = '/download/csv';
        });
    }

    // Chart PNG export (using Plotly's built-in functionality)
    const pngButtons = document.querySelectorAll('.download-png');
    pngButtons.forEach(button => {
        button.addEventListener('click', () => {
            const chartId = button.getAttribute('data-chart');
            const chart = document.getElementById(chartId);
            if (chart && chart.data) {
                // Use Plotly's downloadImage
                Plotly.downloadImage(chart, {format: 'png', filename: 'disaster-chart'});
            }
        });
    });
}

// Initialize everything when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initCounters();
    initScrollAnimations();
    initSidebar();
    initTechStackAnimations();
    initTimelineAnimations();
    initAchievementAnimations();
    initScrollReveal();
    enhanceCharts();
    initExportFeatures();

    // Initialize smooth scroll after a short delay to ensure all sections are rendered
    setTimeout(() => {
        initSmoothScrollWithRetry();
    }, 500);

    // Add loading animation on page load
    showLoading();
});

// Check if all sections are loaded
function checkSectionsLoaded() {
    const requiredSections = ['#timeline', '#techstack', '#about'];
    return requiredSections.every(selector => {
        const element = document.querySelector(selector);
        if (!element) {
            console.warn(`Section ${selector} not found`);
            return false;
        }
        return true;
    });
}

// Initialize smooth scroll with retry mechanism
function initSmoothScrollWithRetry(maxRetries = 10) {
    let retries = 0;

    const tryInit = () => {
        if (checkSectionsLoaded()) {
            initSmoothScroll();
            console.log('✅ Smooth scroll initialized successfully');
        } else if (retries < maxRetries) {
            retries++;
            console.log(`⏳ Waiting for sections to load... (attempt ${retries}/${maxRetries})`);
            setTimeout(tryInit, 300);
        } else {
            console.warn('❌ Failed to initialize smooth scroll - sections not found after maximum retries');
            // Still try to initialize with whatever sections are available
            initSmoothScroll();
        }
    };

    tryInit();
}

// Utility functions
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

// Add number formatting to stats
document.addEventListener('DOMContentLoaded', function() {
    const statElements = document.querySelectorAll('.stat-number');
    statElements.forEach(el => {
        const num = parseInt(el.textContent);
        if (!isNaN(num)) {
            el.setAttribute('data-target', num);
            el.classList.add('stat-counter');
            el.textContent = '0';
        }
    });
});
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('bg-cyan/20', 'text-cyan');
            link.classList.remove('text-gray-300');
        }
    });
}

// Chart enhancements
function enhanceCharts() {
    // Add loading state to charts
    const chartContainers = document.querySelectorAll('.chart-container');

    chartContainers.forEach(container => {
        const chart = container.querySelector('[id^="chart-"]');
        if (chart) {
            chart.style.opacity = '0';
            chart.style.transition = 'opacity 0.5s ease';

            // Simulate loading
            setTimeout(() => {
                chart.style.opacity = '1';
            }, 500);
        }
    });
}

// Export functionality
function initExportFeatures() {
    // CSV Download
    const csvButton = document.getElementById('download-csv');
    if (csvButton) {
        csvButton.addEventListener('click', () => {
            window.location.href = '/download/csv';
        });
    }

    // Chart PNG export (using Plotly's built-in functionality)
    const pngButtons = document.querySelectorAll('.download-png');
    pngButtons.forEach(button => {
        button.addEventListener('click', () => {
            const chartId = button.getAttribute('data-chart');
            const chart = document.getElementById(chartId);
            if (chart && chart.data) {
                // Use Plotly's downloadImage
                Plotly.downloadImage(chart, {format: 'png', filename: 'disaster-chart'});
            }
        });
    });
}

// Initialize everything when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initCounters();
    initScrollAnimations();
    initSidebar();
    enhanceCharts();
    initExportFeatures();

    // Add loading animation on page load
    showLoading();
});

// Utility functions
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

// Add number formatting to stats
document.addEventListener('DOMContentLoaded', function() {
    const statElements = document.querySelectorAll('.stat-number');
    statElements.forEach(el => {
        const num = parseInt(el.textContent);
        if (!isNaN(num)) {
            el.setAttribute('data-target', num);
            el.classList.add('stat-counter');
            el.textContent = '0';
        }
    });
});