document.addEventListener('DOMContentLoaded', function () {
    // Hide the second card when the page loads
    document.getElementById('secondCard').style.display = 'none';

    // Show the first card after the page has fully loaded
    window.onload = function () {
        document.getElementById('firstCard').style.display = 'block';
        document.getElementById('secondCard').style.display = 'none';
    };
});
