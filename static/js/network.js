const svg = document.getElementById("student-network");

if (svg) {
    const ns = "http://www.w3.org/2000/svg";
    const nodes = [];
    const count = 115;

    function element(tag, attrs) {
        const item = document.createElementNS(ns, tag);

        Object.entries(attrs).forEach(([key, value]) => {
            item.setAttribute(key, value);
        });

        svg.appendChild(item);
        return item;
    }

    for (let i = 0; i < count; i++) {
        const angle = i * 2.399963;
        const radius = Math.sqrt((i + 1) / count);

        nodes.push({
            x: 400 + Math.cos(angle) * radius * 370,
            y: 130 + Math.sin(angle) * radius * 115,
            hub: i % 13 === 0
        });
    }

    for (let i = 0; i < count; i++) {
        for (const offset of [5, 8, 13]) {
            const j = i + offset;

            if (j >= count) continue;

            element("line", {
                x1: nodes[i].x,
                y1: nodes[i].y,
                x2: nodes[j].x,
                y2: nodes[j].y,
                stroke: i % 3 === 0
                    ? "#818cf8"
                    : "#67d8ef",
                "stroke-width": 0.8,
                opacity: 0.22
            });
        }
    }

    nodes.forEach((node, i) => {
        element("circle", {
            cx: node.x,
            cy: node.y,
            r: node.hub ? 12 : 5,
            fill: "#67d8ef",
            opacity: 0.08
        });

        element("circle", {
            cx: node.x,
            cy: node.y,
            r: node.hub ? 4.5 : 2,
            fill: i % 3 === 0
                ? "#818cf8"
                : "#67d8ef",
            opacity: 0.9
        });
    });
}
