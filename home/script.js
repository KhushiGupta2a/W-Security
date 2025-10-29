const slider = document.querySelector('.slider');
const images = document.querySelectorAll('.slider img');
const prevBtn = document.querySelector('.prev');
const nextBtn = document.querySelector('.next');

let counter = 0;

function showSlide(index) {
    if (index >= images.length) counter = 0;
    if (index < 0) counter = images.length - 1;
    slider.style.transform = `translateX(${-counter * 100}%)`;
}

nextBtn.addEventListener('click', () => {
    counter++;
    showSlide(counter);
});

prevBtn.addEventListener('click', () => {
    counter--;
    showSlide(counter);
});

// Auto slide every 5 seconds
setInterval(() => {
    counter++;
    showSlide(counter);
}, 5000);