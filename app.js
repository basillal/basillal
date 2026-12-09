(() => {
  const WORKS = [
    {
      name: "TrackNPrint",
      category: "fullstack",
      categoryLabel: "Full-Stack / Real-Time",
      description:
        "Bulk print job management and live status monitoring system with HTML template placeholder extraction, Excel data import, WebSocket updates, and PDF/PostScript CUPS printer integration.",
      tech: ["Angular", "TypeScript", "Java", "Vert.x", "WebSockets"],
      stars: 2,
      url: "https://github.com/basillal/TrackNPrint",
    },
    {
      name: "Cardify",
      category: "backend",
      categoryLabel: "Desktop / JavaFX",
      description:
        "JavaFX desktop application that imports Excel rows and generates print-ready ID cards from HTML templates with placeholder detection, live preview, QR support, and export.",
      tech: ["Java", "JavaFX", "Maven", "HTML", "CSS"],
      stars: 1,
      url: "https://github.com/basillal/Cardify",
    },
    {
      name: "swing-scanner",
      category: "python",
      categoryLabel: "Python / Algorithmic",
      description:
        "End-of-day (EOD) swing trading scanner and risk intelligence engine for Indian Equities (NSE) featuring market regime evaluation, ATR/support stop-loss sizing, and multi-factor risk filtering.",
      tech: ["Python", "HTML", "CSS", "JavaScript"],
      stars: 0,
      url: "https://github.com/basillal/swing-scanner",
    },
    {
      name: "Mailer-Service",
      category: "backend",
      categoryLabel: "Cloud / AWS Service",
      description:
        "Bulk email delivery service powered by AWS for managing email templates, recipient lists, and automated dispatch with full-stack frontend and backend integration.",
      tech: ["Node.js", "JavaScript", "AWS", "Python"],
      stars: 0,
      url: "https://github.com/basillal/Mailer-Service",
    },
    {
      name: "Manoeuvre",
      category: "python",
      categoryLabel: "Python / Django",
      description:
        "Django-based college event management platform enabling student registrations, coordinator workflows, and administrative participant tracking.",
      tech: ["Python", "Django", "SQLite", "HTML/CSS"],
      stars: 0,
      url: "https://github.com/basillal/Manoeuvre",
    },
    {
      name: "LeadSphere",
      category: "fullstack",
      categoryLabel: "Full-Stack / JS",
      description:
        "Full-stack web application with dedicated frontend and backend modules structured for lead management workflows.",
      tech: ["JavaScript", "Node.js", "HTML", "CSS"],
      stars: 0,
      url: "https://github.com/basillal/LeadSphere",
    },
    {
      name: "vertx-project",
      category: "backend",
      categoryLabel: "Backend / Reactive Java",
      description:
        "Reactive Java backend service built with Eclipse Vert.x and Apache Maven for high-concurrency API handling.",
      tech: ["Java", "Eclipse Vert.x", "Maven"],
      stars: 0,
      url: "https://github.com/basillal/vertx-project",
    },
    {
      name: "Angular-Nodejs-Basic-Connection",
      category: "fullstack",
      categoryLabel: "Full-Stack / REST",
      description:
        "Clean integration architecture connecting an Angular frontend with a Node.js backend via RESTful APIs.",
      tech: ["Angular", "Node.js", "JavaScript", "REST APIs"],
      stars: 0,
      url: "https://github.com/basillal/Angular-Nodejs-Basic-Connection",
    },
    {
      name: "Reactjs-Nodejs-Mongodb-CRUD-Operation",
      category: "fullstack",
      categoryLabel: "Full-Stack / MongoDB",
      description:
        "Modular full-stack CRUD application powered by Node.js, MongoDB, and a component-based frontend.",
      tech: ["Node.js", "MongoDB", "JavaScript", "React"],
      stars: 0,
      url: "https://github.com/basillal/Reactjs-Nodejs-Mongodb-CRUD-Operation",
    },
    {
      name: "Angular-Nodejs-Mysql-CRUD-operations",
      category: "fullstack",
      categoryLabel: "Full-Stack / MySQL",
      description:
        "Full-stack CRUD operations connecting an Angular client with a Node.js API and MySQL database.",
      tech: ["Angular", "Node.js", "MySQL"],
      stars: 0,
      url: "https://github.com/basillal/Angular-Nodejs-Mysql-CRUD-operations",
    },
    {
      name: "LEEWAY",
      category: "web",
      categoryLabel: "Web / UI Components",
      description:
        "Lightweight web project focused on clean, reusable frontend components and responsive layout patterns.",
      tech: ["HTML", "CSS", "JavaScript"],
      stars: 1,
      url: "https://github.com/basillal/LEEWAY",
    },
    {
      name: "Kisans-Villa-Homestay",
      category: "web",
      categoryLabel: "Web / Client Site",
      description:
        "Responsive hospitality website built for Kisans Villa Homestay showcasing rooms, amenities, and booking info.",
      tech: ["HTML", "CSS", "JavaScript"],
      stars: 0,
      url: "https://github.com/basillal/Kisans-Villa-Homestay",
    },
    {
      name: "RJ-s-Beauty-Salon-Website",
      category: "web",
      categoryLabel: "Web / Client Site",
      description:
        "Modern business website designed for RJ's Beauty Salon featuring services and responsive layout.",
      tech: ["HTML", "CSS", "JavaScript"],
      stars: 0,
      url: "https://github.com/basillal/RJ-s-Beauty-Salon-Website",
    },
    {
      name: "RJ-s-Beauty-Salon-Angular",
      category: "web",
      categoryLabel: "Web / Angular",
      description:
        "Angular-powered single-page web application built for Rija's Beauty Zone.",
      tech: ["Angular", "HTML", "CSS"],
      stars: 0,
      url: "https://github.com/basillal/RJ-s-Beauty-Salon-Angular",
    },
    {
      name: "Mystery-Shopper",
      category: "web",
      categoryLabel: "Web Application",
      description:
        "Web interface for Mystery Shopper workflows and structured evaluation views.",
      tech: ["HTML", "CSS", "JavaScript"],
      stars: 0,
      url: "https://github.com/basillal/Mystery-Shopper",
    },
    {
      name: "youtube-automation",
      category: "python",
      categoryLabel: "Python / Automation",
      description:
        "Python scripting project for automating YouTube media workflows.",
      tech: ["Python"],
      stars: 0,
      url: "https://github.com/basillal/youtube-automation",
    },
  ];

  // Year in footer
  const yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // Navbar scroll state & scroll progress bar
  const navbar = document.getElementById("navbar");
  const scrollProgress = document.getElementById("scrollProgress");
  window.addEventListener("scroll", () => {
    const scrollY = window.scrollY;
    if (navbar) navbar.classList.toggle("scrolled", scrollY > 30);
    if (scrollProgress) {
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const pct = docHeight > 0 ? (scrollY / docHeight) * 100 : 0;
      scrollProgress.style.width = `${pct}%`;
    }
  });

  // Mobile nav toggle
  const menuToggle = document.getElementById("menuToggle");
  const navLinks = document.getElementById("navLinks");
  if (menuToggle && navLinks) {
    menuToggle.addEventListener("click", () => navLinks.classList.toggle("open"));
    navLinks.querySelectorAll("a").forEach((a) => {
      a.addEventListener("click", () => navLinks.classList.remove("open"));
    });
  }

  // Typing role animation
  const typedEl = document.getElementById("typedRole");
  const roles = [
    "Reactive Java & Vert.x Backends",
    "Angular & JavaScript Applications",
    "Real-Time WebSocket Systems",
    "Python & Automation Tooling",
  ];
  let roleIdx = 0;
  let charIdx = 0;
  let deleting = false;

  function tickType() {
    if (!typedEl) return;
    const current = roles[roleIdx];
    if (!deleting) {
      charIdx++;
      typedEl.textContent = current.slice(0, charIdx);
      if (charIdx === current.length) {
        deleting = true;
        setTimeout(tickType, 1800);
        return;
      }
      setTimeout(tickType, 55);
    } else {
      charIdx--;
      typedEl.textContent = current.slice(0, charIdx);
      if (charIdx === 0) {
        deleting = false;
        roleIdx = (roleIdx + 1) % roles.length;
        setTimeout(tickType, 320);
        return;
      }
      setTimeout(tickType, 30);
    }
  }
  tickType();

  // Render projects
  const grid = document.getElementById("projectsGrid");
  const filterBar = document.getElementById("filterBar");

  function renderProjects(filter = "all") {
    if (!grid) return;
    const filtered = filter === "all" ? WORKS : WORKS.filter((w) => w.category === filter);
    grid.innerHTML = filtered
      .map(
        (w, i) => `
      <article class="project-card reveal visible" style="transition-delay: ${Math.min(i * 45, 360)}ms">
        <div>
          <div class="project-top">
            <span class="project-category">${w.categoryLabel}</span>
            ${w.stars > 0 ? `<span class="project-stars">★ ${w.stars}</span>` : ""}
          </div>
          <h3 class="project-title">${w.name}</h3>
          <p class="project-desc">${w.description}</p>
        </div>
        <div>
          <div class="project-tags">
            ${w.tech.map((t) => `<span>${t}</span>`).join("")}
          </div>
          <a href="${w.url}" target="_blank" rel="noopener noreferrer" class="project-link">
            View Repository <span>→</span>
          </a>
        </div>
      </article>`
      )
      .join("");

    attachCardTilt();
  }

  function attachCardTilt() {
    document.querySelectorAll(".project-card").forEach((card) => {
      card.addEventListener("mousemove", (e) => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        card.style.setProperty("--mx", `${x}px`);
        card.style.setProperty("--my", `${y}px`);
        const rx = ((y - rect.height / 2) / rect.height) * -5;
        const ry = ((x - rect.width / 2) / rect.width) * 5;
        card.style.transform = `perspective(900px) rotateX(${rx}deg) rotateY(${ry}deg) translateY(-4px)`;
      });
      card.addEventListener("mouseleave", () => {
        card.style.transform = "";
      });
    });
  }

  if (filterBar) {
    filterBar.addEventListener("click", (e) => {
      const btn = e.target.closest(".filter-btn");
      if (!btn) return;
      filterBar.querySelectorAll(".filter-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      renderProjects(btn.dataset.filter);
    });
  }

  renderProjects("all");

  // Scroll-reveal & animated counters
  const revealObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          revealObserver.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 }
  );

  document.querySelectorAll(".reveal").forEach((el) => revealObserver.observe(el));

  function animateCounter(el) {
    const target = Number(el.dataset.target || 0);
    const start = target > 1000 ? target - 25 : 0;
    const duration = 900;
    const t0 = performance.now();
    function step(now) {
      const p = Math.min((now - t0) / duration, 1);
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(start + (target - start) * eased);
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  document.querySelectorAll(".metric-value").forEach(animateCounter);

  // Progressive live GitHub API sync (non-blocking)
  fetch("https://api.github.com/users/basillal")
    .then((r) => (r.ok ? r.json() : null))
    .then((user) => {
      if (user && typeof user.public_repos === "number") {
        const repoEl = document.getElementById("metricRepos");
        if (repoEl) repoEl.textContent = user.public_repos;
      }
    })
    .catch(() => {});

  // Hero Canvas Particle Constellation
  const canvas = document.getElementById("heroCanvas");
  if (canvas) {
    const ctx = canvas.getContext("2d");
    let width = (canvas.width = window.innerWidth);
    let height = (canvas.height = canvas.parentElement.offsetHeight || window.innerHeight);
    const mouse = { x: -9999, y: -9999 };

    window.addEventListener("resize", () => {
      width = canvas.width = window.innerWidth;
      height = canvas.height = canvas.parentElement.offsetHeight || window.innerHeight;
    });

    window.addEventListener("mousemove", (e) => {
      mouse.x = e.clientX;
      mouse.y = e.clientY;
    });

    const count = Math.min(60, Math.floor(width / 22));
    const nodes = Array.from({ length: count }, () => ({
      x: Math.random() * width,
      y: Math.random() * height,
      vx: (Math.random() - 0.5) * 0.45,
      vy: (Math.random() - 0.5) * 0.45,
      r: Math.random() * 1.8 + 0.8,
    }));

    function draw() {
      ctx.clearRect(0, 0, width, height);
      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        n.x += n.vx;
        n.y += n.vy;
        if (n.x < 0 || n.x > width) n.vx *= -1;
        if (n.y < 0 || n.y > height) n.vy *= -1;

        ctx.beginPath();
        ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
        ctx.fillStyle = "rgba(56, 189, 248, 0.55)";
        ctx.fill();

        for (let j = i + 1; j < nodes.length; j++) {
          const m = nodes[j];
          const dx = n.x - m.x;
          const dy = n.y - m.y;
          const dist = Math.hypot(dx, dy);
          if (dist < 130) {
            ctx.beginPath();
            ctx.moveTo(n.x, n.y);
            ctx.lineTo(m.x, m.y);
            ctx.strokeStyle = `rgba(56, 189, 248, ${0.14 * (1 - dist / 130)})`;
            ctx.lineWidth = 1;
            ctx.stroke();
          }
        }

        const mdx = n.x - mouse.x;
        const mdy = n.y - mouse.y;
        const mdist = Math.hypot(mdx, mdy);
        if (mdist < 150) {
          ctx.beginPath();
          ctx.moveTo(n.x, n.y);
          ctx.lineTo(mouse.x, mouse.y);
          ctx.strokeStyle = `rgba(129, 140, 248, ${0.28 * (1 - mdist / 150)})`;
          ctx.lineWidth = 1;
          ctx.stroke();
        }
      }
      requestAnimationFrame(draw);
    }
    draw();
  }
})();

