const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const path = require("path");
const { applyTheme } = require("/root/.claude/skills/synced/59559d32-19f5-4e2e-9b42-bea8a8be17f3_b019faca-fdde-4b34-863a-fe04e0ab8774/pptx/scripts/apply_theme.js");

// Bilder (P&G-Logo = image3.png, Markenübersicht = image4.png) stammen aus der Vorgänger-Präsentation in Drive
const MEDIA = process.env.MEDIA || path.join(__dirname, "..", "alt", "ppt", "media");
const OUT = process.argv[2] || "PG_Praesentation.pptx";

const THEME = {
  name: "PG Blue",
  headFontFace: "Arial",
  bodyFontFace: "Arial",
  colors: {
    dk1: "1B1F2A", lt1: "FFFFFF", dk2: "003DA5", lt2: "EEF3FB",
    accent1: "003DA5", accent2: "F28C28", accent3: "2E8B57", accent4: "C8102E",
    accent5: "6FA8DC", accent6: "6B7280", hlink: "003DA5", folHlink: "6FA8DC",
  },
};
const H = THEME.colors; // hex (nur für hex-pflichtige Optionen)

async function icon(Comp, color = "#FFFFFF") {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625
  pres.author = "International Business, DHBW";
  pres.title = "Procter & Gamble: Going Global";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;

  // ---------- Layouts ----------
  pres.defineSlideMaster({
    title: "DARK",
    background: { color: C.text2 },
    objects: [
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENT",
    background: { color: C.background1 },
    margin: [0.5, 0.5, 0.5, 0.5],
    objects: [
      { text: { text: "Procter & Gamble · International Business", options: { x: 0.5, y: 5.28, w: 5, h: 0.25, fontSize: 9, color: C.accent6, margin: 0 } } },
    ],
    slideNumber: { x: 9.1, y: 5.28, w: 0.4, h: 0.25, fontSize: 9, color: C.accent6, align: "right" },
  });

  const I = {
    globe: await icon(fa.FaGlobeAmericas), box: await icon(fa.FaBoxOpen), tag: await icon(fa.FaTag),
    store: await icon(fa.FaStore), bull: await icon(fa.FaBullhorn), warn: await icon(fa.FaExclamationTriangle),
    up: await icon(fa.FaArrowUp), down: await icon(fa.FaCompressAlt), sync: await icon(fa.FaSyncAlt),
    check: await icon(fa.FaCheck), tilde: await icon(fa.FaAdjust), flag: await icon(fa.FaFlag),
    tv: await icon(fa.FaTv), leaf: await icon(fa.FaLeaf), users: await icon(fa.FaUsers), heart: await icon(fa.FaHeart),
  };
  const circleIcon = (s, img, x, y, d, color, name) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color }, line: { color }, objectName: name + " circle" });
    const p = d * 0.25;
    s.addImage({ data: img, x: x + p, y: y + p, w: d - 2 * p, h: d - 2 * p, objectName: name + " icon", altText: name });
  };
  const card = (s, x, y, w, h, name, fill = C.background2) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fill }, line: { color: fill }, objectName: name });
  const content = (sec, kicker, title) => {
    const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: sec });
    s.addText(kicker, { x: 0.5, y: 0.22, w: 9, h: 0.3, fontSize: 11, bold: true, color: C.accent2, margin: 0, valign: "middle", isTextBox: true, objectName: "kicker" });
    s.addText(title, { x: 0.5, y: 0.5, w: 9, h: 0.62, fontSize: 26, bold: true, color: C.text2, fontFace: THEME.headFontFace, margin: 0, valign: "middle", align: "left", isTextBox: true, objectName: "title" });
    return s;
  };

  // ---------- 1 Title ----------
  pres.addSection({ title: "Intro" });
  let s = pres.addSlide({ masterName: "DARK", sectionTitle: "Intro" });
  s.addText("Procter & Gamble: Going Global", { x: 0.6, y: 1.5, w: 5.6, h: 1.5, fontSize: 38, bold: true, color: C.background1, fontFace: THEME.headFontFace, valign: "bottom", align: "left", margin: 0, isTextBox: true, objectName: "title" });
  s.addText([
    { text: "How a soap maker from Cincinnati became a world leader in consumer goods – and where it should go next", options: { breakLine: true } },
    { text: " ", options: { breakLine: true, fontSize: 8 } },
    { text: "International Business · DHBW Ravensburg · November 2026", options: { fontSize: 12, color: C.accent5 } },
  ], { x: 0.6, y: 3.15, w: 5.6, h: 1.4, color: C.background1, valign: "top", margin: 0, isTextBox: true, objectName: "subtitle", fontSize: 15 });
  s.addShape(pres.shapes.OVAL, { x: 6.55, y: 1.05, w: 3.0, h: 3.0, fill: { color: C.background1 }, line: { color: C.background1 }, objectName: "logo circle" });
  s.addImage({ path: path.join(MEDIA, "image3.png"), x: 6.8, y: 1.3, w: 2.5, h: 2.5, objectName: "P&G logo", altText: "P&G logo" });
  s.addNotes("Hook: Quick question to start – who of you used a P&G product today? Ariel, Pampers, Gillette, Oral-B, Head & Shoulders, Febreze ... most of you, without knowing it. That is exactly the topic: P&G sells its brands almost everywhere in the world. In the next 10 minutes I answer four questions: How did P&G go international? What did it have to adapt? Which challenges does it face and how well did it cope? And what would I do as CEO?");

  // ---------- 2 At a glance ----------
  s = content("Intro", "COMPANY PROFILE", "P&G at a glance");
  const stats = [
    ["1837", "founded in Cincinnati, Ohio (soap & candles)"],
    ["$87.0 bn", "net sales in fiscal year 2026 (+3 %)"],
    ["~180", "countries where P&G brands are sold"],
  ];
  stats.forEach(([n, l], i) => {
    const y = 1.35 + i * 1.22;
    card(s, 0.5, y, 4.3, 1.05, "stat card " + (i + 1));
    s.addText(n, { x: 0.7, y: y + 0.08, w: 1.9, h: 0.9, fontSize: 30, bold: true, color: C.text2, fontFace: THEME.headFontFace, valign: "middle", margin: 0, isTextBox: true });
    s.addText(l, { x: 2.65, y: y + 0.08, w: 2.05, h: 0.9, fontSize: 13, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  s.addChart(pres.charts.DOUGHNUT, [{ name: "Net sales FY2026", labels: ["North America", "Europe", "Latin America", "Greater China", "Asia Pacific", "India, Middle East & Africa"], values: [51, 23, 7, 7, 7, 5] }], {
    x: 5.1, y: 1.2, w: 4.4, h: 3.85, holeSize: 55,
    chartColors: [H.accent1, H.accent2, H.accent3, H.accent4, H.accent5, H.accent6],
    showTitle: true, title: "Net sales by region, FY2026 (%)", titleFontSize: 12, titleColor: H.dk1, titleFontFace: "+mn-lt",
    showLegend: true, legendPos: "r", legendFontSize: 10, legendFontFace: "+mn-lt", legendColor: H.dk1,
    showValue: true, showPercent: false, dataLabelColor: "FFFFFF", dataLabelFontSize: 10, dataLabelFontFace: "+mn-lt",
    objectName: "regional sales chart",
  });
  s.addNotes("P&G was founded in 1837 by William Procter and James Gamble. Today it has 5 segments: Fabric & Home Care (Ariel, Tide), Baby & Family Care (Pampers), Beauty (Pantene, SK-II), Grooming (Gillette) and Health Care (Oral-B, Vicks). In fiscal year 2026 (ended June 2026) net sales were 87 billion dollars. Look at the chart: more than half of the sales still come from North America, Europe is number two with 23 %. China, Latin America and Asia Pacific are only about 7 % each. Since January 2026 the CEO is Shailesh Jejurikar.");

  // ---------- 3 Agenda ----------
  s = content("Intro", "AGENDA", "Four questions about P&G");
  s.addImage({ path: path.join(MEDIA, "image4.png"), x: 0.5, y: 1.35, w: 4.6, h: 2.66, objectName: "brand portfolio", altText: "P&G brand portfolio" });
  s.addText("Some of P&G's global brands", { x: 0.5, y: 4.08, w: 4.6, h: 0.3, fontSize: 10, italic: true, color: C.accent6, margin: 0, isTextBox: true });
  const qs = ["How did P&G go international?", "What did it have to adapt to be successful abroad?", "Which challenges does it face – and how well did it cope?", "If I were the CEO: where would I take P&G?"];
  qs.forEach((q, i) => {
    const y = 1.35 + i * 0.82;
    s.addShape(pres.shapes.OVAL, { x: 5.45, y: y + 0.08, w: 0.5, h: 0.5, fill: { color: C.text2 }, line: { color: C.text2 }, objectName: "agenda nr " + (i + 1) });
    s.addText(String(i + 1), { x: 5.45, y: y + 0.08, w: 0.5, h: 0.5, fontSize: 16, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0, isTextBox: true });
    s.addText(q, { x: 6.1, y, w: 3.4, h: 0.66, fontSize: 14, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  s.addNotes("Here you see a part of P&G's brand portfolio – many brands you know. My presentation follows the four questions from the last slide of the script.");

  // ---------- 4 Timeline ----------
  pres.addSection({ title: "1 Going international" });
  s = content("1 Going international", "QUESTION 1", "How did P&G go international? – Timeline");
  const tl = [
    ["1837", "Founded in Cincinnati", "soap & candles"],
    ["1915", "Canada", "first plant abroad (greenfield)"],
    ["1930", "UK", "acquires Thomas Hedley"],
    ["1988", "China", "first brand via joint venture"],
    ["2005", "Gillette", "buys it for $57 bn"],
    ["2023–25", "Nigeria, Argentina, Pakistan", "own plants → distributors"],
    ["2026", "Thorne", "buys it for $3.8 bn"],
  ];
  s.addShape(pres.shapes.LINE, { x: 1.05, y: 2.55, w: 7.9, h: 0, line: { color: C.accent5, width: 3 }, objectName: "timeline line" });
  const step = 7.9 / (tl.length - 1);
  tl.forEach(([yr, t, d], i) => {
    const cx = 1.05 + i * step;
    const col = i === 5 ? C.accent4 : (i === 6 ? C.accent3 : C.text2);
    s.addShape(pres.shapes.OVAL, { x: cx - 0.13, y: 2.42, w: 0.26, h: 0.26, fill: { color: col }, line: { color: C.background1, width: 2 }, objectName: "milestone dot " + yr });
    s.addText(yr, { x: cx - 0.65, y: 1.9, w: 1.3, h: 0.4, fontSize: 16, bold: true, color: col, align: "center", margin: 0, isTextBox: true });
    s.addText([{ text: t, options: { bold: true, breakLine: true } }, { text: d, options: { color: C.accent6 } }], { x: cx - 0.68, y: 2.85, w: 1.36, h: 1.1, fontSize: 11, color: C.text1, align: "center", valign: "top", margin: 0, isTextBox: true });
  });
  card(s, 0.5, 4.2, 9, 0.85, "timeline takeaway");
  s.addText([{ text: "Pattern: ", options: { bold: true, color: C.text2 } }, { text: "first neighbours (Canada, UK), then Asia – mostly with own plants and acquisitions. Since 2023 P&G steps back in crisis markets." }], { x: 0.7, y: 4.25, w: 8.6, h: 0.75, fontSize: 14, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  s.addNotes("P&G started international business early. 1915 it built its first plant outside the US in Hamilton, Canada – a greenfield investment. 1930 it bought Thomas Hedley in Newcastle, England – the first overseas subsidiary. Japan followed in the 1970s, China in 1988 with a joint venture. The biggest deal was Gillette in 2005 for 57 billion dollars. Interesting: since 2023 P&G goes the opposite way in some markets – in Nigeria, Argentina and Pakistan it closed local production and now sells through distributors. And in 2026 it bought the supplement maker Thorne for 3.8 billion dollars to grow in health and wellness. This also fits the gravity model from the script: first big and close countries like Canada and the UK.");

  // ---------- 5 Entry modes ----------
  s = content("1 Going international", "QUESTION 1", "Which entry modes did P&G use?");
  const modes = [
    ["Indirect export", "hardly used – P&G wants to control brand and quality", C.accent6, 0.15],
    ["Direct export", "foreign distributors: Nigeria (2023), Argentina (2024), Pakistan (2025)", C.accent5, 0.45],
    ["Contract arrangements", "rarely – licensing would mean less control over the brand", C.accent6, 0.15],
    ["Direct investment", "subsidiaries & plants (Canada 1915), acquisitions (Hedley, Gillette, Thorne), joint venture (China 1988)", C.text2, 1],
  ];
  modes.forEach(([t, d, col, bar], i) => {
    const x = 0.5 + i * 2.3, y = 1.55 + (3 - i) * 0.0;
    card(s, x, 1.35, 2.1, 2.3, "mode card " + (i + 1));
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.35, w: 2.1, h: 0.55, fill: { color: col }, line: { color: col }, objectName: "mode header " + (i + 1) });
    s.addText(t, { x: x + 0.1, y: 1.35, w: 1.9, h: 0.55, fontSize: 14, bold: true, color: C.background1, valign: "middle", margin: 0, isTextBox: true });
    s.addText(d, { x: x + 0.12, y: 2.0, w: 1.86, h: 1.05, fontSize: 12.5, color: C.text1, valign: "top", margin: 0, isTextBox: true });
    s.addText("Use at P&G", { x: x + 0.12, y: 3.12, w: 1.86, h: 0.2, fontSize: 9, color: C.accent6, margin: 0, isTextBox: true });
    s.addShape(pres.shapes.RECTANGLE, { x: x + 0.12, y: 3.36, w: 1.86, h: 0.1, fill: { color: "D9DEE7" }, line: { color: "D9DEE7" }, objectName: "use bar bg " + (i + 1) });
    s.addShape(pres.shapes.RECTANGLE, { x: x + 0.12, y: 3.36, w: 1.86 * bar, h: 0.1, fill: { color: col }, line: { color: col }, objectName: "use bar " + (i + 1) });
  });
  s.addShape(pres.shapes.LINE, { x: 0.6, y: 3.85, w: 8.8, h: 0, line: { color: C.accent2, width: 2, endArrowType: "triangle" }, objectName: "risk arrow" });
  s.addText("investment, control, profit – and risk increase →", { x: 0.6, y: 3.92, w: 8.8, h: 0.3, fontSize: 12, italic: true, color: C.accent2, margin: 0, isTextBox: true });
  card(s, 0.5, 4.35, 9, 0.7, "entry takeaway");
  s.addText([{ text: "Key point: ", options: { bold: true, color: C.text2 } }, { text: "P&G prefers maximum control – but in crisis markets it moves back to direct export." }], { x: 0.7, y: 4.35, w: 8.6, h: 0.7, fontSize: 14, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  s.addNotes("This is the matrix from our script, from indirect export to direct investment. P&G clearly prefers direct investment: own subsidiaries (pronounce: sub-SID-ee-air-ee), own plants and acquisitions. The reason: P&G lives from strong brands, so it wants full control over quality, marketing and distribution. But direct investment also means the highest risk. That is why P&G recently moved one step back in unstable markets like Pakistan or Argentina: instead of an own subsidiary, independent distributors now import and sell the products. So P&G uses the matrix in both directions.");

  // ---------- 6 Adaptation ----------
  pres.addSection({ title: "2 Adaptation" });
  s = content("2 Adaptation", "QUESTION 2", "What did P&G have to adapt?");
  s.addText("„As much standardization as possible, as little localization as necessary“ – P&G's Euro-balancing rule", { x: 0.5, y: 1.2, w: 9, h: 0.35, fontSize: 13, italic: true, color: C.accent6, margin: 0, isTextBox: true });
  const ad = [
    [I.box, "Product", C.text2, [
      ["Gillette Guard (India, 2010): ", "a new low-cost razor, developed for Indian men who often shave with little water – a real product invention"],
      ["Sachets: ", "single-use shampoo packs for low incomes"],
    ]],
    [I.tag, "Brand name", C.accent2, [
      ["Tide (USA) = Ariel ", "(Europe, Asia) – same detergent, different brand"],
      ["Vicks → „Wick“ ", "in Germany – easier and safer to pronounce"],
      ["Pert Plus → „Wash & Go“ ", "(Europe), „Rejoice“ (Asia)"],
    ]],
    [I.users, "Product range", C.accent3, [
      ["Premium in rich markets: ", "SK-II (skin care, China/Japan), Gillette Labs"],
      ["Basic in emerging markets: ", "cheaper versions and small pack sizes"],
    ]],
  ];
  ad.forEach(([img, t, col, items], i) => {
    const x = 0.5 + i * 3.05;
    card(s, x, 1.7, 2.85, 2.55, "adapt card " + (i + 1));
    circleIcon(s, img, x + 0.15, 1.82, 0.5, col, t);
    s.addText(t, { x: x + 0.75, y: 1.82, w: 2.0, h: 0.5, fontSize: 16, bold: true, color: col, valign: "middle", margin: 0, isTextBox: true });
    s.addText(items.map(([b, r], k) => ({ text: b, options: { bold: true, bullet: true, breakLine: false, paraSpaceAfter: 6 } })).flatMap((o, k) => [o, { text: items[k][1], options: { breakLine: k < items.length - 1 } }]),
      { x: x + 0.15, y: 2.4, w: 2.6, h: 1.8, fontSize: 12, color: C.text1, valign: "top", margin: 0, isTextBox: true });
  });
  card(s, 0.5, 4.4, 9, 0.65, "adapt takeaway", C.text2);
  s.addText([{ text: "Rule of thumb: ", options: { bold: true } }, { text: "technology global – product, name, size and price local." }], { x: 0.7, y: 4.4, w: 8.6, h: 0.65, fontSize: 14, color: C.background1, valign: "middle", margin: 0, isTextBox: true });
  s.addNotes("To be successful abroad P&G follows one rule: as much standardization as possible, as little localization as necessary. The technology inside is mostly global, but the product, the name and the range are adapted. Example of a real product invention: Gillette Guard. P&G researched how men in India shave – often with just a cup of water and little money. So they built a completely new, very cheap razor that is easy to rinse. That is not just a new label, it is a new product. Second: brand names. In the US the detergent is called Tide, in Europe and Asia Ariel. Vicks is called Wick in Germany because of the pronunciation. And Pert Plus from the old Pan-European case was sold as Wash & Go in Europe. Third: the product range – premium brands like SK-II in rich markets, smaller and cheaper packs like sachets in emerging markets.");

  // ---------- 7 Advertising comparison ----------
  s = content("2 Adaptation", "QUESTION 2 · INTERNATIONAL AD COMPARISON", "Same product, different message");
  const ads = [
    [I.tv, "USA", "Tide: „It's a Tide Ad“", "Super Bowl 2018", "Humour & entertainment – every clean shirt in other ads becomes a Tide ad", C.text2],
    [I.users, "India", "Ariel: #ShareTheLoad", "since 2015", "Social message – „Why is laundry only a woman's job?“ Fathers start doing laundry", C.accent2],
    [I.leaf, "Europe (UK)", "Ariel: „Turn to 30“", "2020s", "Sustainability & saving money – wash at 30 °C, save energy, still clean", C.accent3],
  ];
  ads.forEach(([img, land, t, when, msg, col], i) => {
    const x = 0.5 + i * 3.05;
    card(s, x, 1.3, 2.85, 2.75, "ad card " + land);
    circleIcon(s, img, x + 0.15, 1.42, 0.5, col, land);
    s.addText(land, { x: x + 0.75, y: 1.42, w: 2.0, h: 0.5, fontSize: 16, bold: true, color: col, valign: "middle", margin: 0, isTextBox: true });
    s.addText([{ text: t, options: { bold: true, breakLine: true } }, { text: when, options: { fontSize: 11, color: C.accent6 } }], { x: x + 0.15, y: 2.02, w: 2.6, h: 0.65, fontSize: 14, color: C.text1, valign: "top", margin: 0, isTextBox: true });
    s.addText(msg, { x: x + 0.15, y: 2.72, w: 2.6, h: 1.25, fontSize: 12.5, color: C.text1, valign: "top", margin: 0, isTextBox: true });
  });
  card(s, 0.5, 4.2, 9, 0.85, "global campaign", C.text2);
  circleIcon(s, I.heart, 0.65, 4.33, 0.5, C.accent4, "Thank you Mom");
  s.addText([{ text: "Standardized worldwide: ", options: { bold: true } }, { text: "„Thank You, Mom“ (Olympic Games since 2012) – one emotional story for all countries, only translated." }], { x: 1.3, y: 4.25, w: 8.05, h: 0.75, fontSize: 13, color: C.background1, valign: "middle", margin: 0, isTextBox: true });
  s.addNotes("This slide is the most important one for international marketing: the same type of product – laundry detergent – is advertised completely differently. In the USA, Tide made a famous Super Bowl ad in 2018: humour, every ad with a clean shirt was suddenly a Tide ad. In India, Ariel uses a social message: #ShareTheLoad asks why laundry is only the job of women – very emotional and it started a public discussion. In the UK, Ariel's Turn to 30 campaign tells people to wash at 30 degrees: it saves energy and money – that fits European values like sustainability. Only the big Olympic campaign Thank You, Mom is the same worldwide, because the love of a mother is understood everywhere. Lesson: product global, message local. If possible, show one of the spots for 20 seconds here.");

  // ---------- 8 Marketing mix + price ----------
  s = content("2 Adaptation", "QUESTION 2 · MARKETING MIX", "Global brands, local 4 Ps");
  const mix = [
    [I.box, "Product", "global core technology, local formulas, sizes and names"],
    [I.tag, "Price", "premium in USA/Europe, price ladder with small packs in emerging markets"],
    [I.store, "Place", "supermarkets & drugstores in the West; small family shops in India; live-stream e-commerce in China"],
    [I.bull, "Promotion", "local stories and media, few global campaigns"],
  ];
  mix.forEach(([img, t, d], i) => {
    const y = 1.32 + i * 0.93;
    circleIcon(s, img, 0.5, y + 0.07, 0.6, C.text2, t);
    s.addText(t, { x: 1.25, y, w: 1.3, h: 0.75, fontSize: 15, bold: true, color: C.text2, valign: "middle", margin: 0, isTextBox: true });
    s.addText(d, { x: 2.55, y, w: 3.2, h: 0.75, fontSize: 12.5, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  card(s, 6.05, 1.32, 3.45, 3.73, "grey import box", "FDF1E4");
  s.addText("International price strategy", { x: 6.25, y: 1.42, w: 3.1, h: 0.4, fontSize: 15, bold: true, color: C.accent2, margin: 0, isTextBox: true });
  s.addText([
    { text: "Problem: ", options: { bold: true } },
    { text: "dealers buy cheap in emerging markets and resell in Europe (grey imports).", options: { breakLine: true } },
    { text: " ", options: { fontSize: 6, breakLine: true } },
    { text: "P&G's answers:", options: { bold: true, breakLine: true } },
    { text: "country-specific packs (language, size)", options: { bullet: true, breakLine: true } },
    { text: "different brand names (Tide / Ariel)", options: { bullet: true, breakLine: true } },
    { text: "distribution contracts with fixed areas", options: { bullet: true, breakLine: true } },
    { text: "keep price gaps small", options: { bullet: true } },
  ], { x: 6.25, y: 1.85, w: 3.1, h: 3.1, fontSize: 12.5, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 3, isTextBox: true });
  s.addNotes("Here the marketing mix in short. Product: global technology, local formulas and sizes. Price: premium in the US and Europe, a price ladder with small packs in emerging markets. Place: in Germany supermarkets and drugstores like dm, in India millions of small family shops, in China a lot of sales via live-stream shopping. Promotion: mostly local stories. On the right an important point for international pricing: if a product is much cheaper in India than in Germany, dealers could buy it there and resell it here – grey imports. P&G prevents this with country-specific packaging, different brand names, contracts with distributors for fixed areas and by keeping price differences small.");

  // ---------- 9 Challenges ----------
  pres.addSection({ title: "3 Challenges" });
  s = content("3 Challenges", "QUESTION 3", "Challenges & extraordinary events abroad");
  const ch = [
    ["1980s", "Europe", "no coordination between country units, slow launches (Pert Plus case)", C.accent6],
    ["2022", "Russia", "war: portfolio cut to basic products, no new investment and ads", C.accent4],
    ["2023", "China", "boycott of Japanese brands after Fukushima water release hits SK-II", C.accent4],
    ["2023–25", "Emerging markets", "Nigeria, Argentina, Pakistan: currency crises, lack of dollars → local production closed", C.accent2],
    ["2025–26", "USA tariffs", "expected costs of ~$1 bn → prices up on about 1/4 of US products", C.accent2],
    ["ongoing", "Competition", "Unilever, L'Oréal, local brands and cheap private labels", C.text2],
  ];
  ch.forEach(([yr, t, d, col], i) => {
    const x = 0.5 + (i % 3) * 3.05, y = 1.3 + Math.floor(i / 3) * 1.9;
    card(s, x, y, 2.85, 1.75, "challenge " + t);
    circleIcon(s, I.warn, x + 0.15, y + 0.15, 0.45, col, t);
    s.addText([{ text: yr, options: { fontSize: 11, color: C.accent6, breakLine: true } }, { text: t, options: { bold: true, color: col } }], { x: x + 0.7, y: y + 0.1, w: 2.05, h: 0.6, fontSize: 14, valign: "middle", margin: 0, isTextBox: true });
    s.addText(d, { x: x + 0.15, y: y + 0.75, w: 2.6, h: 0.95, fontSize: 13, color: C.text1, valign: "top", margin: 0, isTextBox: true });
  });
  s.addNotes("Being international brings many risks. Already in the 1980s the European country units did not work together – the old Pert Plus case. Today the events are bigger: In 2022, after the attack on Ukraine, P&G reduced its business in Russia to basic products like diapers and stopped new investments and advertising. In 2023 Chinese consumers boycotted Japanese products after Japan released Fukushima water – this hit SK-II, a Japanese premium brand of P&G. In Nigeria, Argentina and Pakistan currency crises made it very hard to pay for imports and to earn money – so P&G closed its local operations. And since 2025 the US tariffs: P&G expected costs of about 1 billion dollars before tax and raised prices on about a quarter of its US products. Plus strong competitors and cheap private labels everywhere.");

  // ---------- 10 Coping ----------
  s = content("3 Challenges", "QUESTION 3", "How well did P&G cope?");
  const cope = [
    [I.check, C.accent3, "Tariffs", "price increases, savings, restructuring (−7,000 office jobs) → cost cut to ~$400 m after tax"],
    [I.check, C.accent3, "Crisis markets", "distributors instead of own plants: brands stay available, less risk – but local jobs lost"],
    [I.tilde, C.accent2, "China / SK-II", "SK-II grows again, but skin-care volume in China still declined in 2026"],
    [I.tilde, C.accent2, "Russia", "only essentials – compromise between ethics and supply of basic goods"],
  ];
  cope.forEach(([img, col, t, d], i) => {
    const y = 1.3 + i * 0.92;
    circleIcon(s, img, 0.5, y + 0.1, 0.55, col, t);
    s.addText(t, { x: 1.2, y, w: 1.6, h: 0.75, fontSize: 15, bold: true, color: col, valign: "middle", margin: 0, isTextBox: true });
    s.addText(d, { x: 2.8, y, w: 3.3, h: 0.75, fontSize: 12.5, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  card(s, 6.45, 1.3, 3.05, 3.75, "results box", C.text2);
  s.addText("Result", { x: 6.65, y: 1.4, w: 2.7, h: 0.4, fontSize: 15, bold: true, color: C.accent5, margin: 0, isTextBox: true });
  s.addText([{ text: "+1 %", options: { fontSize: 32, bold: true, breakLine: true } }, { text: "organic sales FY2026 (low end of target)", options: { fontSize: 12 } }], { x: 6.65, y: 1.85, w: 2.7, h: 1.15, color: C.background1, valign: "top", margin: 0, isTextBox: true });
  s.addText([{ text: "+4 %", options: { fontSize: 32, bold: true, breakLine: true } }, { text: "organic sales Q1 FY2027 – all 6 regions grow", options: { fontSize: 12 } }], { x: 6.65, y: 3.05, w: 2.7, h: 1.15, color: C.background1, valign: "top", margin: 0, isTextBox: true });
  s.addText("Coped well – but growth is slow.", { x: 6.65, y: 4.3, w: 2.7, h: 0.6, fontSize: 13, bold: true, italic: true, color: C.accent2, valign: "middle", margin: 0, isTextBox: true });
  s.addNotes("How well did they cope? Tariffs: P&G raised prices, saved costs and announced to cut about 7,000 non-manufacturing jobs. In April 2026 the expected tariff cost was reduced to about 400 million dollars after tax. Crisis markets: the switch to distributors was smart – the brands stay on the shelves, but P&G carries less risk. The downside are lost local jobs, and in Pakistan people called it a red flag for the investment climate. China: SK-II grows again, but volume in skin care in China still went down. Russia is an ethical compromise. Overall result: in fiscal year 2026 organic sales grew only 1 percent, but the first quarter of the new year shows plus 4 percent and all six regions grow. So: P&G coped well, but growth is slow.");

  // ---------- 11 CEO ----------
  pres.addSection({ title: "4 CEO" });
  s = content("4 CEO", "QUESTION 4", "If I were the CEO of P&G …");
  const ceo = [
    [I.up, C.accent3, "Expand", [
      "India & Southeast Asia: growing middle class – affordable products developed there",
      "Health & wellness: take Thorne to Europe and Asia",
      "E-commerce & live-stream selling",
    ]],
    [I.down, C.accent4, "Shrink / eliminate", [
      "weak, slow-growing brands – sell them",
      "own plants in unstable markets → distributors",
      "plastic-heavy packaging",
    ]],
    [I.sync, C.text2, "Change / add", [
      "„Local for local“: produce where you sell → less tariff risk",
      "cold-wash, refill & concentrated products",
      "a premium and a budget offer in every category",
    ]],
  ];
  ceo.forEach(([img, col, t, items], i) => {
    const x = 0.5 + i * 3.05;
    card(s, x, 1.3, 2.85, 2.95, "ceo " + t);
    circleIcon(s, img, x + 0.15, 1.42, 0.5, col, t);
    s.addText(t, { x: x + 0.75, y: 1.42, w: 2.0, h: 0.5, fontSize: 16, bold: true, color: col, valign: "middle", margin: 0, isTextBox: true });
    s.addText(items.map((it, k) => ({ text: it, options: { bullet: true, breakLine: k < items.length - 1 } })), { x: x + 0.15, y: 2.05, w: 2.6, h: 2.1, fontSize: 12.5, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 8, isTextBox: true });
  });
  card(s, 0.5, 4.4, 9, 0.65, "ceo goal", C.text2);
  s.addText([{ text: "My goal: ", options: { bold: true } }, { text: "grow faster than +1 % – with focus on fewer, stronger brands, not with more brands." }], { x: 0.7, y: 4.4, w: 8.6, h: 0.65, fontSize: 14, color: C.background1, valign: "middle", margin: 0, isTextBox: true });
  s.addNotes("If I were the CEO, I would do three things. Expand: India and Southeast Asia, because the middle class is growing fast. But with products developed there, like Gillette Guard, not just cheaper copies. Second, health and wellness: P&G just bought Thorne, a US supplement brand – I would bring it to Europe and Asia. Third, more online and live-stream selling, which is huge in China. Shrink: sell weak brands that do not grow, and in unstable countries use distributors instead of own plants. Change: produce where you sell – local for local – so tariffs hurt less. And invest in sustainable products like cold-wash detergents and refills, because European consumers want this. In every category I would offer a premium and a budget product, so P&G does not lose customers to private labels.");

  // ---------- 12 Closing ----------
  pres.addSection({ title: "Closing" });
  s = pres.addSlide({ masterName: "DARK", sectionTitle: "Closing" });
  s.addText("Thank you – questions?", { x: 0.6, y: 1.5, w: 5.6, h: 1.5, fontSize: 38, bold: true, color: C.background1, fontFace: THEME.headFontFace, valign: "bottom", align: "left", margin: 0, isTextBox: true, objectName: "title" });
  s.addText([
    { text: "Went global mainly by direct investment & acquisitions – full control", options: { bullet: true, breakLine: true } },
    { text: "Success: global brands, local products, names, prices and ads", options: { bullet: true, breakLine: true } },
    { text: "Next: focus the portfolio, produce locally, grow in health & emerging markets", options: { bullet: true } },
  ], { x: 0.6, y: 3.15, w: 5.6, h: 1.4, color: C.background1, valign: "top", margin: 0, isTextBox: true, objectName: "subtitle", fontSize: 14, paraSpaceAfter: 6 });
  s.addShape(pres.shapes.OVAL, { x: 6.55, y: 1.05, w: 3.0, h: 3.0, fill: { color: C.background1 }, line: { color: C.background1 }, objectName: "logo circle" });
  s.addImage({ path: path.join(MEDIA, "image3.png"), x: 6.8, y: 1.3, w: 2.5, h: 2.5, objectName: "P&G logo", altText: "P&G logo" });
  s.addNotes("To sum up in three sentences: P&G went international mainly through direct investment and acquisitions, because it wants full control over its brands. It was successful because it combines global brands with local adaptation – product, name, price and advertising. And for the future it has to focus its portfolio, produce closer to its customers and grow in health and in emerging markets. Thank you for your attention – I am happy to answer your questions.");

  // ---------- 13 References ----------
  s = content("Closing", "SOURCES", "References");
  s.addText([
    "P&G (2026): Fourth Quarter and Fiscal Year 2026 Results, 29 July 2026, us.pg.com/newsroom",
    "P&G (2026): Fiscal Year 2027 First Quarter Results, 22 October 2026, us.pg.com/newsroom",
    "P&G (2026): Annual Report 2026 – Financial Highlights, us.pg.com/annualreport2026",
    "P&G: Our History, us.pg.com/pg-history",
    "Reuters/Yahoo Finance (2025): P&G to cut 7,000 jobs, exit brands; tariff costs of ~$1 bn",
    "Quartz (2026): P&G Q3 2026 earnings – tariff estimate ~$400 m after tax",
    "Dawn (2025): P&G winding down operations in Pakistan, will rely on third-party distributors",
    "Food Manufacture (2026): Procter & Gamble acquires Thorne for $3.8 bn",
    "Earlier group presentation „P&G's Pert Plus: a Pan-European brand?“ (2025)",
  ].map((t, k, a) => ({ text: t, options: { bullet: { type: "number" }, breakLine: k < a.length - 1 } })),
  { x: 0.5, y: 1.3, w: 9, h: 3.8, fontSize: 12, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 4, isTextBox: true });

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})().catch(e => { console.error(e); process.exit(1); });
