(() => {

    const canvas = document.getElementById("hero-network");

    if (!canvas) return;

    const ctx = canvas.getContext("2d");

    if (!ctx) return;

    const reducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;

    let width;
    let height;
    let nodes = [];
    let communities = [];
    let animationFrame;

    const colours = [
        "103,216,239",
        "56,189,248",
        "129,140,248",
        "165,243,252"
    ];

    function initialise() {

        const bounds = canvas.getBoundingClientRect();

        width = bounds.width;
        height = bounds.height;

        const dpr = Math.min(
            window.devicePixelRatio || 1, 2
        );

        canvas.width = width * dpr;
        canvas.height = height * dpr;

        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

        nodes = [];

        communities = [
            {x: width * .24, y: height * .30},
            {x: width * .48, y: height * .70},
            {x: width * .68, y: height * .25},
            {x: width * .85, y: height * .58},
            {x: width * .95, y: height * .15}
        ];

        const count = width < 700 ? 85 : 180;

        for (let i = 0; i < count; i++) {

            const group = i % communities.length;
            const centre = communities[group];

            const angle = Math.random() * Math.PI * 2;

            const radius =
                Math.sqrt(Math.random()) *
                Math.min(width * .22, 190);

            const hub = i % 17 === 0;

            nodes.push({

                x: Math.max(0, Math.min(width,
                    centre.x + Math.cos(angle) * radius
                )),

                y: Math.max(0, Math.min(height,
                    centre.y + Math.sin(angle) * radius
                )),

                vx: (Math.random() - .5) * .22,
                vy: (Math.random() - .5) * .22,

                radius: hub
                    ? 3.5 + Math.random() * 2
                    : .8 + Math.random() * 1.8,

                group: group,
                hub: hub,
                colour: colours[group % colours.length],

                phase: Math.random() * Math.PI * 2

            });
        }
    }

    function draw(time = 0) {

        ctx.clearRect(0, 0, width, height);

        const connectionDistance =
            width < 700 ? 85 : 135;

        // Subtle community illumination

        communities.forEach((centre) => {

            const glow = ctx.createRadialGradient(
                centre.x, centre.y, 0,
                centre.x, centre.y, 180
            );

            glow.addColorStop(
                0, "rgba(14,116,144,.09)"
            );

            glow.addColorStop(
                1, "rgba(14,116,144,0)"
            );

            ctx.fillStyle = glow;

            ctx.fillRect(0, 0, width, height);

        });

        // Slow node movement

        if (!reducedMotion) {

            nodes.forEach(node => {

                node.x += node.vx;
                node.y += node.vy;

                if (node.x < 0 || node.x > width) {
                    node.vx *= -1;
                    node.x = Math.max(
                        0, Math.min(width, node.x)
                    );
                }

                if (node.y < 0 || node.y > height) {
                    node.vy *= -1;
                    node.y = Math.max(
                        0, Math.min(height, node.y)
                    );
                }
            });
        }

        // Network edges

        for (let i = 0; i < nodes.length; i++) {

            for (let j = i + 1; j < nodes.length; j++) {

                const a = nodes[i];
                const b = nodes[j];

                const dx = a.x - b.x;
                const dy = a.y - b.y;

                const distance = Math.hypot(dx, dy);

                if (distance < connectionDistance) {

                    const strength =
                        1 - distance / connectionDistance;

                    const alpha = strength *
                        (a.group === b.group ? .35 : .16);

                    ctx.beginPath();

                    ctx.moveTo(a.x, a.y);
                    ctx.lineTo(b.x, b.y);

                    ctx.strokeStyle =
                        `rgba(${a.colour},${alpha})`;

                    ctx.lineWidth =
                        a.hub || b.hub ? .9 : .45;

                    ctx.stroke();
                }
            }
        }

        // Glowing scientific nodes

        nodes.forEach(node => {

            const pulse = reducedMotion
                ? .8
                : .8 + .2 * Math.sin(
                    time * .001 + node.phase
                );

            if (node.hub) {

                const halo = ctx.createRadialGradient(
                    node.x, node.y, 0,
                    node.x, node.y, 22
                );

                halo.addColorStop(
                    0, `rgba(${node.colour},.35)`
                );

                halo.addColorStop(
                    1, `rgba(${node.colour},0)`
                );

                ctx.fillStyle = halo;

                ctx.beginPath();

                ctx.arc(
                    node.x, node.y, 22,
                    0, Math.PI * 2
                );

                ctx.fill();
            }

            ctx.beginPath();

            ctx.arc(
                node.x,
                node.y,
                node.radius * pulse,
                0,
                Math.PI * 2
            );

            ctx.fillStyle =
                `rgba(${node.colour},.9)`;

            ctx.fill();

        });
    }

    function animate(time) {

        draw(time);

        animationFrame =
            requestAnimationFrame(animate);
    }

    function start() {

        cancelAnimationFrame(animationFrame);

        initialise();

        if (reducedMotion) {
            draw();
        } else {
            animationFrame =
                requestAnimationFrame(animate);
        }
    }

    window.addEventListener("resize", start);

    document.addEventListener(
        "visibilitychange", () => {

        if (document.hidden) {

            cancelAnimationFrame(animationFrame);

        } else if (!reducedMotion) {

            cancelAnimationFrame(animationFrame);

            animationFrame =
                requestAnimationFrame(animate);
        }
    });

    start();

})();
