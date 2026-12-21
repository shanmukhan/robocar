import * as THREE from 'three';
import { OrbitControls } from './vendor/OrbitControls.js';
import { STLLoader } from './vendor/STLLoader.js';
import { CSS2DRenderer, CSS2DObject } from './vendor/CSS2DRenderer.js';
import { buildDimensionGroup, setDimensionVisible } from './dimensions.js';

/**
 * Interactive Three.js Engineering CAD Viewer (native Z-up CAD coordinates).
 * Supports Orbit/Zoom/Pan, 7 camera views + reset, Standard/Open/Exploded modes,
 * CAD-derived dimension overlays, and raycasted per-component inspection.
 */
export class RoverViewer {
  constructor(vehicleData, elements, callbacks = {}) {
    this.data = vehicleData;
    this.el = elements;
    this.callbacks = callbacks;

    this.mode = 'standard'; // 'standard' | 'open' | 'battery' | 'exploded'
    this.openStyle = 'hide'; // 'hide' | 'ghost'
    this.explodeTarget = 0;
    this.explodeCurrent = 0;
    this.batteryTarget = 0;
    this.batteryCurrent = 0;
    this.showExplodeLabels = true;
    this.selectedId = null;

    this.partEntries = [];
    this.partMap = new Map();
    this.dimGroups = new Map();
    this.dimVisibility = new Map();

    // Camera transition state
    this.camAnim = null;
    this.lastFrameTime = performance.now();
    this.isInViewport = true;
    this.pointerDownPos = new THREE.Vector2();

    // Center & scale metrics derived directly from CAD bounding box
    const [bmin, bmax] = vehicleData.bounds_mm;
    this.center = new THREE.Vector3(
      (bmin[0] + bmax[0]) / 2,
      (bmin[1] + bmax[1]) / 2,
      (bmin[2] + bmax[2]) / 2
    );
    this.extents = new THREE.Vector3(
      bmax[0] - bmin[0],
      bmax[1] - bmin[1],
      bmax[2] - bmin[2]
    );
    this.radius = this.extents.length() * 0.5;
    this.scaleFactor = Math.max(0.65, this.radius / 180);

    this.initScene();
    this.initDimensions();
    this.bindEvents();
    this.loadParts();
    this.animate();
  }

  initScene() {
    const stage = this.el.stage;
    const width = stage.clientWidth || 720;
    const height = stage.clientHeight || 500;

    this.scene = new THREE.Scene();

    // Native CAD Z-up coordinate system (Front = -X, Right = +Y, Up = +Z)
    this.camera = new THREE.PerspectiveCamera(34, width / height, 1, 5000);
    this.camera.up.set(0, 0, 1);

    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    this.renderer.setSize(width, height);
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.08;
    stage.appendChild(this.renderer.domElement);

    // Crisp CSS2D overlay for dimension badges & exploded callouts
    this.labelRenderer = new CSS2DRenderer();
    this.labelRenderer.setSize(width, height);
    this.labelRenderer.domElement.className = 'label-layer';
    stage.appendChild(this.labelRenderer.domElement);

    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enableDamping = true;
    this.controls.dampingFactor = 0.08;
    this.controls.enablePan = true;
    this.controls.screenSpacePanning = true;
    this.controls.minDistance = this.radius * 0.55;
    this.controls.maxDistance = this.radius * 6.5;

    // Studio three-point + hemisphere lighting
    const hemi = new THREE.HemisphereLight(0xffffff, 0xcbd5e1, 0.95);
    hemi.position.set(0, 0, 500);
    this.scene.add(hemi);

    const key = new THREE.DirectionalLight(0xffffff, 1.35);
    key.position.set(-this.radius * 1.9, -this.radius * 1.6, this.radius * 2.5);
    key.castShadow = true;
    key.shadow.mapSize.set(2048, 2048);
    const sBound = this.radius * 1.45;
    key.shadow.camera.left = -sBound;
    key.shadow.camera.right = sBound;
    key.shadow.camera.top = sBound;
    key.shadow.camera.bottom = -sBound;
    key.shadow.camera.near = 20;
    key.shadow.camera.far = this.radius * 7;
    key.shadow.bias = -0.0004;
    this.scene.add(key);

    const fill = new THREE.DirectionalLight(0xdbeafe, 0.55);
    fill.position.set(this.radius * 2.0, this.radius * 1.5, this.radius * 1.1);
    this.scene.add(fill);

    const rim = new THREE.DirectionalLight(0xfef3c7, 0.35);
    rim.position.set(this.radius * 1.4, -this.radius * 1.8, this.radius * 0.5);
    this.scene.add(rim);

    // Calibrated ground plane & engineering grid sitting at exact CAD groundZ
    const groundZ = this.data.groundZ;
    const gridSpan = this.data.id === 'cute' ? 300 : 600;
    const gridDivs = this.data.id === 'cute' ? 30 : 30;
    const grid = new THREE.GridHelper(gridSpan, gridDivs, 0x94a3b8, 0xcbd5e1);
    grid.rotation.x = Math.PI / 2; // rotate XZ GridHelper into XY plane for Z-up
    grid.position.set(0, 0, groundZ - 0.05);
    grid.material.transparent = true;
    grid.material.opacity = 0.45;
    this.scene.add(grid);

    const shadowPlane = new THREE.Mesh(
      new THREE.PlaneGeometry(gridSpan * 1.4, gridSpan * 1.4),
      new THREE.ShadowMaterial({ opacity: 0.16 })
    );
    shadowPlane.position.set(0, 0, groundZ - 0.02);
    shadowPlane.receiveShadow = true;
    this.scene.add(shadowPlane);

    // Subtle CAD front indicator arrow on ground (-X = FRONT)
    const frontX = this.data.bounds_mm[0][0] - (this.data.id === 'cute' ? 14 : 26);
    const arrowShape = new THREE.ConeGeometry(4.2 * this.scaleFactor, 11 * this.scaleFactor, 12);
    const arrowMesh = new THREE.Mesh(arrowShape, new THREE.MeshBasicMaterial({ color: 0x64748b }));
    arrowMesh.rotation.z = Math.PI / 2; // point toward -X
    arrowMesh.position.set(frontX, 0, groundZ + 0.5);
    this.scene.add(arrowMesh);

    this.partsRoot = new THREE.Group();
    this.partsRoot.name = 'vehicle_assembly';
    this.scene.add(this.partsRoot);

    this.dimsRoot = new THREE.Group();
    this.dimsRoot.name = 'cad_dimensions';
    this.scene.add(this.dimsRoot);

    this.raycaster = new THREE.Raycaster();
    this.setCameraPreset('iso', false);

    // Responsive canvas resize observer + pause offscreen WebGL rendering for performance
    this.resizeObserver = new ResizeObserver(() => this.handleResize());
    this.resizeObserver.observe(stage);
    this.intersectionObserver = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) this.isInViewport = entry.isIntersecting;
      },
      { rootMargin: '120px' }
    );
    this.intersectionObserver.observe(stage);
  }

  initDimensions() {
    for (const dim of this.data.dimensions) {
      const grp = buildDimensionGroup(dim, this.scaleFactor);
      const on = Boolean(dim.defaultOn);
      this.dimVisibility.set(dim.id, on);
      setDimensionVisible(grp, on);
      this.dimGroups.set(dim.id, grp);
      this.dimsRoot.add(grp);
    }
  }

  async loadParts() {
    const loader = new STLLoader();
    const total = this.data.components.length;
    let loaded = 0;

    try {
      const seenCalloutModules = new Set();
      const sortedComps = [...this.data.components].sort((a, b) => a.index - b.index);
      const calloutSet = new Set();
      for (const comp of sortedComps) {
        if (!seenCalloutModules.has(comp.module)) {
          seenCalloutModules.add(comp.module);
          calloutSet.add(comp.id);
        }
      }

      const promises = this.data.components.map((comp) =>
        new Promise((resolve, reject) => {
          loader.load(
            comp.modelPath,
            (geometry) => {
              geometry.computeVertexNormals();
              const baseOpacity = typeof comp.opacity === 'number' ? comp.opacity : 1.0;
              const baseMat = new THREE.MeshStandardMaterial({
                color: new THREE.Color(comp.color),
                roughness: comp.roughness,
                metalness: comp.metalness,
                transparent: baseOpacity < 1.0,
                opacity: baseOpacity,
              });
              const mesh = new THREE.Mesh(geometry, baseMat);
              mesh.castShadow = true;
              mesh.receiveShadow = true;
              mesh.name = comp.name;
              mesh.userData = { partId: comp.id, comp };

              // Single crisp exploded callout per unique module type (hidden outside Exploded View!)
              let calloutObj = null;
              let calloutEl = null;
              if (calloutSet.has(comp.id)) {
                calloutEl = document.createElement('div');
                calloutEl.className = 'part-callout';
                calloutEl.textContent = comp.name
                  .replace(/\s*\((Front-Left|Rear-Left|Front-Right|Rear-Right|FL|RL|FR|RR|Left|Right|Front|Rear)\)/g, '');
                calloutObj = new CSS2DObject(calloutEl);
                calloutObj.position.set(...comp.center_mm);
                calloutObj.visible = false;
                mesh.add(calloutObj);
              }

              this.partsRoot.add(mesh);

              const entry = {
                id: comp.id,
                comp,
                mesh,
                baseColor: new THREE.Color(comp.color),
                baseOpacity,
                explodeVec: new THREE.Vector3(...comp.explode),
                batteryLiftVec: new THREE.Vector3(...(comp.batteryLift || [0, 0, 0])),
                userVisible: true,
                calloutObj,
                calloutEl,
              };
              this.partEntries.push(entry);
              this.partMap.set(comp.id, entry);

              loaded += 1;
              this.updateLoading(loaded, total);
              resolve(entry);
            },
            undefined,
            (err) => reject(new Error(`Failed to load ${comp.modelPath}: ${err?.message || err}`))
          );
        })
      );

      await Promise.all(promises);
      this.partEntries.sort((a, b) => a.comp.index - b.comp.index);
      if (this.el.loadingOverlay) this.el.loadingOverlay.classList.add('hidden');
      this.applyVisualState();
      if (this.callbacks.onLoaded) this.callbacks.onLoaded(this.partEntries);
    } catch (error) {
      if (this.el.loadingOverlay) this.el.loadingOverlay.classList.add('hidden');
      if (this.el.errorOverlay) {
        this.el.errorOverlay.classList.remove('hidden');
        this.el.errorMsg.textContent =
          `${error.message}. Make sure you serve the repository over HTTP (e.g. python3 -m http.server) rather than file://.`;
      }
      console.error(error);
    }
  }

  updateLoading(done, total) {
    const pct = Math.round((done / total) * 100);
    if (this.el.progressFill) this.el.progressFill.style.width = `${pct}%`;
    if (this.el.loadingText) this.el.loadingText.textContent = `Loading CAD components (${done}/${total})…`;
  }

  bindEvents() {
    const dom = this.renderer.domElement;
    dom.addEventListener('pointerdown', (e) => {
      this.pointerDownPos.set(e.clientX, e.clientY);
      this.camAnim = null; // user takes manual control
    });

    dom.addEventListener('pointerup', (e) => {
      if (e.button !== 0) return;
      const dist = Math.hypot(e.clientX - this.pointerDownPos.x, e.clientY - this.pointerDownPos.y);
      if (dist > 5) return; // drag orbit, not click
      this.pickPartAt(e);
    });
  }

  pickPartAt(event) {
    const rect = this.renderer.domElement.getBoundingClientRect();
    const ndc = new THREE.Vector2(
      ((event.clientX - rect.left) / rect.width) * 2 - 1,
      -((event.clientY - rect.top) / rect.height) * 2 + 1
    );
    this.raycaster.setFromCamera(ndc, this.camera);
    const visibleMeshes = this.partEntries.filter((e) => e.mesh.visible).map((e) => e.mesh);
    const hits = this.raycaster.intersectObjects(visibleMeshes, false);
    if (hits.length > 0) {
      this.selectPart(hits[0].object.userData.partId);
    } else {
      this.selectPart(null);
    }
  }

  selectPart(partId) {
    this.selectedId = partId;
    this.applyVisualState();
    const entry = partId ? this.partMap.get(partId) : null;
    if (this.callbacks.onSelect) this.callbacks.onSelect(entry ? entry.comp : null, entry);
  }

  setPartVisible(partId, visible) {
    const entry = this.partMap.get(partId);
    if (!entry) return;
    entry.userVisible = visible;
    this.applyVisualState();
  }

  showAllParts() {
    for (const entry of this.partEntries) {
      entry.userVisible = true;
    }
    this.applyVisualState();
  }

  setMode(mode) {
    this.mode = mode;
    if (mode === 'exploded') {
      this.explodeTarget = this.explodeTarget > 0.05 ? this.explodeTarget : 1.0;
    } else {
      this.explodeTarget = 0.0;
    }
    this.batteryTarget = mode === 'battery' ? 1.0 : 0.0;
    this.applyVisualState();
  }

  setOpenStyle(style) {
    this.openStyle = style; // 'hide' | 'ghost'
    this.applyVisualState();
  }

  setExplodeFactor(factor) {
    this.explodeTarget = THREE.MathUtils.clamp(factor, 0, 1);
    if (this.explodeTarget > 0.01 && this.mode !== 'exploded') {
      this.mode = 'exploded';
    }
    this.applyVisualState();
  }

  setExplodeLabels(enabled) {
    this.showExplodeLabels = enabled;
    this.applyVisualState();
  }

  setDimension(dimId, visible) {
    const grp = this.dimGroups.get(dimId);
    if (!grp) return;
    this.dimVisibility.set(dimId, visible);
    setDimensionVisible(grp, visible);
  }

  setAllDimensions(visible) {
    for (const [id, grp] of this.dimGroups.entries()) {
      this.dimVisibility.set(id, visible);
      setDimensionVisible(grp, visible);
    }
  }

  applyVisualState() {
    const showCallouts = this.mode === 'exploded' && this.showExplodeLabels && this.explodeTarget > 0.2;

    for (const entry of this.partEntries) {
      const { mesh, comp, baseColor, userVisible, calloutObj, calloutEl } = entry;
      const mat = mesh.material;
      const isSelected = entry.id === this.selectedId;
      const isOpenPart = this.mode === 'open' && comp.openHide;

      if (!userVisible) {
        mesh.visible = false;
      } else if (isOpenPart && this.openStyle === 'hide') {
        mesh.visible = false;
      } else {
        mesh.visible = true;
      }

      if (isOpenPart && this.openStyle === 'ghost' && userVisible) {
        mat.transparent = true;
        mat.opacity = 0.14;
        mat.depthWrite = false;
        mesh.castShadow = false;
      } else if (entry.baseOpacity < 1.0) {
        mat.transparent = true;
        mat.opacity = entry.baseOpacity;
        mat.depthWrite = false;
        mesh.castShadow = false;
      } else {
        mat.transparent = false;
        mat.opacity = 1.0;
        mat.depthWrite = true;
        mesh.castShadow = true;
      }

      if (isSelected) {
        mat.color.copy(baseColor).lerp(new THREE.Color(0x38bdf8), 0.35);
        mat.emissive.setHex(0x0284c7);
        mat.emissiveIntensity = 0.42;
      } else {
        mat.color.copy(baseColor);
        mat.emissive.setHex(0x000000);
        mat.emissiveIntensity = 0.0;
      }
      mat.needsUpdate = true;

      if (calloutObj) {
        const vis = showCallouts && mesh.visible;
        calloutObj.visible = vis;
        if (calloutEl) calloutEl.style.display = vis ? '' : 'none';
      }
    }
  }

  setCameraPreset(preset, animate = true) {
    const d = this.radius * 2.85;
    const c = this.center.clone();
    const offsets = {
      iso: new THREE.Vector3(-d * 0.72, -d * 0.78, d * 0.56),
      front: new THREE.Vector3(-d * 1.1, 0.01, 0),
      rear: new THREE.Vector3(d * 1.1, 0.01, 0),
      left: new THREE.Vector3(0.01, -d * 1.1, 0),
      right: new THREE.Vector3(0.01, d * 1.1, 0),
      top: new THREE.Vector3(-d * 0.03, 0.0, d * 1.22),
      bottom: new THREE.Vector3(-d * 0.03, 0.0, -d * 1.22),
    };
    const off = offsets[preset] || offsets.iso;
    const destPos = c.clone().add(off);
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    if (!animate || reduceMotion) {
      const prevDamp = this.controls.enableDamping;
      this.controls.enableDamping = false;
      this.camera.position.copy(destPos);
      this.controls.target.copy(c);
      this.controls.update();
      this.controls.enableDamping = prevDamp;
      this.camAnim = null;
      return;
    }

    this.camAnim = {
      startPos: this.camera.position.clone(),
      endPos: destPos,
      startTarget: this.controls.target.clone(),
      endTarget: c,
      startTime: performance.now(),
      durationMs: 360,
    };
  }

  handleResize() {
    const w = this.el.stage.clientWidth;
    const h = this.el.stage.clientHeight;
    if (!w || !h) return;
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
    this.renderer.setSize(w, h);
    this.labelRenderer.setSize(w, h);
  }

  animate() {
    requestAnimationFrame(() => this.animate());

    const now = performance.now();
    const dt = Math.min(0.1, Math.max(0.001, (now - this.lastFrameTime) / 1000));
    this.lastFrameTime = now;

    // Frame-rate-independent explode & battery-hatch lift interpolation
    const deltaExp = this.explodeTarget - this.explodeCurrent;
    const deltaBatt = this.batteryTarget - this.batteryCurrent;
    if (Math.abs(deltaExp) > 0.0005 || Math.abs(deltaBatt) > 0.0005) {
      const alpha = 1 - Math.exp(-10 * dt);
      this.explodeCurrent += deltaExp * alpha;
      this.batteryCurrent += deltaBatt * alpha;
      if (Math.abs(this.explodeTarget - this.explodeCurrent) < 0.002) {
        this.explodeCurrent = this.explodeTarget;
      }
      if (Math.abs(this.batteryTarget - this.batteryCurrent) < 0.002) {
        this.batteryCurrent = this.batteryTarget;
      }
      for (const entry of this.partEntries) {
        entry.mesh.position
          .copy(entry.explodeVec)
          .multiplyScalar(this.explodeCurrent)
          .addScaledVector(entry.batteryLiftVec, this.batteryCurrent);
      }
    }

    // Frame-rate-independent camera preset animation (without damping drag)
    if (this.camAnim) {
      const rawT = Math.min(1, (now - this.camAnim.startTime) / this.camAnim.durationMs);
      const ease = 1 - Math.pow(1 - rawT, 3);
      this.controls.enableDamping = false;
      this.camera.position.lerpVectors(this.camAnim.startPos, this.camAnim.endPos, ease);
      this.controls.target.lerpVectors(this.camAnim.startTarget, this.camAnim.endTarget, ease);
      this.controls.update();
      if (rawT >= 1) {
        this.controls.enableDamping = true;
        this.camAnim = null;
      }
    } else {
      this.controls.update();
    }

    if (!this.isInViewport) return;
    this.renderer.render(this.scene, this.camera);
    this.labelRenderer.render(this.scene, this.camera);
  }
}
