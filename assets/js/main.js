/**
 * Anthony Obinugwu — portfolio
 *
 * Every route is a real page, so there is no client-side router here. What is
 * left is progressive enhancement: the sticky header, the mobile menu, the
 * typewriter, the background particle field and the CV print action. The page
 * is fully usable with this file blocked.
 */

(function () {
  'use strict';

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* ---------------------------------------------------------------- header */

  var navbar = document.querySelector('.navbar');
  var scrollTopBtn = document.getElementById('scroll-top-btn');

  // Scroll state is read once per frame rather than on every scroll event.
  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      var y = window.scrollY;
      if (navbar) navbar.classList.toggle('sticky', y > 20);
      if (scrollTopBtn) scrollTopBtn.classList.toggle('visible', y > 400);
      ticking = false;
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  if (scrollTopBtn) {
    scrollTopBtn.addEventListener('click', function () {
      window.scrollTo({
        top: 0,
        behavior: reduceMotion.matches ? 'auto' : 'smooth'
      });
    });
  }

  /* ----------------------------------------------------------- mobile menu */

  var toggler = document.querySelector('.navbar-toggler');
  var menu = document.getElementById('primary-nav');

  if (toggler && menu) {
    var setOpen = function (open) {
      toggler.setAttribute('aria-expanded', String(open));
      menu.classList.toggle('show', open);
    };

    toggler.addEventListener('click', function () {
      setOpen(toggler.getAttribute('aria-expanded') !== 'true');
    });

    // Escape closes the menu and returns focus to the control that opened it.
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && toggler.getAttribute('aria-expanded') === 'true') {
        setOpen(false);
        toggler.focus();
      }
    });

    document.addEventListener('click', function (event) {
      if (toggler.getAttribute('aria-expanded') !== 'true') return;
      if (menu.contains(event.target) || toggler.contains(event.target)) return;
      setOpen(false);
    });
  }

  /* ------------------------------------------------------------ typewriter */

  var typewriter = document.getElementById('typewriter-text');
  if (typewriter && !reduceMotion.matches) {
    var roles = [
      'Backend Developer',
      'Full Stack Developer',
      'QA Engineer',
      'COO & Co-Founder @ Trix Mart'
    ];
    var roleIndex = 0;
    var charIndex = roles[0].length;
    var deleting = true;
    var timer = null;

    function tick() {
      var role = roles[roleIndex];
      var delay;

      if (deleting) {
        charIndex -= 1;
        delay = 45;
      } else {
        charIndex += 1;
        delay = 110;
      }

      typewriter.textContent = role.slice(0, charIndex);

      if (!deleting && charIndex === role.length) {
        deleting = true;
        delay = 1900;
      } else if (deleting && charIndex === 0) {
        deleting = false;
        roleIndex = (roleIndex + 1) % roles.length;
        delay = 420;
      }

      timer = window.setTimeout(tick, delay);
    }

    // Nothing animates while the tab is in the background.
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) {
        window.clearTimeout(timer);
      } else {
        window.clearTimeout(timer);
        timer = window.setTimeout(tick, 400);
      }
    });

    timer = window.setTimeout(tick, 1400);
  }

  /* -------------------------------------------------------------- particles */

  var canvas = document.getElementById('tsparticles-canvas');
  if (canvas && !reduceMotion.matches) {
    var ctx = canvas.getContext('2d', { alpha: true });
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var width = 0;
    var height = 0;
    var particles = [];
    var frame = null;
    var LINK_DISTANCE = 120;
    var CELL = LINK_DISTANCE;

    function resize() {
      width = window.innerWidth;
      height = window.innerHeight;
      canvas.width = Math.round(width * dpr);
      canvas.height = Math.round(height * dpr);
      canvas.style.width = width + 'px';
      canvas.style.height = height + 'px';
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }

    function seed() {
      // Density scales with the viewport but is capped: a laptop should not
      // burn a core drawing a background.
      var count = Math.min(Math.round((width * height) / 18000), 80);
      particles = [];
      for (var i = 0; i < count; i++) {
        particles.push({
          x: Math.random() * width,
          y: Math.random() * height,
          r: Math.random() * 1.6 + 0.6,
          vx: (Math.random() - 0.5) * 0.25,
          vy: (Math.random() - 0.5) * 0.25,
          a: Math.random() * 0.5 + 0.25,
          da: (Math.random() - 0.5) * 0.012,
          warm: Math.random() > 0.35
        });
      }
    }

    // Linking every pair is O(n^2). Bucketing by a grid of LINK_DISTANCE and
    // only comparing neighbouring buckets keeps it near-linear.
    function draw() {
      ctx.clearRect(0, 0, width, height);

      var columns = Math.ceil(width / CELL) + 1;
      var buckets = new Map();

      for (var i = 0; i < particles.length; i++) {
        var p = particles[i];
        p.x += p.vx;
        p.y += p.vy;
        if (p.x < 0) p.x += width;
        if (p.x > width) p.x -= width;
        if (p.y < 0) p.y += height;
        if (p.y > height) p.y -= height;

        p.a += p.da;
        if (p.a <= 0.18 || p.a >= 0.8) p.da = -p.da;

        var key = (Math.floor(p.y / CELL) * columns) + Math.floor(p.x / CELL);
        var bucket = buckets.get(key);
        if (bucket) bucket.push(p); else buckets.set(key, [p]);
      }

      ctx.lineWidth = 0.7;
      buckets.forEach(function (bucket, key) {
        var col = key % columns;
        var row = (key - col) / columns;
        for (var dy = 0; dy <= 1; dy++) {
          for (var dx = -1; dx <= 1; dx++) {
            if (dy === 0 && dx < 0) continue;
            var other = buckets.get(((row + dy) * columns) + (col + dx));
            if (!other) continue;
            for (var i = 0; i < bucket.length; i++) {
              for (var j = 0; j < other.length; j++) {
                var a = bucket[i];
                var b = other[j];
                if (a === b) continue;
                var ddx = a.x - b.x;
                var ddy = a.y - b.y;
                var dist = Math.sqrt((ddx * ddx) + (ddy * ddy));
                if (dist >= LINK_DISTANCE) continue;
                ctx.strokeStyle = 'rgba(29, 185, 84, ' +
                  ((1 - (dist / LINK_DISTANCE)) * 0.18).toFixed(3) + ')';
                ctx.beginPath();
                ctx.moveTo(a.x, a.y);
                ctx.lineTo(b.x, b.y);
                ctx.stroke();
              }
            }
          }
        }
      });

      for (var k = 0; k < particles.length; k++) {
        var q = particles[k];
        ctx.globalAlpha = q.a;
        ctx.fillStyle = q.warm ? '#1db954' : '#dff5e8';
        ctx.beginPath();
        ctx.arc(q.x, q.y, q.r, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.globalAlpha = 1;

      frame = requestAnimationFrame(draw);
    }

    function start() {
      if (frame === null) frame = requestAnimationFrame(draw);
    }

    function stop() {
      if (frame !== null) {
        cancelAnimationFrame(frame);
        frame = null;
      }
    }

    var resizeTimer;
    window.addEventListener('resize', function () {
      window.clearTimeout(resizeTimer);
      resizeTimer = window.setTimeout(function () {
        resize();
        seed();
      }, 150);
    });

    // Stop the loop entirely when the tab is hidden.
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) stop(); else start();
    });

    // If the user turns reduced motion on mid-session, honour it.
    reduceMotion.addEventListener('change', function (event) {
      if (event.matches) {
        stop();
        ctx.clearRect(0, 0, width, height);
      } else {
        start();
      }
    });

    resize();
    seed();
    start();
  }

  /* ---------------------------------------------------------------- the CV */

  var printButtons = document.querySelectorAll('[data-print-cv]');
  for (var i = 0; i < printButtons.length; i++) {
    printButtons[i].addEventListener('click', function () {
      window.print();
    });
  }
})();
