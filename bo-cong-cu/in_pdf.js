const { chromium } = require('playwright');
const { pathToFileURL } = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  p.on('pageerror', e => { console.error(e.message); process.exit(1); });
  await p.goto(pathToFileURL(process.argv[2]).href);
  await p.waitForFunction(() => window.XONG, null, { timeout: 60000 });
  await p.pdf({ path: process.argv[3], preferCSSPageSize: true, printBackground: true, tagged: true });
  console.log(JSON.stringify(await p.evaluate(() => window.XONG)));
  await b.close();
})();
