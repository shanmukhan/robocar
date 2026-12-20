import { RoverViewer } from './viewer.js';

const COMPARISON_ROWS = [
  {
    param: 'Overall Envelope (L × W × H)',
    cute: '164.0 × 137.0 × 73.95 mm (Chassis plate: 150 × 105 × 4 mm)',
    rugged: '360.0 × 322.0 × 190.0 mm (Aluminium rails: 330 × 242 × 24 mm)',
    diff: 'Rugged is 2.2× longer, 2.35× wider, and 2.57× taller for outdoor payload & LiDAR.',
  },
  {
    param: 'Wheelbase',
    cute: '104.0 mm (X = ±52.0 mm)',
    rugged: '230.0 mm (X = ±115.0 mm)',
    diff: '2.21× longer wheelbase improves pitch stability on slopes and uneven soil.',
  },
  {
    param: 'Track Width (Front / Rear)',
    cute: '123.0 mm / 123.0 mm (Y = ±61.5 mm)',
    rugged: '290.0 mm / 290.0 mm (Y = ±145.0 mm)',
    diff: '2.36× wider stance resists lateral roll on side slopes and rough grass.',
  },
  {
    param: 'Wheel Size & Coupling',
    cute: 'Ø45.0 mm (44.90 mm tread) × 14.0 mm; Ø3 mm shaft + M3 radial grub screw + 3× M3 axial bolts',
    rugged: 'Ø100.0 mm × 32.0 mm; Ø6 mm true D-shaft hub + M4 radial grub screw + 4× M4 axial bolts',
    diff: '2.22× tyre diameter & 2.29× width dramatically boost obstacle roll-over & dirt traction.',
  },
  {
    param: 'Ground Clearance',
    cute: '7.0 mm nominal (6.95 mm static; ~4.5 mm under M3 nuts)',
    rugged: '24.0 mm measured below aluminium side rails & front/rear bumpers',
    diff: '3.45× higher clearance enables traversal of small stones, soil ruts, and lawn grass.',
  },
  {
    param: 'Chassis & Structural Design',
    cute: 'Two-deck PETG sandwich: 4 mm base + 4× 34 mm spacers + 98 mm wide upper deck',
    rugged: 'Hybrid aluminium 24 × 24 mm ladder frame (2 rails + 2 crossmembers) + 60 mm pillars + 6 mm upper deck',
    diff: 'Metal ladder frame carries heavy batteries & shock loads without 3D-printed creep.',
  },
  {
    param: 'Motor Arrangement',
    cute: '4 × N20 geared DC motors in open-top PETG saddles with 2× transverse tie channels (no encoders baseline)',
    rugged: '4 × 37D-class 12 V AB-encoder gearmotors on 6 mm L-brackets (exact R=15.5 mm hex PCD, Ø14 pilot)',
    diff: 'Rugged adds closed-loop 8-channel quadrature odometry & high torque for grass/slopes.',
  },
  {
    param: 'Battery Compartment',
    cute: 'Lower tray: 62 × 32 mm clear, 28.6 mm height to deck (2S 7.4 V Li-ion/LiPo + USB-C 2S charger cradle)',
    rugged: 'Low-CoG central tray: 200 × 80 mm clear, 56.0 mm height to deck (4S 12.8 V LiFePO4 or 3S LiPo)',
    diff: 'Both keep battery mass centered & low; Rugged cavity supports ~8× energy capacity.',
  },
  {
    param: 'Electronics & Compute Mounting',
    cute: 'Single-MCU ESP32-S3 generic 58 × 32 mm tray + rear-right USB-C cradle + rear-left M3 driver bay',
    rugged: 'Dual-compute: Raspberry Pi 5 carrier (true 58 × 49 mm M2.5 risers, through-vent) + ESP32-S3 carrier + side bays',
    diff: 'Rugged separates real-time PID/safety (ESP32-S3) from ROS 2 / SLAM / vision (Pi 5).',
  },
  {
    param: 'Sensor Integration',
    cute: 'Forward upright camera mount + 3 × VL53L0X ToF front bar (apertures 2 mm above bumper)',
    rugged: '360° center LiDAR mast & top plate (Z=166 mm) + forward deck camera + front bumper 3 × ToF bar',
    diff: 'Rugged elevates 360° LiDAR clear of compute/camera for full indoor/outdoor SLAM.',
  },
  {
    param: 'Expandability & Serviceability',
    cute: 'Compact indoor footprint; remove 4-bolt deck for battery & motor service; optional encoder N20 upgrade',
    rugged: 'Modular top grid, removable side panels, optional 626-2RS bearing block, IMU/GPS/RTK/arm ready',
    diff: 'Rugged is architected for full ROS 2 Nav2 autonomy and multi-kg payload growth.',
  },
  {
    param: 'Manufacturing Complexity',
    cute: '13 support-friendly PETG print files (all fit on standard 220 × 220 mm print beds)',
    rugged: '17 parts: aluminium rails (330 mm) & motor brackets machined/drilled + PETG/ASA trays & brackets',
    diff: 'Cute prints rapidly on desktop FDM; Rugged combines metalworking with FDM modules.',
  },
];

function hydrateVehicleSection(section, vehicleData) {
  const vid = vehicleData.id;

  // Populate verified header chips
  const chipsEl = section.querySelector('[data-role="verified-chips"]');
  if (chipsEl) {
    chipsEl.innerHTML = `
      <span class="verified-chip"><strong>${vehicleData.extents_mm[0].toFixed(1)} × ${vehicleData.extents_mm[1].toFixed(1)} × ${vehicleData.extents_mm[2].toFixed(1)}</strong> mm</span>
      <span class="verified-chip"><strong>${vehicleData.validation.pairsChecked}</strong> pairs / <strong>${vehicleData.validation.failures}</strong> interferences</span>
      <span class="verified-chip"><strong>${vehicleData.validation.printableExports}</strong> manifold exports</span>
      <span class="verified-chip"><strong>${vehicleData.components.length}</strong> 3D parts</span>
    `;
  }

  // Populate technical specification table
  const specTbody = section.querySelector('[data-role="spec-tbody"]');
  if (specTbody) {
    specTbody.innerHTML = vehicleData.specs
      .map(([k, v]) => `<tr><th scope="row">${k}</th><td class="mono">${v}</td></tr>`)
      .join('');
  }

  // Populate dimension toggles
  const dimGrid = section.querySelector('[data-role="dim-toggles"]');
  dimGrid.innerHTML = vehicleData.dimensions
    .map(
      (d) => `
      <label class="dim-toggle" title="${d.label}: ${d.value}">
        <input type="checkbox" data-dim-id="${d.id}" ${d.defaultOn ? 'checked' : ''} />
        <span class="dt-name">${d.label}</span>
      </label>`
    )
    .join('');

  // Wire up Three.js viewer
  const elements = {
    stage: section.querySelector('[data-role="viewport-stage"]'),
    loadingOverlay: section.querySelector('[data-role="loading-overlay"]'),
    progressFill: section.querySelector('[data-role="progress-fill"]'),
    loadingText: section.querySelector('[data-role="loading-text"]'),
    errorOverlay: section.querySelector('[data-role="error-overlay"]'),
    errorMsg: section.querySelector('[data-role="error-msg"]'),
  };

  const partListEl = section.querySelector('[data-role="part-list"]');
  const inspectorEl = section.querySelector('[data-role="inspector-box"]');

  const renderInspector = (comp, entry) => {
    // Highlight row in list
    partListEl.querySelectorAll('.part-row').forEach((row) => {
      row.classList.toggle('selected', comp && row.dataset.partId === comp.id);
    });

    if (!comp) {
      inspectorEl.innerHTML = `<p class="inspector-empty">Click any 3D component on the rover or select a part below to inspect its exact CAD dimensions, volume, and visibility.</p>`;
      return;
    }

    const [ex, ey, ez] = comp.extents_mm;
    const volCm3 = (comp.volume_mm3 / 1000).toFixed(2);
    const visLabel = entry.userVisible ? 'Hide Part' : 'Show Part';
    const envNote = comp.isEnvelope
      ? `<p style="margin:0.45rem 0 0;font-size:0.74rem;color:#92400e;background:#fef3c7;padding:0.3rem 0.45rem;border-radius:5px;">Reference hardware clearance envelope from CAD source — not a printable mesh.</p>`
      : '';

    inspectorEl.innerHTML = `
      <div class="inspector-title">
        <span>${comp.name}</span>
        <button type="button" class="ctrl-btn" data-action="toggle-selected-vis">${visLabel}</button>
      </div>
      <div class="inspector-grid">
        <div class="insp-kv"><span>Dimensions (X×Y×Z)</span><strong>${ex.toFixed(1)} × ${ey.toFixed(1)} × ${ez.toFixed(1)} mm</strong></div>
        <div class="insp-kv"><span>CAD Volume</span><strong>${volCm3} cm³</strong></div>
        <div class="insp-kv"><span>SCAD Module</span><strong>${comp.module}()</strong></div>
        <div class="insp-kv"><span>Material / Class</span><strong>${comp.material}</strong></div>
      </div>
      ${envNote}
    `;

    inspectorEl.querySelector('[data-action="toggle-selected-vis"]').addEventListener('click', () => {
      viewer.setPartVisible(comp.id, !entry.userVisible);
      syncPartListVisibility();
      renderInspector(comp, entry);
    });
  };

  const syncPartListVisibility = () => {
    partListEl.querySelectorAll('.part-row').forEach((row) => {
      const entry = viewer.partMap.get(row.dataset.partId);
      if (!entry) return;
      row.classList.toggle('hidden-part', !entry.userVisible);
      const btn = row.querySelector('.part-vis-btn');
      if (btn) btn.textContent = entry.userVisible ? 'Hide' : 'Show';
    });
  };

  const viewer = new RoverViewer(vehicleData, elements, {
    onSelect: (comp, entry) => renderInspector(comp, entry),
    onLoaded: (entries) => {
      partListEl.innerHTML = entries
        .map(
          ({ id, comp }) => `
          <div class="part-row" data-part-id="${id}" tabindex="0" role="button">
            <span class="part-swatch" style="background:${comp.color}"></span>
            <span class="part-name" title="${comp.name} (${comp.extents_mm.map((v) => v.toFixed(1)).join('×')} mm)">${comp.name}</span>
            <button type="button" class="part-vis-btn" data-vis-id="${id}">Hide</button>
          </div>`
        )
        .join('');

      partListEl.addEventListener('click', (e) => {
        const visBtn = e.target.closest('.part-vis-btn');
        if (visBtn) {
          e.stopPropagation();
          const pid = visBtn.dataset.visId;
          const entry = viewer.partMap.get(pid);
          if (entry) {
            viewer.setPartVisible(pid, !entry.userVisible);
            syncPartListVisibility();
            if (viewer.selectedId === pid) renderInspector(entry.comp, entry);
          }
          return;
        }
        const row = e.target.closest('.part-row');
        if (row) viewer.selectPart(row.dataset.partId);
      });
    },
  });

  // Camera preset buttons
  section.querySelectorAll('[data-cam]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const preset = btn.dataset.cam;
      section.querySelectorAll('[data-cam]').forEach((b) => b.classList.remove('active'));
      if (preset !== 'reset') btn.classList.add('active');
      else section.querySelector('[data-cam="iso"]')?.classList.add('active');
      viewer.setCameraPreset(preset === 'reset' ? 'iso' : preset, true);
    });
  });

  // View mode buttons (Standard / Open / Exploded)
  const explodeBar = section.querySelector('[data-role="explode-bar"]');
  const explodeSlider = section.querySelector('[data-role="explode-slider"]');
  const explodePct = section.querySelector('[data-role="explode-pct"]');
  const explodeLabelsCheck = section.querySelector('[data-role="explode-labels"]');
  const openBar = section.querySelector('[data-role="open-bar"]');

  section.querySelectorAll('[data-mode]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const mode = btn.dataset.mode;
      section.querySelectorAll('[data-mode]').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      viewer.setMode(mode);

      explodeBar.classList.toggle('visible', mode === 'exploded');
      openBar.classList.toggle('visible', mode === 'open');
      if (mode === 'exploded') {
        const val = Math.round(viewer.explodeTarget * 100);
        explodeSlider.value = String(val);
        explodePct.textContent = `${val}%`;
      }
    });
  });

  explodeSlider.addEventListener('input', () => {
    const val = Number(explodeSlider.value);
    explodePct.textContent = `${val}%`;
    viewer.setExplodeFactor(val / 100);
  });

  explodeLabelsCheck.addEventListener('change', () => {
    viewer.setExplodeLabels(explodeLabelsCheck.checked);
  });

  // Open View style switcher (Remove Cover vs Ghost Shell)
  section.querySelectorAll('[data-open-style]').forEach((btn) => {
    btn.addEventListener('click', () => {
      section.querySelectorAll('[data-open-style]').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      viewer.setOpenStyle(btn.dataset.openStyle);
    });
  });

  // Dimension toggles
  dimGrid.addEventListener('change', (e) => {
    const input = e.target.closest('input[data-dim-id]');
    if (!input) return;
    viewer.setDimension(input.dataset.dimId, input.checked);
  });

  section.querySelector('[data-action="dims-all"]').addEventListener('click', () => {
    dimGrid.querySelectorAll('input[data-dim-id]').forEach((i) => (i.checked = true));
    viewer.setAllDimensions(true);
  });

  section.querySelector('[data-action="dims-none"]').addEventListener('click', () => {
    dimGrid.querySelectorAll('input[data-dim-id]').forEach((i) => (i.checked = false));
    viewer.setAllDimensions(false);
  });

  section.querySelector('[data-action="parts-show-all"]').addEventListener('click', () => {
    viewer.showAllParts();
    syncPartListVisibility();
    if (viewer.selectedId) {
      const entry = viewer.partMap.get(viewer.selectedId);
      if (entry) renderInspector(entry.comp, entry);
    }
  });

  window[`__viewer_${vid}`] = viewer;
}

function renderComparisonTable() {
  const tbody = document.getElementById('comparison-tbody');
  if (!tbody) return;
  tbody.innerHTML = COMPARISON_ROWS.map(
    (r) => `
      <tr>
        <th scope="row">${r.param}</th>
        <td>${r.cute}</td>
        <td>${r.rugged}</td>
        <td>${r.diff}</td>
      </tr>`
  ).join('');
}

async function boot() {
  renderComparisonTable();
  try {
    const res = await fetch('./data/vehicles.json');
    if (!res.ok) throw new Error(`HTTP ${res.status} loading data/vehicles.json`);
    const payload = await res.json();

    document.querySelectorAll('.vehicle-section[data-vehicle]').forEach((section) => {
      const vid = section.dataset.vehicle;
      if (payload.vehicles[vid]) {
        hydrateVehicleSection(section, payload.vehicles[vid]);
      }
    });
  } catch (err) {
    console.error('Failed to initialize showcase:', err);
    document.querySelectorAll('[data-role="loading-overlay"]').forEach((el) => el.classList.add('hidden'));
    document.querySelectorAll('[data-role="error-overlay"]').forEach((el) => {
      el.classList.remove('hidden');
      const msg = el.querySelector('[data-role="error-msg"]');
      if (msg) {
        msg.textContent = `Could not load vehicles.json (${err.message}). Start a local HTTP server from the repository root (python3 -m http.server 8000) and open http://localhost:8000/showcase/.`;
      }
    });
  }
}

boot();
