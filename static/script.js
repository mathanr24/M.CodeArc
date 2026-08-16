// =========================================================
// M.CodeArc - Interactive Navigation & Dynamic Animations
// =========================================================

document.addEventListener('DOMContentLoaded', function () {
    // ---------- Mobile Navigation Toggle ----------
    const navToggle = document.getElementById('navToggle');
    const navLinks = document.querySelector('.nav-links');

    if (navToggle && navLinks) {
        navToggle.addEventListener('click', function (e) {
            e.stopPropagation();
            navLinks.classList.toggle('open');
        });

        // Close menu when clicking outside
        document.addEventListener('click', function (e) {
            if (!navToggle.contains(e.target) && !navLinks.contains(e.target)) {
                navLinks.classList.remove('open');
            }
        });
    }

    // ---------- Interactive 3D Tilt on Character Image ----------
    const imgWrapper = document.querySelector('.character-img-wrapper');
    if (imgWrapper) {
        imgWrapper.addEventListener('mousemove', function (e) {
            const rect = imgWrapper.getBoundingClientRect();
            const x = e.clientX - rect.left - rect.width / 2;
            const y = e.clientY - rect.top - rect.height / 2;

            const rotateX = -(y / (rect.height / 2)) * 8;
            const rotateY = (x / (rect.width / 2)) * 8;

            imgWrapper.style.transform = `perspective(1000px) rotateX(${rotateX.toFixed(2)}deg) rotateY(${rotateY.toFixed(2)}deg) scale(1.02)`;
        });

        imgWrapper.addEventListener('mouseleave', function () {
            imgWrapper.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) scale(1)';
        });
    }

    // ---------- Smooth Page Transitions on Navigation ----------
    const internalLinks = document.querySelectorAll('a[href]');
    internalLinks.forEach(link => {
        link.addEventListener('click', function (e) {
            const href = this.getAttribute('href');
            
            // Ignore external links, anchor hashes, and new tab clicks
            if (
                !href ||
                href.startsWith('#') ||
                href.startsWith('mailto:') ||
                href.startsWith('tel:') ||
                this.hasAttribute('target') ||
                e.ctrlKey ||
                e.metaKey ||
                e.shiftKey
            ) {
                return;
            }

            e.preventDefault();
            document.body.classList.add('page-exit');

            setTimeout(() => {
                window.location.href = href;
            }, 300);
        });
    });
});

// Remove exit state on back/forward browser cache restore
window.addEventListener('pageshow', function (event) {
    if (event.persisted) {
        document.body.classList.remove('page-exit');
    }
});