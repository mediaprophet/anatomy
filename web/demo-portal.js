// Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 · https://creativecommons.org/licenses/by-nc-nd/4.0/
const shared = [
  "heart",
  "lung_left",
  "lung_right",
  "eye_left",
  "eye_right",
  "brain",
  "spinal_cord",
  "liver",
  "stomach",
  "kidney_left",
  "kidney_right",
  "spleen",
  "pancreas",
  "trachea",
  "thyroid",
  "aorta",
  "bladder",
  "cranium",
  "spine",
  "pelvis",
  "femur_left",
  "femur_right",
  "humerus_left",
  "humerus_right",
  "pectoralis",
  "deltoid_left",
  "deltoid_right",
  "quadriceps_left",
  "quadriceps_right",
];
const bodies = {
  male: shared.concat(["prostate", "testis_left", "testis_right"]),
  female: shared.concat(["uterus", "ovary_left", "ovary_right"]),
  female_trimester_1: ["uterus", "fetus", "placenta"],
  female_trimester_2: ["uterus", "fetus", "placenta"],
  female_trimester_3: ["uterus", "fetus", "placenta"],
};
const ages = [
  { id: "reference", label: "Reference adult" },
  { id: "age8", label: "8 years", parts: ["heart"], body: "male" },
  {
    id: "age30_look60",
    label: "30 years, looks 60",
    parts: ["quadriceps_left"],
    body: "male",
  },
  {
    id: "age78_look55",
    label: "78 years, looks 55",
    parts: ["spine", "aorta", "quadriceps_left"],
    body: "male",
  },
  {
    id: "age78_look78",
    label: "78 years, looks 78",
    parts: ["quadriceps_left"],
    body: "male",
  },
];

const el = (id) => document.getElementById(id);
const planeSelect = el("section-plane"), slider = el("slice-position");
let mounted, sectionTimer, fieldMounted = false;
const lane = el("lane"),
  job = el("job"),
  tier = el("tier"),
  filter = el("filter");
const body = el("body"),
  part = el("part"),
  age = el("age"),
  status = el("status");
const params = new URLSearchParams(location.search);
const working = /\/working\/heart\//.test(location.pathname);
const project = location.pathname.includes("/project/file/");
const sourceLayout = new URL(import.meta.url).pathname.endsWith(
  "/web/demo-portal.js",
);
const site = new URL(sourceLayout ? "../" : "./", import.meta.url);
const config = document.documentElement.dataset;
const distribution = new URL("distribution/", site);
let jobs = [],
  portal = null,
  renderer = null,
  generation = 0,
  activeFetch,
  spinning = true,
  angle = 0.6,
  pitch = 0.3;
let requestedJob = params.get("job") || "CARD-HEART";
const option = (value, label) => new Option(label, value);
function populate(select, options, preferred) {
  select.replaceChildren(...options);
  if (options.some((item) => item.value === preferred))
    select.value = preferred;
}
function refreshLegacy() {
  const profile = ages.find((item) => item.id === age.value);
  const parts = profile?.parts || bodies[body.value];
  populate(
    part,
    parts.map((id) => option(id, id.replaceAll("_", " "))),
    part.value,
  );
  if (working) {
    const heart = part.value === "heart" && age.value === "reference";
    for (const item of lane.options)
      item.disabled = item.value !== "published" && !heart;
    if (!heart) lane.value = "published";
  }
}
function legacyFile() {
  if (working && lane.value !== "published")
    return new URL(
      lane.value === "working-master"
        ? "master/heart-exterior.10d"
        : "heart.10d",
      location.href,
    );
  const profile = ages.find((item) => item.id === age.value);
  const member =
    "members/authored/" +
    (profile?.parts ? profile.body + "/" + age.value : body.value) +
    "/" +
    part.value +
    ".10d";
  return new URL(
    member,
    working && project
      ? new URL("/project/file/delivered/", location.origin)
      : distribution,
  );
}
function refreshJobs() {
  const query = filter.value.trim().toLowerCase();
  const matches = jobs.filter((row) =>
    (row.job + " " + row.assetId + " " + row.scope)
      .toLowerCase()
      .includes(query),
  );
  populate(
    job,
    matches.map((row) => option(row.job, row.job)),
    requestedJob,
  );
  el("count").textContent = "(" + matches.length + " of " + jobs.length + ")";
}
function syncRoute(id) {
  if (working) return;
  const url = new URL(location.href);
  for (const key of ["job", "tier", "part", "body", "age"])
    url.searchParams.delete(key);
  url.searchParams.set("lane", lane.value);
  if (lane.value === "medical-atlas") {
    if (id) url.searchParams.set("job", id);
    if (id && tier.value === "regional")
      url.searchParams.set("tier", "regional");
  } else {
    for (const select of [body, age, part])
      url.searchParams.set(select.id, select.value);
  }
  history.replaceState(null, "", url);
}
function preview(url, label, message) {
  document.body.classList.add("degraded-2d");
  if (el("spin")) el("spin").hidden = true;
  const figure = el("degraded"),
    img = el("degraded-preview");
  if (figure) figure.hidden = !url;
  if (img) {
    img.onerror = () => {
      if (img.getAttribute("src") === String(url)) {
        figure.hidden = true;
        status.textContent = message + " · Preview unavailable";
      }
    };
    if (url) {
      img.alt = label;
      img.src = url;
    } else img.removeAttribute("src");
  }
  status.textContent = message;
}
async function bytes(url, signal, optional = false) {
  const result = await fetch(url, { signal });
  if (optional && (result.status === 404 || result.status === 410)) return null;
  if (!result.ok)
    throw Error(
      "HTTP " +
        result.status +
        " retrieving " +
        new URL(url).pathname.split("/").pop(),
    );
  return new Uint8Array(await result.arrayBuffer());
}
async function verifiedBytes(url, signal, digest, label, optional = false) {
  const data = await bytes(url, signal, optional);
  if (data && digest) {
    const hash = new Uint8Array(await crypto.subtle.digest("SHA-256", data));
    const actual = Array.from(hash, (b) => b.toString(16).padStart(2, "0")).join("");
    if (actual !== digest) throw Error(label + " SHA-256 mismatch");
  }
  return data;
}
function resetSections() {
  clearTimeout(sectionTimer);
  mounted = null;
  if (!planeSelect) return;
  planeSelect.value = "off";
  slider.value = "50";
  slider.disabled = true;
  el("slice-distance").value = "";
  el("sections").disabled = true;
}
function orbitCamera() {
  portal.set_camera?.(angle, pitch, 3.5);
  // Neutral upper-left key in camera space keeps posterior structures visible while orbiting.
  // Tissue colours come from the physical field sampled by QualiaPortal.
  const right = -0.38, up = 0.58, towardEye = 0.72;
  const forward = towardEye * Math.cos(pitch) - up * Math.sin(pitch);
  portal.set_lighting?.(
    right * Math.cos(angle) + forward * Math.sin(angle),
    up * Math.cos(pitch) + towardEye * Math.sin(pitch),
    forward * Math.cos(angle) - right * Math.sin(angle),
    1.15, 0.32,
  );
}
function applySection() {
  if (!mounted || !planeSelect) return;
  const plane = mounted.planes?.[planeSelect.value];
  slider.disabled = !plane;
  try {
    if (!plane) {
      portal.load_10d(mounted.data, mounted.authoredExterior);
      el("slice-distance").value = "";
      status.textContent = mounted.label;
      return;
    }
    const [lo, hi] = plane.rangeM;
    const position = lo + (hi - lo) * Number(slider.value) / 100;
    const equation = Float64Array.of(...plane.normal, -position);
    let receipt, fieldFallback = false;
    if (mounted.authoredSection) {
      try {
        receipt = portal.set_section_plane(mounted.data, equation, 0, true);
      } catch {
        fieldFallback = true;
      }
    }
    if (!receipt) receipt = portal.set_section_plane(mounted.data, equation, 0);
    el("slice-distance").value = (position * 1000).toFixed(1) + " mm";
    status.textContent = mounted.label + (fieldFallback ? " · Signed-field section" : "") +
      " · " + receipt.cut_wall_triangles + " cut-wall triangles";
  } catch {
    planeSelect.value = "off";
    slider.disabled = true;
    el("slice-distance").value = "";
    try {
      portal.load_10d(mounted.data, mounted.authoredExterior);
      status.textContent = mounted.label + " · This section could not be rendered.";
    } catch {
      preview(mounted.png, mounted.title, "2D preview · Could not restore the 3D view after this cut.");
      resetSections();
    }
  }
}
if (planeSelect) {
  planeSelect.onchange = () => {
    clearTimeout(sectionTimer);
    const plane = mounted?.planes?.[planeSelect.value];
    if (plane) {
      const [x, y, z] = plane.normal;
      angle = Math.atan2(x, z);
      pitch = Math.atan2(y, Math.hypot(x, z));
      spinning = false;
      el("spin").textContent = "Rotate";
      orbitCamera();
    }
    applySection();
  };
  slider.oninput = () => {
    clearTimeout(sectionTimer);
    sectionTimer = setTimeout(applySection, 100);
  };
}
async function display() {
  const ticket = ++generation;
  resetSections();
  activeFetch?.abort();
  activeFetch = new AbortController();
  const signal = activeFetch.signal,
    medical = lane.value === "medical-atlas";
  let mesh, png, digest, title, optical, planes, authoredExterior = false, authoredSection = false;
  if (job) {
    el("atlas-filters").hidden = !medical;
    el("legacy-filters").hidden = medical;
    el("metadata").hidden = !medical || !job.value;
  }
  if (medical) {
    const row = jobs.find((row) => row.job === job.value);
    tier.disabled = !row?.verifiedRegionalComponents.length;
    if (tier.disabled) tier.value = "primary";
    syncRoute(row?.job);
    if (!row) {
      preview(null, "", "No jobs match this filter.");
      return;
    }
    const item =
      tier.value === "regional" ? row.verifiedRegionalComponents[0] : row;
    el("iri").textContent = item.assetId;
    digest = el("digest").textContent = item.files.leaf.sha256;
    el("scope").textContent = item.scope;
    if (el("visual-assessment")) {
      el("visual-label").hidden = el("visual-assessment").hidden = !item.visualFinding;
      el("visual-assessment").textContent = item.visualFinding || "";
    }
    el("open-scope").textContent = item.openScope;
    mesh = new URL(item.files.leaf.path, site);
    optical = item.files.opticalField;
    authoredExterior = item.exteriorRepresentation === "authored-smooth-mesh";
    authoredSection = authoredExterior && item.sectionRepresentation === "authored-tissue-signed-cap";
    if (item.sectionFrame) {
      planes = { ...item.sectionFrame.planes };
      const bounds = item.sectionFrame.boundsM;
      if (Object.keys(planes).length < 3 && bounds) {
        for (let axis = 0; axis < 3; axis++) {
          const normal = [0, 0, 0];
          normal[axis] = 1;
          planes["xyz"[axis]] = { normal, rangeM: [bounds.min[axis], bounds.max[axis]] };
        }
      }
    }
    for (const [id, ref] of [["emf-link", optical], ["registration-link", item.files.appearanceRegistration]]) {
      const link = el(id);
      if (link) {
        link.hidden = !ref;
        if (ref) link.href = new URL(ref.path, site);
        else link.removeAttribute("href");
      }
    }
    el("leaf-link").href = mesh;
    el("bundle-link").href = new URL(item.files.bundle.path, site);
    el("bundle-link").hidden = config.bundleDelivery === "offline";
    for (const [id, role] of [["field-link", "field"], ["element-link", "elementVault"], ["structure-link", "structureVault"]]) {
      el(id).href = new URL(item.files[role].path, site);
    }
    png = new URL(item.previews.threeQuarter.path, site);
    title = row.job + " · " + tier.selectedOptions[0].textContent;
  } else {
    mesh = legacyFile();
    png = new URL(mesh.href.replace(/\.10d$/, ".png"));
    title = part.value;
    syncRoute();
  }
  preview(png, title, portal ? "Loading " + title : "2D preview · " + title);
  if (!portal) return;
  try {
    if (fieldMounted) {
      portal.clear_emf();
      fieldMounted = false;
    }
    const fieldURL = optical ? new URL(optical.path, site) : new URL(mesh.href.replace(/\.10d$/, ".emf"));
    const [data, emf] = await Promise.all([
      verifiedBytes(mesh, signal, digest, "Leaf"),
      verifiedBytes(fieldURL, signal, optical?.sha256, "Optical field", !optical),
    ]);
    if (ticket !== generation) return;
    const receipt = portal.load_10d(data, authoredExterior);
    if (emf) {
      fieldMounted = true;
      portal.load_emf(emf);
    }
    orbitCamera();
    document.body.classList.remove("degraded-2d");
    if (el("degraded")) el("degraded").hidden = true;
    el("spin").hidden = false;
    status.textContent =
      title +
      " · " +
      renderer +
      " · " +
      (receipt?.triangle_count ?? receipt?.total_triangles ?? "unknown") +
      " triangles";
    if (emf) status.textContent += " · Optical EMF loaded";
    mounted = { data, authoredExterior, authoredSection, planes, png, title, label: status.textContent };
    if (planeSelect && planes && portal.set_section_plane) {
      for (const choice of planeSelect.options) {
        choice.disabled = choice.value !== "off" && !planes[choice.value];
        choice.hidden = choice.disabled;
      }
      el("sections").disabled = !Object.keys(planes).length;
    }
  } catch (error) {
    if (ticket === generation)
      preview(png, title, "2D preview · " + (error.message || String(error)));
  }
}
async function initPortal() {
  // The Pages build supplies a pinned local runtime. The docs import uses its host's runtime.
  const local = location.pathname.includes("/playground/anatomy-studio/")
    ? "../../js/qualia-shell.js"
    : "../qualiaDB/docs/js/qualia-shell.js";
  const candidates = config.portalShell
    ? [config.portalShell]
    : ["web/qualia-runtime/js/qualia-shell.js", local];
  let shell;
  for (const path of candidates) {
    try {
      shell = await import(new URL(path, site).href);
      break;
    } catch (error) {
      if (path === candidates.at(-1)) throw error;
    }
  }
  const { loadQualiaPortal, startPortalLoop } = shell;
  let canvas = el("view");
  const loaded = await loadQualiaPortal(canvas, { allowWebGl2: true });
  renderer = loaded.renderer;
  if (!loaded.portal || !["webgpu", "webgl2"].includes(renderer)) {
    renderer = "preview";
    await display();
    return;
  }
  portal = loaded.portal;
  function bindCanvas(next) {
    next.id = "view";
    let drag;
    next.onpointerdown = (e) => {
      drag = [e.clientX, e.clientY, angle, pitch];
      spinning = false;
      el("spin").textContent = "Rotate";
      next.setPointerCapture(e.pointerId);
    };
    next.onpointerup = next.onpointercancel = () => {
      drag = null;
    };
    next.onpointermove = (e) => {
      if (drag) {
        angle = drag[2] + (e.clientX - drag[0]) * 0.01;
        pitch = drag[3] + (e.clientY - drag[1]) * 0.01;
        orbitCamera();
      }
    };
  }
  canvas = loaded.canvas || canvas;
  bindCanvas(canvas);
  startPortalLoop(
    canvas,
    () => {
      if (spinning) {
        angle += 0.008;
        orbitCamera();
      }
    },
    bindCanvas,
  );
  await display();
}
async function boot() {
  populate(
    body,
    Object.keys(bodies).map((id) => option(id, id.replaceAll("_", " "))),
    params.get("body"),
  );
  populate(
    age,
    ages.map((item) => option(item.id, item.label)),
    params.get("age") || "reference",
  );
  if ([...lane.options].some((item) => item.value === params.get("lane")))
    lane.value = params.get("lane");
  refreshLegacy();
  if ([...part.options].some((item) => item.value === params.get("part")))
    part.value = params.get("part");
  async function switchLane() {
    if (lane.value === "medical-atlas" && !jobs.length) {
      const response = await fetch(
        config.atlasInventory
          ? new URL(config.atlasInventory, site)
          : new URL("medical-atlas/distribution-active-release.json", distribution),
      );
      if (!response.ok) throw Error("Could not load the Medical Atlas inventory");
      jobs = (await response.json()).jobs;
      refreshJobs();
    }
    await display();
  }
  const fail = (error) => {
    status.textContent = error.message;
  };
  lane.onchange = () => switchLane().catch(fail);
  for (const select of [age, body])
    select.onchange = () => {
      refreshLegacy();
      display().catch(fail);
    };
  part.onchange = () => display().catch(fail);
  if (job) {
    filter.oninput = () => {
      refreshJobs();
      display().catch(fail);
    };
    job.onchange = () => {
      requestedJob = job.value;
      tier.value = "primary";
      display().catch(fail);
    };
    tier.onchange = () => display().catch(fail);
    if (params.get("tier") === "regional") tier.value = "regional";
  }
  el("spin").onclick = () => {
    spinning = !spinning;
    el("spin").textContent = spinning ? "Pause rotation" : "Rotate";
  };
  await switchLane();
  await initPortal().catch((error) =>
    console.info("QualiaPortal unavailable", error.message),
  );
}
boot().catch((error) => {
  status.textContent = error.message;
});
