// Basic JavaScript for the site
document.addEventListener('DOMContentLoaded', function() {
    console.log('Cambridge O\'quv Markazi sayti yuklandi');
    
    // Form validation
    const contactForm = document.querySelector('form');
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            const phone = document.getElementById('phone');
            if (phone && !phone.value.match(/^\+998[0-9]{9}$/)) {
                alert('Iltimos, to\'g\'ri telefon raqam kiriting (+998901234567)');
                e.preventDefault();
            }
        });
    }
});