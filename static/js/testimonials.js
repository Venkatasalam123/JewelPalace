// Auto-scrolling testimonials carousel

let currentTestimonialIndex = 0;
let testimonialInterval;
const testimonialIntervalTime = 3000; // 3 seconds

document.addEventListener('DOMContentLoaded', function() {
    const testimonialSlides = document.querySelectorAll('.testimonial-slide');
    const testimonialDots = document.querySelectorAll('.dot');
    
    if (testimonialSlides.length === 0) {
        return; // No testimonials to display
    }

    // Initialize
    showTestimonial(0);

    // Auto-scroll testimonials
    function startAutoScroll() {
        testimonialInterval = setInterval(() => {
            currentTestimonialIndex = (currentTestimonialIndex + 1) % testimonialSlides.length;
            showTestimonial(currentTestimonialIndex);
        }, testimonialIntervalTime);
    }

    // Stop auto-scroll
    function stopAutoScroll() {
        if (testimonialInterval) {
            clearInterval(testimonialInterval);
        }
    }

    // Show specific testimonial
    function showTestimonial(index) {
        // Hide all slides
        testimonialSlides.forEach(slide => {
            slide.classList.remove('active');
        });
        
        // Remove active class from all dots
        testimonialDots.forEach(dot => {
            dot.classList.remove('active');
        });
        
        // Show selected slide
        if (testimonialSlides[index]) {
            testimonialSlides[index].classList.add('active');
        }
        
        // Activate corresponding dot
        if (testimonialDots[index]) {
            testimonialDots[index].classList.add('active');
        }
        
        currentTestimonialIndex = index;
    }

    // Make showTestimonial available globally
    window.currentTestimonial = function(index) {
        showTestimonial(index);
        stopAutoScroll();
        startAutoScroll(); // Restart auto-scroll
    };

    // Pause on hover
    const testimonialsCarousel = document.getElementById('testimonialsCarousel');
    if (testimonialsCarousel) {
        testimonialsCarousel.addEventListener('mouseenter', stopAutoScroll);
        testimonialsCarousel.addEventListener('mouseleave', startAutoScroll);
    }

    // Dot click handlers
    testimonialDots.forEach((dot, index) => {
        dot.addEventListener('click', function() {
            showTestimonial(index);
            stopAutoScroll();
            startAutoScroll(); // Restart auto-scroll
        });
    });

    // Start auto-scroll
    startAutoScroll();

    // Pause when page is not visible (tab switching)
    document.addEventListener('visibilitychange', function() {
        if (document.hidden) {
            stopAutoScroll();
        } else {
            startAutoScroll();
        }
    });
});

