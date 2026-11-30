// P&G "Going Global" – PPTX im Stand des Claude-Slides-Decks (30.11.2026)
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const path = require("path");
const { applyTheme } = require("/root/.claude/skills/synced/59559d32-19f5-4e2e-9b42-bea8a8be17f3_b019faca-fdde-4b34-863a-fe04e0ab8774/pptx/scripts/apply_theme.js");

const MEDIA = process.env.MEDIA || path.join(__dirname, "..", "alt", "ppt", "media");
const OUT = process.argv[2] || "PG_Praesentation.pptx";

const THEME = {
  name: "PG Blue", headFontFace: "Arial", bodyFontFace: "Arial",
  colors: {
    dk1: "1B1F2A", lt1: "FBFCFE", dk2: "003DA5", lt2: "EEF3FB",
    accent1: "003DA5", accent2: "B85C00", accent3: "2E7D4F", accent4: "B3261E",
    accent5: "9CC3EE", accent6: "5B6270", hlink: "003DA5", folHlink: "6FA8DC",
  },
};
const H = THEME.colors;

async function icon(Comp, color = "#FFFFFF") {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color, size: 256 }));
  return "image/png;base64," + (await sharp(Buffer.from(svg)).png().toBuffer()).toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625
  pres.author = "David Rung";
  pres.title = "Procter & Gamble: Going Global";
  pres.theme = { headFontFace: "Arial", bodyFontFace: "Arial" };
  const C = pres.SchemeColor;
  const MUTED = "4A5568", SOFT = "EEF3FB", ORSOFT = "FDF1E4", WHITE = "FFFFFF", PEACH = "FFD7A8";

  pres.defineSlideMaster({ title: "DARK", background: { color: C.text2 }, objects: [] });
  pres.defineSlideMaster({
    title: "CONTENT", background: { color: C.background1 }, margin: [0.4, 0.5, 0.5, 0.5],
    objects: [{ text: { text: "Procter & Gamble · International Business", options: { x: 0.5, y: 5.25, w: 5, h: 0.25, fontSize: 9, color: C.accent6, margin: 0 } } }],
    slideNumber: { x: 9.1, y: 5.25, w: 0.4, h: 0.25, fontSize: 9, color: C.accent6, align: "right" },
  });

  const I = {
    bulb: await icon(fa.FaLightbulb), tag: await icon(fa.FaTag), users: await icon(fa.FaUsers),
    tv: await icon(fa.FaPlay), globe: await icon(fa.FaGlobeAmericas), star: await icon(fa.FaStar),
    chart: await icon(fa.FaChartBar), home: await icon(fa.FaStore), chat: await icon(fa.FaComments),
    warn: await icon(fa.FaExclamationTriangle), check: await icon(fa.FaCheck), half: await icon(fa.FaAdjust),
    bolt: await icon(fa.FaBolt), wrench: await icon(fa.FaWrench), cog: await icon(fa.FaCog),
    lock: await icon(fa.FaLock), key: await icon(fa.FaKey, "#B85C00"), globeO: await icon(fa.FaGlobeAmericas, "#B85C00"),
    badge: await icon(fa.FaCertificate, "#B85C00"), chartO: await icon(fa.FaChartBar, "#B85C00"),
  };
  const T = (s, text, o) => s.addText(text, { margin: 0, isTextBox: true, ...o });
  const box = (s, x, y, w, h, fill, name, line) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fill }, line: line || { color: fill }, objectName: name });
  const circ = (s, img, x, y, d, color, name) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color }, line: { color }, objectName: name + " circle" });
    s.addImage({ data: img, x: x + d * 0.25, y: y + d * 0.25, w: d * 0.5, h: d * 0.5, objectName: name + " icon", altText: name });
  };
  const content = (sec, title) => {
    const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: sec });
    T(s, title, { x: 0.5, y: 0.3, w: 9, h: 0.6, fontSize: 26, bold: true, color: C.text2, valign: "middle", objectName: "title" });
    return s;
  };
  const logo = (s) => {
    s.addShape(pres.shapes.OVAL, { x: 6.55, y: 1.15, w: 2.95, h: 2.95, fill: { color: WHITE }, line: { color: WHITE }, objectName: "logo circle" });
    s.addImage({ path: path.join(MEDIA, "image3.png"), x: 6.8, y: 1.4, w: 2.45, h: 2.45, objectName: "P&G logo", altText: "P&G logo" });
  };
  const notes = (s, lines) => s.addNotes(lines.map(l => "• " + l).join("\n"));

  // 1 Titel
  pres.addSection({ title: "Intro" });
  let s = pres.addSlide({ masterName: "DARK", sectionTitle: "Intro" });
  T(s, "Procter & Gamble: Going Global", { x: 0.6, y: 1.2, w: 5.7, h: 1.6, fontSize: 38, bold: true, color: WHITE, valign: "bottom", objectName: "title" });
  T(s, "How a soap maker from Cincinnati became a world leader in consumer goods – and where it should go next", { x: 0.6, y: 3.0, w: 5.7, h: 1.0, fontSize: 16, color: WHITE, valign: "top", objectName: "subtitle" });
  T(s, "David Rung · International Business · DHBW Ravensburg · 30 November 2026", { x: 0.6, y: 5.05, w: 8, h: 0.3, fontSize: 11, color: C.accent5, objectName: "footer" });
  logo(s);
  notes(s, ["Hook: “Who used a P&G product today?” – hands up", "Ariel, Pampers, Gillette, Oral-B → most of you, without knowing", "Topic: how P&G went global"]);

  // 2 Markenportfolio
  s = content("Intro", "P&G’s brand portfolio");
  s.addImage({ path: path.join(MEDIA, "image4.png"), x: 1.85, y: 1.05, w: 6.3, h: 3.64, objectName: "brand portfolio", altText: "P&G brand portfolio: Tide, Ariel, Pampers, Gillette, Oral-B, Pantene, Head & Shoulders and more" });
  T(s, "Some of P&G’s global brands", { x: 1.85, y: 4.75, w: 6.3, h: 0.3, fontSize: 11, italic: true, color: MUTED, align: "center" });
  notes(s, ["Brands you know: Ariel/Tide, Pampers, Gillette, Pantene, Head & Shoulders", "4 questions from the script: 1 How international? 2 What adapted? 3 Challenges + coping? 4 Me as CEO?"]);

  // 3 Auf einen Blick
  s = content("Intro", "P&G at a glance");
  [["1837", "founded in Cincinnati, Ohio (soap & candles)"], ["$87.0 bn", "net sales in fiscal year 2026 (+3 %)"], ["~180", "countries where P&G brands are sold"]].forEach(([n, l], i) => {
    const y = 1.15 + i * 1.25;
    box(s, 0.5, y, 4.3, 1.05, SOFT, "stat " + n);
    T(s, n, { x: 0.7, y: y + 0.08, w: 1.9, h: 0.9, fontSize: 30, bold: true, color: C.text2, valign: "middle" });
    T(s, l, { x: 2.65, y: y + 0.08, w: 2.05, h: 0.9, fontSize: 13, color: C.text1, valign: "middle" });
  });
  s.addChart(pres.charts.DOUGHNUT, [{ name: "Net sales FY2026", labels: ["North America", "Europe", "Latin America", "Greater China", "Asia Pacific", "India, Middle East & Africa"], values: [51, 23, 7, 7, 7, 5] }], {
    x: 5.1, y: 1.05, w: 4.4, h: 3.95, holeSize: 55, chartColors: ["003DA5", "B85C00", "2E7D4F", "B3261E", "6FA8DC", "5B6270"],
    showTitle: true, title: "Net sales by region, FY2026 (%)", titleFontSize: 12, titleColor: H.dk1, titleFontFace: "+mn-lt",
    showLegend: true, legendPos: "r", legendFontSize: 10, legendFontFace: "+mn-lt", legendColor: H.dk1,
    showValue: true, showPercent: false, dataLabelColor: "FFFFFF", dataLabelFontSize: 10, dataLabelFontFace: "+mn-lt", objectName: "regional sales chart",
  });
  notes(s, ["1837 Cincinnati – William Procter & James Gamble, soap + candles", "5 segments: Fabric/Home, Baby, Beauty, Grooming, Health", "$87 bn sales FY2026 (ends June 2026)", "Chart: 51 % North America, Europe 23 %, China/LatAm/Asia only ~7 % each", "CEO since Jan 2026: Shailesh Jejurikar"]);

  // 4 Zeitstrahl
  pres.addSection({ title: "1 Going international" });
  s = content("1 Going international", "How did P&G go international?");
  const tl = [["1837", "Cincinnati", "founded: soap & candles", "003DA5"], ["1915", "Canada", "first plant abroad (greenfield)", "003DA5"], ["1930", "UK", "buys Thomas Hedley", "003DA5"], ["1988", "China", "first brand via joint venture", "003DA5"], ["2005", "Gillette", "bought for $57 bn", "003DA5"], ["2023–25", "Nigeria, Argentina, Pakistan", "own plants → distributors", "B3261E"], ["2026", "Thorne", "bought for $3.8 bn", "2E7D4F"]];
  const colW = 9 / 7, lineY = 2.35;
  s.addShape(pres.shapes.RECTANGLE, { x: 0.5 + colW / 2, y: lineY - 0.025, w: colW * 6, h: 0.05, fill: { color: H.accent5 }, line: { color: H.accent5 }, objectName: "timeline line" });
  tl.forEach(([yr, t, d, col], i) => {
    const cx = 0.5 + colW * (i + 0.5);
    T(s, yr, { x: cx - 0.64, y: lineY - 0.55, w: 1.28, h: 0.35, fontSize: 17, bold: true, color: col, align: "center" });
    s.addShape(pres.shapes.OVAL, { x: cx - 0.12, y: lineY - 0.12, w: 0.24, h: 0.24, fill: { color: col }, line: { color: col }, objectName: "dot " + yr });
    T(s, [{ text: t, options: { bold: true, breakLine: true } }, { text: d }], { x: cx - 0.62, y: lineY + 0.25, w: 1.24, h: 1.0, fontSize: 11, color: C.text1, align: "center", valign: "top" });
  });
  box(s, 0.5, 4.3, 9, 0.75, SOFT, "pattern");
  T(s, [{ text: "Pattern: ", options: { bold: true, color: C.text2 } }, { text: "first neighbours (Canada, UK), then Asia – mostly with own plants and acquisitions. Since 2023 P&G steps back in crisis markets." }], { x: 0.7, y: 4.3, w: 8.6, h: 0.75, fontSize: 14, color: C.text1, valign: "middle" });
  notes(s, ["1915 Canada (Hamilton): first plant abroad = greenfield", "1930 UK: buys Thomas Hedley (Newcastle) = first subsidiary", "1988 China: first brand, joint venture", "2005 Gillette: $57 bn, biggest deal", "2023–25: own plants closed → distributors (Nigeria, Argentina, Pakistan)", "2026 Thorne: $3.8 bn → health & wellness", "Link: gravity model – big + close countries first"]);

  // 5 Matrix
  s = content("1 Going international", "Which entry modes did P&G use?");
  const cell = (x, y, title, tcol, fill, items, txtCol, tag, line) => {
    box(s, x, y, 4.4, 1.9, fill, title, line);
    T(s, title, { x: x + 0.2, y: y + 0.12, w: 2.6, h: 0.4, fontSize: 16, bold: true, color: tcol, valign: "middle" });
    if (tag) {
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 4.4 - 0.2 - tag[2], y: y + 0.15, w: tag[2], h: 0.34, rectRadius: 0.17, fill: { color: tag[1] }, line: { color: tag[1] }, objectName: title + " tag" });
      T(s, tag[0], { x: x + 4.4 - 0.2 - tag[2], y: y + 0.15, w: tag[2], h: 0.34, fontSize: 11, bold: true, color: tag[3], align: "center", valign: "middle" });
    }
    T(s, items.map((it, k) => ({ text: it[0], options: { bullet: true, bold: !!it[1], breakLine: false } })).flatMap((o, k) => [o, { text: items[k][1] || "", options: { breakLine: k < items.length - 1 } }]), { x: x + 0.2, y: y + 0.6, w: 4.0, h: 1.2, fontSize: 12, color: txtCol, valign: "top", paraSpaceAfter: 2 });
  };
  const grey = (x, y, title) => {
    box(s, x, y, 4.4, 1.9, SOFT, title);
    T(s, title, { x, y, w: 4.4, h: 1.9, fontSize: 19, bold: true, color: "5B6270", align: "center", valign: "middle" });
  };
  grey(0.5, 1.05, "Contract arrangements");
  cell(5.1, 1.05, "Direct investment", WHITE, "003DA5", [["Joint venture", " – China 1988"], ["Building up", " (greenfield) – Canada 1915"], ["Buying out", " – Hedley 1930, Gillette 2005, Thorne 2026"], ["Buying in", " – equity alliances"]], WHITE, ["P&G: main way", WHITE, 1.45, "003DA5"]);
  grey(0.5, 3.1, "Indirect export");
  cell(5.1, 3.1, "Direct export", "B85C00", ORSOFT, [["Foreign-based distributors", " – Nigeria 2023, Argentina 2024, Pakistan 2025"]], C.text1, ["P&G: new since 2023", "B85C00", 1.75, WHITE], { color: "B85C00", width: 2.5 });
  notes(s, ["Matrix from the script: bottom left → top right = more investment, profit, risk", "Main way: direct investment (top right) – subsidiaries (sub-SID-ee-air-ee), plants, JV, acquisitions", "Why? Brands → full control over quality, marketing, distribution", "New: direct export (bottom right) – distributors in crisis markets", "Licensing / indirect export: hardly used → loss of control", "Backup if asked: contract = licensing, franchising, contract manufacturing, management contracts; indirect export = piggyback, export merchant/agent", "Message: P&G uses the matrix in both directions"]);

  // 6 Anpassung
  pres.addSection({ title: "2 Adaptation" });
  s = content("2 Adaptation", "What did P&G have to adapt?");
  T(s, "“As much standardization as possible, as little localization as necessary” – P&G’s Euro-balancing rule", { x: 0.5, y: 0.95, w: 9, h: 0.35, fontSize: 13, italic: true, color: MUTED });
  const pill = (x, y, text, col, w) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.27, rectRadius: 0.13, fill: { color: col }, line: { color: col }, objectName: "tag " + text });
    T(s, text, { x, y, w, h: 0.27, fontSize: 10.5, bold: true, color: WHITE, align: "center", valign: "middle" });
  };
  const runs = (items) => items.flatMap(([b, r], k) => [{ text: b, options: { bold: true, breakLine: false } }, { text: r, options: { breakLine: k < items.length - 1 } }]);
  const tx = (x, y, h, items) => T(s, runs(items), { x: x + 0.15, y, w: 2.6, h, fontSize: 11.5, color: C.text1, valign: "top", paraSpaceAfter: 5 });
  [[I.bulb, "Product", "003DA5"], [I.tag, "Brand name", "B85C00"], [I.users, "Product range", "2E7D4F"]].forEach(([img, t, col], i) => {
    const x = 0.5 + i * 3.05;
    box(s, x, 1.4, 2.85, 2.9, SOFT, "adapt " + t);
    circ(s, img, x + 0.15, 1.5, 0.5, col, t);
    T(s, t, { x: x + 0.75, y: 1.5, w: 2.0, h: 0.5, fontSize: 16, bold: true, color: col, valign: "middle" });
  });
  // Product
  pill(0.65, 2.1, "Product invention", "003DA5", 1.35);
  tx(0.5, 2.42, 0.95, [["Gillette Guard (India, 2010): ", "a new low-cost razor for Indian men who often shave with little water – a real product invention"]]);
  pill(0.65, 3.4, "Product adaptation", "003DA5", 1.42);
  tx(0.5, 3.72, 0.55, [["Sachets: ", "single-use shampoo packs for low incomes"]]);
  // Brand name
  pill(3.7, 2.1, "Communication adaptation", "B85C00", 1.95);
  tx(3.55, 2.42, 1.85, [["Tide (USA) = Ariel ", "(Europe, Asia) – same detergent, different brand"], ["Vicks → “Wick” ", "in Germany – easier and safer to pronounce"], ["Pert Plus → “Wash & Go” ", "(Europe), “Rejoice” (Asia)"]]);
  // Product range
  pill(6.75, 2.1, "Straight extension", "2E7D4F", 1.42);
  tx(6.6, 2.42, 0.7, [["Premium in rich markets: ", "SK-II (skin care, China/Japan), Gillette Labs"]]);
  pill(6.75, 3.2, "Product adaptation", "2E7D4F", 1.42);
  tx(6.6, 3.52, 0.7, [["Basic in emerging markets: ", "cheaper versions and small pack sizes"]]);
  box(s, 0.5, 4.42, 9, 0.63, "003DA5", "rule of thumb");
  T(s, [{ text: "Rule of thumb: ", options: { bold: true } }, { text: "technology global – product, name, size and price local." }], { x: 0.7, y: 4.42, w: 8.6, h: 0.63, fontSize: 14, color: WHITE, valign: "middle" });
  notes(s, ["Rule: as much standardization as possible, as little localization as necessary", "Product: Gillette Guard – Indian men shave with a cup of water, little money → new cheap razor, easy to rinse = REAL invention", "Names: Tide (US) = Ariel (EU/Asia) · Vicks → Wick (pronunciation) · Pert Plus → Wash & Go", "Range: premium (SK-II) in rich markets, sachets / small packs in emerging markets", "Razor contrast: Gillette Guard (India, cheap, safe) vs. GilletteLabs heated razor (US/Europe, luxury)", "Keegan: Gillette Guard = product invention, sachets = product adaptation, Tide/Ariel + Vicks/Wick = communication adaptation (product stays, name + message change), SK-II = straight extension", "Overall: glocal – standardize where possible, adapt where needed"]);

  // 7 Werbung
  s = content("2 Adaptation", "Same product, different message");
  [[I.tv, "USA", "Tide: “It’s a Tide Ad”", "Super Bowl 2018", "Humour & entertainment – every clean shirt in other ads becomes a Tide ad", "003DA5"],
   [I.users, "India", "Ariel: #ShareTheLoad", "since 2015", "Social message – “Why is laundry only a woman’s job?” Fathers start doing laundry", "B85C00"],
   [I.globe, "Europe (UK)", "Ariel: “Turn to 30”", "2020s", "Sustainability & saving money – wash at 30 °C, save energy, still clean", "2E7D4F"]].forEach(([img, land, t, when, msg, col], i) => {
    const x = 0.5 + i * 3.1;
    box(s, x, 1.05, 2.8, 3.0, SOFT, "ad " + land);
    circ(s, img, x + 0.2, 1.2, 0.5, col, land);
    T(s, land, { x: x + 0.8, y: 1.2, w: 1.9, h: 0.5, fontSize: 17, bold: true, color: col, valign: "middle" });
    T(s, [{ text: t, options: { bold: true, breakLine: true } }, { text: when, options: { fontSize: 11, color: MUTED } }], { x: x + 0.2, y: 1.9, w: 2.4, h: 0.7, fontSize: 16, color: C.text1, valign: "top" });
    T(s, msg, { x: x + 0.2, y: 2.7, w: 2.4, h: 1.25, fontSize: 14, color: C.text1, valign: "top" });
  });
  box(s, 0.5, 4.25, 9, 0.8, "003DA5", "global campaign");
  circ(s, I.star, 0.7, 4.4, 0.5, "B3261E", "Thank you Mom");
  T(s, [{ text: "Standardized worldwide: ", options: { bold: true } }, { text: "“Thank You, Mom” (Olympic Games since 2012) – one emotional story for all countries, only translated." }], { x: 1.35, y: 4.25, w: 8.0, h: 0.8, fontSize: 14, color: WHITE, valign: "middle" });
  notes(s, ["MOST IMPORTANT SLIDE – maybe show a spot (20 sec)", "Same product (detergent), 3 different messages", "USA: Tide Super Bowl 2018 – humour, every clean shirt = Tide ad", "India: #ShareTheLoad – why is laundry only a woman’s job? → public debate", "UK: Turn to 30 – wash at 30 °C, save energy + money = sustainability", "Only global one: “Thank You, Mom” (Olympics) – a mother’s love works everywhere", "Lesson: product global, message local"]);

  // 8 4 Ps + Graumarkt
  s = content("2 Adaptation", "Global brands, local 4 Ps");
  [[I.bulb, "Product", "global technology,\nlocal formula & name"], [I.chart, "Price", "premium in the West,\nsmall packs elsewhere"], [I.home, "Place", "dm · family shops ·\nlive-stream"], [I.chat, "Promotion", "local stories,\nfew global ads"]].forEach(([img, t, d], i) => {
    const x = 0.5 + (i % 2) * 2.15, y = 1.05 + Math.floor(i / 2) * 2.05;
    box(s, x, y, 2.0, 1.9, SOFT, "4P " + t);
    circ(s, img, x + 0.7, y + 0.15, 0.6, "003DA5", t);
    T(s, t, { x, y: y + 0.8, w: 2.0, h: 0.4, fontSize: 17, bold: true, color: C.text2, align: "center" });
    T(s, d, { x: x + 0.1, y: y + 1.2, w: 1.8, h: 0.6, fontSize: 12, color: C.text1, align: "center" });
  });
  box(s, 4.95, 1.05, 4.55, 3.95, ORSOFT, "grey imports");
  T(s, "Price strategy against grey imports", { x: 5.15, y: 1.15, w: 4.2, h: 0.4, fontSize: 16, bold: true, color: C.accent2 });
  [["India", "low price", "2E7D4F"], ["Dealer", "buys cheap", "5B6270"], ["Europe", "high price", "003DA5"]].forEach(([a, b, col], i) => {
    const x = 5.15 + i * 1.45;
    box(s, x, 1.7, 1.15, 0.75, col, a);
    T(s, [{ text: a, options: { bold: true, breakLine: true } }, { text: b, options: { fontSize: 11 } }], { x, y: 1.7, w: 1.15, h: 0.75, fontSize: 14, color: WHITE, align: "center", valign: "middle" });
    if (i < 2) s.addShape(pres.shapes.RIGHT_ARROW, { x: x + 1.17, y: 1.95, w: 0.26, h: 0.25, fill: { color: "B85C00" }, line: { color: "B85C00" }, objectName: "arrow " + i });
  });
  box(s, 5.15, 2.65, 4.15, 0.45, "B3261E", "blocks");
  s.addImage({ data: I.lock, x: 5.3, y: 2.73, w: 0.28, h: 0.28, altText: "lock" });
  T(s, "P&G blocks this with:", { x: 5.7, y: 2.65, w: 3.5, h: 0.45, fontSize: 14, bold: true, color: WHITE, valign: "middle" });
  [[I.globeO, "local packs"], [I.badge, "own names: Tide / Ariel"], [I.key, "fixed sales areas"], [I.chartO, "small price gaps"]].forEach(([img, t], i) => {
    const x = 5.15 + (i % 2) * 2.1, y = 3.25 + Math.floor(i / 2) * 0.85;
    box(s, x, y, 2.05, 0.7, WHITE, "chip " + t);
    s.addImage({ data: img, x: x + 0.12, y: y + 0.21, w: 0.28, h: 0.28, altText: t });
    T(s, t, { x: x + 0.48, y, w: 1.5, h: 0.7, fontSize: 12, color: C.text1, valign: "middle" });
  });
  notes(s, ["4 Ps quickly: Product global tech / Price premium vs. small packs / Place dm, family shops, live-stream / Promotion local", "Right side = grey imports: buy cheap in India → resell in Europe", "P&G blocks it: local packs, own names (Tide/Ariel), fixed sales areas, small price gaps"]);

  // 9 Herausforderungen
  pres.addSection({ title: "3 Challenges" });
  s = content("3 Challenges", "Challenges & extraordinary events abroad");
  [["2012–17", "Pampers China", "cheap diapers – but parents wanted “Made in Japan”: share 33 % → 19 %", "B85C00"],
   ["2015", "Venezuela", "currency controls: no money out of the country → $2.1 bn write-off", "B3261E"],
   ["2023", "SK-II China", "boycott of Japanese brands after Fukushima: sales −34 % in one quarter", "003DA5"]].forEach(([yr, t, d, col], i) => {
    const x = 0.5 + i * 3.1;
    box(s, x, 1.1, 2.8, 3.9, SOFT, "challenge " + t);
    circ(s, I.warn, x + 0.25, 1.3, 0.65, col, t);
    T(s, [{ text: yr, options: { fontSize: 13, color: MUTED, breakLine: true } }, { text: t, options: { fontSize: 19, bold: true, color: col } }], { x: x + 1.0, y: 1.25, w: 1.75, h: 0.8, valign: "middle" });
    T(s, d, { x: x + 0.25, y: 2.35, w: 2.3, h: 2.5, fontSize: 21, color: C.text1, valign: "top" });
  });
  notes(s, ["Pampers China: cheap diapers for middle class – parents wanted “Made in Japan” → rival Kao wins, share 33 % → 19 %", "Venezuela 2015: currency controls, no money out → out of the books, $2.1 bn write-off", "SK-II 2023: Japanese brand of P&G – Fukushima water → China boycott → −34 % in one quarter", "Point: conflict between two OTHER countries hits a US company", "Backup only: Russia 2022, US tariffs"]);

  // 10 Bewältigung
  s = content("3 Challenges", "How well did P&G cope?");
  [[I.check, "2E7D4F", "Pampers", "“Pampers Ichiban” made in Japan → share up again"], [I.check, "2E7D4F", "Venezuela", "lesson learned: distributors instead of own plants"], [I.half, "B85C00", "SK-II", "waited it out, no exit → growing again"]].forEach(([img, col, t, d], i) => {
    const y = 1.05 + i * 1.35;
    box(s, 0.5, y, 5.6, 1.2, SOFT, "cope " + t);
    circ(s, img, 0.7, y + 0.3, 0.6, col, t);
    T(s, t, { x: 1.5, y, w: 1.45, h: 1.2, fontSize: 18, bold: true, color: col, valign: "middle" });
    T(s, d, { x: 3.0, y, w: 3.0, h: 1.2, fontSize: 15, color: C.text1, valign: "middle" });
  });
  box(s, 6.4, 1.05, 3.1, 3.9, "003DA5", "result");
  T(s, [{ text: "+4 %", options: { fontSize: 54, bold: true, breakLine: true } }, { text: "organic sales, latest quarter – all regions grow", options: { fontSize: 15 } }], { x: 6.7, y: 1.4, w: 2.6, h: 1.9, color: WHITE, valign: "top" });
  T(s, "Coped well – every crisis brought a lesson.", { x: 6.7, y: 3.6, w: 2.6, h: 1.1, fontSize: 17, bold: true, italic: true, color: PEACH, valign: "top" });
  notes(s, ["Pampers: “Ichiban” premium, made in Japan, sold in China → share back", "Venezuela → lesson: distributors instead of plants (= direct export, slide 5)", "SK-II: waited, no exit → growing again", "+4 % latest quarter, all regions grow", "Verdict: coped well – every crisis brought a lesson"]);

  // 11 CEO
  pres.addSection({ title: "4 CEO" });
  s = content("4 CEO", "If I were the CEO of P&G …");
  [[I.bolt, "2E7D4F", "Expand", ["India & Southeast Asia: growing middle class – affordable products developed there", "Health & wellness: take Thorne to Europe and Asia", "E-commerce & live-stream selling"]],
   [I.wrench, "B3261E", "Shrink / eliminate", ["weak, slow-growing brands – sell them", "own plants in unstable markets → distributors", "plastic-heavy packaging"]],
   [I.cog, "003DA5", "Change / add", ["“Local for local”: produce where you sell → less tariff risk", "cold-wash, refill & concentrated products", "a premium and a budget offer in every category"]]].forEach(([img, col, t, items], i) => {
    const x = 0.5 + i * 3.05;
    box(s, x, 1.05, 2.85, 3.2, SOFT, "ceo " + t);
    circ(s, img, x + 0.15, 1.17, 0.5, col, t);
    T(s, t, { x: x + 0.75, y: 1.17, w: 2.0, h: 0.5, fontSize: 16, bold: true, color: col, valign: "middle" });
    T(s, items.map((it, k) => ({ text: it, options: { bullet: true, breakLine: k < items.length - 1 } })), { x: x + 0.15, y: 1.8, w: 2.6, h: 2.35, fontSize: 13, color: C.text1, valign: "top", paraSpaceAfter: 8 });
  });
  box(s, 0.5, 4.4, 9, 0.65, "003DA5", "goal");
  T(s, [{ text: "My goal: ", options: { bold: true } }, { text: "grow faster than +1 % – with focus on fewer, stronger brands, not with more brands." }], { x: 0.7, y: 4.4, w: 8.6, h: 0.65, fontSize: 14, color: WHITE, valign: "middle" });
  notes(s, ["Expand: India / SE Asia – middle class grows; products made there (like Gillette Guard)", "Expand: Thorne to Europe + Asia; online + live-stream selling (China)", "Shrink: sell weak brands; distributors instead of plants in unstable countries", "Change: local for local → tariffs hurt less; cold-wash + refills (Europe)", "Premium + budget offer per category → no customers lost to private labels"]);

  // 12 Schluss
  pres.addSection({ title: "Closing" });
  s = pres.addSlide({ masterName: "DARK", sectionTitle: "Closing" });
  T(s, "Thank you – questions?", { x: 0.6, y: 1.6, w: 5.7, h: 2.0, fontSize: 40, bold: true, color: WHITE, valign: "middle", objectName: "title" });
  logo(s);
  notes(s, ["How: direct investment + acquisitions → control", "Why successful: global brands, local adaptation", "Future: focus, local production, health + emerging markets", "“Thank you – happy to answer your questions”"]);

  // 13 Quellen
  s = content("Closing", "References");
  T(s, ["P&G (2026): Fourth Quarter and Fiscal Year 2026 Results, 29 July 2026, us.pg.com/newsroom",
    "P&G (2026): Fiscal Year 2027 First Quarter Results, 22 October 2026, us.pg.com/newsroom",
    "P&G (2026): Annual Report 2026 – Financial Highlights, us.pg.com/annualreport2026",
    "P&G: Our History, us.pg.com/pg-history",
    "Reuters/Yahoo Finance (2025): P&G to cut 7,000 jobs, exit brands; tariff costs of ~$1 bn",
    "Quartz (2026): P&G Q3 2026 earnings – tariff estimate ~$400 m after tax",
    "Dawn (2025): P&G winding down operations in Pakistan, will rely on third-party distributors",
    "Food Manufacture (2026): Procter & Gamble acquires Thorne for $3.8 bn",
    "Reuters (2017): Kao aims to bolster “Made in Japan” cachet in China diaper market",
    "P&G (2015): Form 8-K – deconsolidation of Venezuelan subsidiaries",
    "CNBC (2024): P&G’s SK-II sales hurt by Japan wastewater release",
    "Earlier group presentation “P&G’s Pert Plus: a Pan-European brand?” (2025)",
  ].map((t, k, a) => ({ text: t, options: { bullet: { type: "number" }, breakLine: k < a.length - 1 } })), { x: 0.5, y: 1.05, w: 9, h: 4.0, fontSize: 11.5, color: C.text1, valign: "top", paraSpaceAfter: 3 });

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})().catch(e => { console.error(e); process.exit(1); });
