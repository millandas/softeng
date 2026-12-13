// Browser checks B1-B9 of docs/integration_report.md, on the real client and restaurant pages.
//
// Drives headless Chrome through the DevTools protocol (no dependency beyond Node 22+ and
// Chrome). Start the application freshly first (seed data, no orders), then, from the
// project folder:
//     node tests/browser_checks.mjs [output-folder]
// Prints one observation per step, writes them to <output-folder>/browser_checks.json with
// screenshots (default folder: docs/browser_checks). CHROME overrides the Chrome binary
// and BASE_URL the application address.
import { spawn } from "node:child_process";
import { writeFileSync, mkdirSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const OUTPUT_FOLDER = process.argv[2] ?? "docs/browser_checks";
const BASE = process.env.BASE_URL ?? "http://127.0.0.1:8000";
const CHROME = process.env.CHROME ?? "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const PORT = 9333;
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
mkdirSync(OUTPUT_FOLDER, { recursive: true });

// A throwaway profile: the user's own Chrome profile is never used.
const chrome = spawn(CHROME, [
  "--headless=new", `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${mkdtempSync(join(tmpdir(), "browser-checks-"))}`,
  "--no-first-run", "--no-default-browser-check", "--window-size=1200,1600", "about:blank"],
  { stdio: "ignore" });

async function openTarget(url) {
  for (let attempt = 0; attempt < 50; attempt++) {
    try {
      const response = await fetch(`http://127.0.0.1:${PORT}/json/new?${encodeURI(url)}`, { method: "PUT" });
      if (response.ok) return await response.json();
    } catch {}
    await sleep(200);
  }
  throw new Error("Chrome did not start");
}

async function page(url) {
  const target = await openTarget("about:blank");
  const ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise(resolve => ws.addEventListener("open", resolve));
  let lastCommandId = 0;
  const pending = new Map();
  const apiCalls = [];
  ws.addEventListener("message", event => {
    const msg = JSON.parse(event.data);
    if (msg.id && pending.has(msg.id)) { pending.get(msg.id)(msg); pending.delete(msg.id); }
    if (msg.method === "Network.requestWillBeSent" && msg.params.request.url.includes("/api/"))
      apiCalls.push(`${msg.params.request.method} ${new URL(msg.params.request.url).pathname}`);
  });
  const send = (method, params = {}) => new Promise(resolve => {
    const commandId = ++lastCommandId;
    pending.set(commandId, resolve);
    ws.send(JSON.stringify({ id: commandId, method, params }));
  });
  await send("Network.enable");
  await send("Page.enable");
  await send("Page.navigate", { url });
  const tab = {
    api: apiCalls,
    async eval(expr) {
      const reply = await send("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true });
      if (reply.result.exceptionDetails) throw new Error(reply.result.exceptionDetails.exception?.description);
      return reply.result.result.value;
    },
    async idle() {
      for (let attempt = 0; attempt < 100; attempt++) {
        if (await tab.eval("typeof busy !== 'undefined' && busy === false")) return;
        await sleep(50);
      }
      throw new Error("page stayed busy");
    },
    async shot(name) {
      const reply = await send("Page.captureScreenshot", { format: "png", captureBeyondViewport: true });
      writeFileSync(`${OUTPUT_FOLDER}/${name}.png`, Buffer.from(reply.result.data, "base64"));
    },
  };
  await sleep(500);
  await tab.idle();
  return tab;
}

// DOM helpers evaluated inside the page.
const HELPERS = `
  window.t = id => document.getElementById(id).innerText.replace(/\\s+/g, " ").trim();
  window.rowOf = (container, name) => [...document.querySelectorAll("#" + container + " .row")]
      .find(r => r.querySelector(".name")?.textContent === name);
  window.clickIn = (container, name, label) => [...rowOf(container, name).querySelectorAll("button")]
      .find(b => b.textContent === label).click();
  window.pick = (id, value) => { const s = document.getElementById(id); s.value = String(value);
      s.dispatchEvent(new Event("change")); };
  true`;

const out = {};
const log = (step, value) => { out[step] = value; console.log(step, JSON.stringify(value)); };

try {
  const client = await page(`${BASE}/`);
  await client.eval(HELPERS);

  // B1: identities, restaurant and menu
  await client.eval(`pick("user", 1)`); await client.idle();
  await client.eval(`pick("restaurant", 1)`); await client.idle();
  log("B1", await client.eval(`({users: [...document.querySelectorAll("#user option")].map(o => o.text),
      restaurants: [...document.querySelectorAll("#restaurant option")].map(o => o.text),
      menu: t("menu"),
      tartAddDisabled: rowOf("menu", "Fruit tart").querySelector("button").disabled})`));
  await client.shot("B1-client-menu");

  // B2: cart edits make no API call
  const callsBeforeCartEdits = client.api.length;
  for (const name of ["Vegetable bowl", "Vegetable bowl", "Soup"]) {
    await client.eval(`clickIn("menu", ${JSON.stringify(name)}, "Add")`); await client.idle();
  }
  const afterAdd = await client.eval(`t("cart") + " | " + t("total")`);
  await client.eval(`(() => { const q = rowOf("cart", "Soup").querySelector("input"); q.value = "3";
      q.dispatchEvent(new Event("change")); })()`);
  const afterQty = await client.eval(`t("cart") + " | " + t("total")`);
  await client.eval(`clickIn("cart", "Soup", "Remove")`); await client.idle();
  const afterRemove = await client.eval(`t("cart") + " | " + t("total")`);
  log("B2", { afterAdd, afterQty, afterRemove, apiCallsDuringCartEdits: client.api.slice(callsBeforeCartEdits) });

  // B3: switching restaurant or user clears the cart
  await client.eval(`pick("restaurant", 2)`); await client.idle();
  const afterRestaurant = await client.eval(`t("message") + " | " + t("cart")`);
  await client.eval(`pick("restaurant", 1)`); await client.idle();
  await client.eval(`clickIn("menu", "Soup", "Add")`); await client.idle();
  await client.eval(`pick("user", 2)`); await client.idle();
  const afterUser = await client.eval(`t("message") + " | " + t("cart")`);
  await client.eval(`pick("user", 1)`); await client.idle();
  log("B3", { afterRestaurant, afterUser });

  // B4: submit 2 x Vegetable bowl + 1 x Soup
  for (const name of ["Vegetable bowl", "Vegetable bowl", "Soup"]) {
    await client.eval(`clickIn("menu", ${JSON.stringify(name)}, "Add")`); await client.idle();
  }
  await client.eval(`document.getElementById("submit").click()`); await client.idle();
  log("B4", await client.eval(`({message: t("message"), cart: t("cart"), history: t("user-orders")})`));
  await client.shot("B4-client-after-submit");

  // B5: restaurant inbox shows the same order
  const resto = await page(`${BASE}/restaurant`);
  await resto.eval(HELPERS);
  await resto.eval(`pick("restaurant", 1)`); await resto.idle();
  await resto.eval(`document.getElementById("refresh-orders").click()`); await resto.idle();
  log("B5", await resto.eval(`t("restaurant-orders")`));
  await resto.shot("B5-restaurant-inbox");

  // B6: set Vegetable bowl to 13.00 and unavailable
  await resto.eval(`(() => { const r = rowOf("management", "Vegetable bowl");
      r.querySelector("input[type=text]").value = "13.00";
      r.querySelector("input[type=checkbox]").checked = false;
      [...r.querySelectorAll("button")].find(b => b.textContent === "Save").click(); })()`);
  await resto.idle();
  log("B6", await resto.eval(`(() => { const r = rowOf("management", "Vegetable bowl");
      return {message: t("message"), price: r.querySelector("input[type=text]").value,
              available: r.querySelector("input[type=checkbox]").checked}; })()`));

  // B7: client history keeps the recorded prices
  await client.eval(`document.getElementById("refresh-user").click()`); await client.idle();
  log("B7", await client.eval(`t("user-orders")`));

  // B8: dish made unavailable after the menu was loaded
  await client.eval(`document.getElementById("refresh-menu").click()`); await client.idle();
  await client.eval(`clickIn("menu", "Soup", "Add")`); await client.idle();
  await resto.eval(`(() => { const r = rowOf("management", "Soup");
      r.querySelector("input[type=checkbox]").checked = false;
      [...r.querySelectorAll("button")].find(b => b.textContent === "Save").click(); })()`);
  await resto.idle();
  await client.eval(`document.getElementById("submit").click()`); await client.idle();
  const refused = await client.eval(`({message: t("message"),
      messageIsError: document.getElementById("message").className === "error", cart: t("cart")})`);
  await client.shot("B8-client-refused");
  await client.eval(`document.getElementById("refresh-user").click()`); await client.idle();
  await resto.eval(`document.getElementById("refresh-orders").click()`); await resto.idle();
  log("B8", { ...refused, clientHistory: await client.eval(`t("user-orders")`),
              restaurantInbox: await resto.eval(`t("restaurant-orders")`) });

  // B9: a user with no orders
  await client.eval(`pick("user", 3)`); await client.idle();
  log("B9", { message: await client.eval(`t("message")`), history: await client.eval(`t("user-orders")`) });
  await client.shot("B9-client-empty-history");
} finally {
  writeFileSync(`${OUTPUT_FOLDER}/browser_checks.json`, JSON.stringify(out, null, 2));
  chrome.kill();
}
