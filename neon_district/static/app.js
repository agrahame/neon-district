const state = {
  runId: null,
};

const seedInput = document.getElementById("seed");
const startButton = document.getElementById("start-run");
const advanceButton = document.getElementById("advance-day");
const runMeta = document.getElementById("run-meta");
const resourcesEl = document.getElementById("resources");
const factionsEl = document.getElementById("factions");
const zonesEl = document.getElementById("zones");
const eventLogEl = document.getElementById("event-log");
const summariesEl = document.getElementById("summaries");

startButton.addEventListener("click", async () => {
  const seed = Number.parseInt(seedInput.value || "1337", 10);
  const response = await fetch("/api/runs/start", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ seed }),
  });
  const world = await response.json();
  state.runId = world.run_id;
  advanceButton.disabled = false;
  render(world);
});

advanceButton.addEventListener("click", async () => {
  if (!state.runId) return;
  const response = await fetch(`/api/runs/${state.runId}/advance`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: "{}",
  });
  const world = await response.json();
  render(world);
});

function render(world) {
  runMeta.textContent = `Run ${world.run_id.slice(0, 8)} | seed ${world.seed} | day ${world.day}`;

  resourcesEl.innerHTML = Object.entries(world.resources)
    .map(([name, value]) => `<div class="tile"><strong>${titleize(name)}</strong><span>${value}</span></div>`)
    .join("");

  factionsEl.innerHTML = world.factions
    .map(
      (faction) => `
        <div class="tile">
          <strong>${faction.name}</strong>
          <div>Influence: ${faction.influence}</div>
          <div>Support: ${faction.support}</div>
        </div>
      `,
    )
    .join("");

  zonesEl.innerHTML = world.zones
    .map(
      (zone) => `
        <div class="tile">
          <strong>${zone.name}</strong>
          <div>Population: ${zone.population}</div>
          <div>Unrest: ${zone.unrest}</div>
          <div>Scarcity: ${zone.scarcity}</div>
          <div>Surveillance: ${zone.surveillance}</div>
        </div>
      `,
    )
    .join("");

  summariesEl.innerHTML = world.daily_summaries
    .slice()
    .reverse()
    .map((summary) => `<li>${summary}</li>`)
    .join("");

  eventLogEl.innerHTML = world.event_log
    .slice()
    .reverse()
    .map(
      (event) => `
        <li>
          <span class="event-day">Day ${event.day}</span>
          <span>${event.message}</span>
        </li>
      `,
    )
    .join("");
}

function titleize(value) {
  return value.replaceAll("_", " ").replace(/\b\w/g, (match) => match.toUpperCase());
}

