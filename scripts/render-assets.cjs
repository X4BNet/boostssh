const fs = require('node:fs');
const path = require('node:path');
const { Resvg } = require(process.env.BOOSTSSH_RESVG_MODULE || '@resvg/resvg-js');
const { PNG } = require('pngjs');

const root = path.resolve(__dirname, '..');
const assets = path.join(root, 'store', 'assets');
const locale = path.join(root, 'store', 'en-AU');
const options = { font: { defaultFontFamily: 'Arial', loadSystemFonts: true } };

function render(svg, file, opaque = true) {
  const rgba = new Resvg(svg, options).render().asPng();
  const bytes = opaque ? PNG.sync.write(PNG.sync.read(rgba), { colorType: 2 }) : rgba;
  fs.writeFileSync(file, bytes);
}

function escapeText(text) {
  return text.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
}

// Keep the whole device capture in frame. All caption text sits outside the app UI.
function screenshot({ source, category, headline, output }) {
  const bytes = fs.readFileSync(path.join(root, 'store', 'sources', source));
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
      width="1080" height="1920" viewBox="0 0 1080 1920">
    <rect width="1080" height="1920" fill="#19272e"/>
    <rect x="52" y="39" width="8" height="28" fill="#ffd451"/>
    <text x="79" y="63" font-family="Arial" font-weight="bold" font-size="30" letter-spacing="2" fill="#ffd451">${escapeText(category)}</text>
    <text x="50" y="150" font-family="Arial" font-weight="bold" font-size="68" fill="#ffffff">${escapeText(headline)}</text>
    <image x="30" y="199" width="1020" height="1696" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,${bytes.toString('base64')}"/>
  </svg>`;
  render(svg, path.join(locale, 'phone', output));
}

render(fs.readFileSync(path.join(root, 'assets', 'feature.svg'), 'utf8'), path.join(assets, 'feature-graphic.png'));
render(fs.readFileSync(path.join(root, 'assets', 'icon.svg'), 'utf8'), path.join(assets, 'icon-512.png'), false);
fs.mkdirSync(path.join(locale, 'phone'), { recursive: true });
JSON.parse(fs.readFileSync(path.join(locale, 'screenshots.json'), 'utf8')).forEach(screenshot);
