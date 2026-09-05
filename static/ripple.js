document.addEventListener('click', function (e) {
    const target = e.target.closest('button, .button-link, .topic-box');
    if (!target) return;

    const existingRipple = target.querySelector('.ripple');
    if (existingRipple) {
        existingRipple.remove();
    }

    const diameter = Math.max(target.clientWidth, target.clientHeight);
    const radius = diameter / 2;
    const rect = target.getBoundingClientRect();

    const circle = document.createElement('span');
    circle.style.width = circle.style.height = diameter + 'px';
    circle.style.left = (e.clientX - rect.left - radius) + 'px';
    circle.style.top = (e.clientY - rect.top - radius) + 'px';
    circle.classList.add('ripple');

    target.appendChild(circle);

    setTimeout(() => {
        circle.remove();
    }, 600);
});