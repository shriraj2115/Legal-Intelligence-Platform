import { expect, test, type Page } from "@playwright/test";

const alphaOrg = "00000000-0000-4000-9000-000000000001";
const bravoOrg = "00000000-0000-4000-9000-000000000002";
const bravoMatter = "00000000-0000-4000-9000-000000000004";
const api = "/api/v1/organizations";

async function login(page: Page, username: string, password: string) {
  await page.goto("/");
  await page.getByRole("button", { name: "Sign in" }).click();
  await page.locator("#username").fill(username);
  await page.locator("#password").fill(password);
  await page.locator("#kc-login").click();
  await expect(page.getByLabel("Organization")).toBeVisible();
}

test("real Keycloak sessions enforce organization, assignment, and creation permissions", async ({ browser }) => {
  const alphaPassword = process.env.DEMO_ALPHA_PASSWORD;
  const bravoPassword = process.env.DEMO_BRAVO_PASSWORD;
  if (!alphaPassword || !bravoPassword) throw new Error("Load synthetic credentials before running Playwright");

  const alpha = await browser.newPage();
  const bravo = await browser.newPage();
  try {
    const alphaRequest = alpha.waitForRequest((request) => request.url().endsWith(api));
    await login(alpha, "alpha", alphaPassword);
    const alphaHeaders = { Authorization: (await (await alphaRequest).headerValue("authorization"))! };
    await expect(alpha.getByText("Synthetic supplier dispute")).toBeVisible();
    await expect(alpha.getByRole("option", { name: "Bravo Legal" })).toHaveCount(0);
    expect((await alpha.request.get(`${api}/${bravoOrg}/matters/${bravoMatter}`, { headers: alphaHeaders })).status()).toBe(404);
    expect((await alpha.request.get(`${api}/${bravoOrg}/matters`, { headers: alphaHeaders })).status()).toBe(404);

    await alpha.getByLabel("Matter title").fill(`Synthetic preparation ${Date.now()}`);
    const created = alpha.waitForResponse((r) => r.request().method() === "POST" && r.url().endsWith("/matters"));
    await alpha.getByRole("button", { name: "Create matter" }).click();
    const response = await created;
    expect(response.status()).toBe(201);
    const matter = await response.json();
    await expect(alpha.getByText(matter.title)).toBeVisible();
    expect((await alpha.request.get(`${api}/${alphaOrg}/matters/${matter.id}`, {
      headers: alphaHeaders,
    })).status()).toBe(200);

    const bravoRequest = bravo.waitForRequest((request) => request.url().endsWith(api));
    await login(bravo, "bravo", bravoPassword);
    const bravoHeaders = { Authorization: (await (await bravoRequest).headerValue("authorization"))! };
    await expect(bravo.getByText("No matters are assigned", { exact: false })).toBeVisible();
    expect((await bravo.request.get(`${api}/${alphaOrg}/matters/${matter.id}`, { headers: bravoHeaders })).status()).toBe(404);
    expect((await bravo.request.get(`${api}/${bravoOrg}/matters/${bravoMatter}`, { headers: bravoHeaders })).status()).toBe(404);
    expect((await bravo.request.post(`${api}/${bravoOrg}/matters`, {
      headers: bravoHeaders, data: { title: "Synthetic matter" },
    })).status()).toBe(403);
    expect((await bravo.request.get(api)).status()).toBe(401);
    await alpha.getByRole("button", { name: "Sign out" }).click();
    await expect(alpha.getByRole("button", { name: "Sign in" })).toBeVisible();
    await expect(alpha.getByLabel("Organization")).toHaveCount(0);
    await alpha.getByRole("button", { name: "Sign in" }).click();
    await expect(alpha.locator("#username")).toBeVisible();
  } finally {
    await alpha.close();
    await bravo.close();
  }
});
