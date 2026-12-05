const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if (!reduce) document.querySelector('.card').animate([{opacity:0},{opacity:1}],{duration:200});
