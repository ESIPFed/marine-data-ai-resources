/* Static browser UI. catalog.json is the same source used by the Markdown generator. */
"use strict";

const statusLabels = {
  needed: "Profile needed",
  "scope-needed": "Scope needed",
  "pilot-completed": "Skill pilot completed",
  draft: "Draft",
  "community-contributed": "Community-contributed",
  "facility-reviewed": "Facility-reviewed",
  "cluster-tested": "Cluster-tested",
};
const kindLabels = {facility: "Data facility", discovery: "Catalog / discovery"};
const byId = (id) => document.getElementById(id);
let resources = [];
let profileBase = "";
let view = "table";

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function link(label, url) {
  const anchor = element("a", label);
  const parsed = new URL(url, window.location.href);
  if (!["https:", "http:"].includes(parsed.protocol)) throw new Error("Unsupported link protocol");
  anchor.href = parsed.href;
  return anchor;
}

function officialLinks(resource) {
  const node = element("div", undefined, "official-links");
  for (const entry of resource.links) node.append(link(entry.label, entry.url));
  return node;
}

function profileStatus(resource) {
  const node = element("div");
  const badge = element("span", statusLabels[resource.profile_status], "badge");
  badge.dataset.status = resource.profile_status;
  node.append(badge);
  if (resource.status_note) node.append(element("p", resource.status_note, "status-note"));
  if (resource.profile_path) {
    const anchor = link("Read profile ↗", profileBase + resource.profile_path.split("/").map(encodeURIComponent).join("/"));
    anchor.className = "profile-link";
    node.append(anchor);
  }
  return node;
}

function renderTable(matches) {
  const fragment = document.createDocumentFragment();
  for (const resource of matches) {
    const row = element("tr");
    row.id = "resource-" + resource.id;
    const name = element("td");
    name.append(element("p", resource.name, "resource-name"), element("span", kindLabels[resource.kind], "resource-kind"));
    const description = element("td", resource.description);
    const official = element("td");
    official.append(officialLinks(resource));
    const status = element("td");
    status.append(profileStatus(resource));
    row.append(name, description, official, status);
    fragment.append(row);
  }
  byId("table-body").replaceChildren(fragment);
}

function renderCards(matches) {
  const fragment = document.createDocumentFragment();
  for (const resource of matches) {
    const card = element("article", undefined, "card");
    card.append(element("span", kindLabels[resource.kind], "resource-kind"));
    card.append(element("h3", resource.name), element("p", resource.description, "card-description"), officialLinks(resource));
    const status = profileStatus(resource);
    status.className = "card-status";
    card.append(status);
    fragment.append(card);
  }
  byId("cards").replaceChildren(fragment);
}

function render() {
  const query = byId("search").value.trim().toLocaleLowerCase();
  const terms = query.split(/\s+/).filter(Boolean);
  const kind = byId("kind").value;
  const status = byId("status").value;
  const matches = resources.filter((r) => {
    const text = [r.id, r.name, r.description, r.status_note, statusLabels[r.profile_status], ...r.links.flatMap((l) => [l.label, l.url])].join(" ").toLocaleLowerCase();
    return (!kind || kind === r.kind) && (!status || status === r.profile_status) && terms.every((term) => text.includes(term));
  }).sort((a, b) => a.name.localeCompare(b.name));
  byId("results-count").textContent = `${matches.length} of ${resources.length} resources · A–Z`;
  byId("empty").hidden = matches.length !== 0;
  byId("table-container").hidden = view !== "table" || !matches.length;
  byId("cards").hidden = view !== "cards" || !matches.length;
  byId("table-view").setAttribute("aria-pressed", String(view === "table"));
  byId("card-view").setAttribute("aria-pressed", String(view === "cards"));
  if (view === "table") { renderTable(matches); byId("cards").replaceChildren(); }
  else { renderCards(matches); byId("table-body").replaceChildren(); }
  const params = new URLSearchParams();
  if (query) params.set("q", byId("search").value.trim());
  if (kind) params.set("kind", kind);
  if (status) params.set("status", status);
  if (view === "cards") params.set("view", view);
  history.replaceState(null, "", window.location.pathname + (params.size ? "?" + params : ""));
}

function restoreFilters() {
  const params = new URLSearchParams(window.location.search);
  byId("search").value = params.get("q") || "";
  byId("kind").value = params.get("kind") || "";
  byId("status").value = params.get("status") || "";
  view = params.get("view") === "cards" ? "cards" : "table";
}

async function load() {
  try {
    const responses = await Promise.all([fetch("catalog.json"), fetch("config.json")]);
    if (responses.some((r) => !r.ok)) throw new Error("Catalog files could not be loaded");
    const [catalog, config] = await Promise.all(responses.map((r) => r.json()));
    if (catalog.schema_version !== 1 || !Array.isArray(catalog.resources)) throw new Error("Unsupported catalog format");
    resources = catalog.resources;
    profileBase = config.profileBase;
    const facilities = resources.filter((r) => r.kind === "facility").length;
    const profiles = resources.filter((r) => r.profile_path).length;
    byId("summary").textContent = `${facilities} facilities · ${resources.length - facilities} discovery resources · ${profiles} ${profiles === 1 ? "profile" : "profiles"}`;
    for (const [code, label] of Object.entries(statusLabels)) {
      if (resources.some((r) => r.profile_status === code)) {
        const option = element("option", label);
        option.value = code;
        byId("status").append(option);
      }
    }
    restoreFilters();
    render();
  } catch (error) {
    byId("error").hidden = false;
    byId("error").textContent = "The catalog could not load. Reload the page or use the GitHub catalog linked below.";
    byId("error").append(document.createTextNode(" "), link("Browse the Markdown catalog", "https://github.com/ESIPFed/marine-data-ai-resources/blob/main/data-facilities/README.md"));
    byId("summary").textContent = "Catalog unavailable";
    byId("results-count").textContent = "Resources not loaded";
    console.error(error);
  }
}

byId("filters").addEventListener("submit", (event) => event.preventDefault());
byId("search").addEventListener("input", render);
byId("kind").addEventListener("change", render);
byId("status").addEventListener("change", render);
for (const next of ["table", "cards"]) {
  byId(next === "table" ? "table-view" : "card-view").addEventListener("click", () => { view = next; render(); });
}
byId("clear").addEventListener("click", () => {
  byId("filters").reset();
  render();
  byId("search").focus();
});
load();
