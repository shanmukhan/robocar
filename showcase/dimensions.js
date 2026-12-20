import * as THREE from 'three';
import { CSS2DObject } from './vendor/CSS2DRenderer.js';

const CATEGORY_COLORS = {
  overall: 0x0f172a,
  drivetrain: 0x0369a1,
  component: 0xb45309,
};

/**
 * Builds crisp 3D engineering dimension assemblies:
 * - Main dimension line
 * - Conical arrowheads at both ends
 * - Dashed perpendicular witness/extension lines
 * - CSS2D engineering badge label
 */
export function buildDimensionGroup(dimDef, scaleFactor = 1.0) {
  const group = new THREE.Group();
  group.name = `dim_${dimDef.id}`;
  group.userData = { dimId: dimDef.id, category: dimDef.category };

  const colorHex = CATEGORY_COLORS[dimDef.category] ?? 0x0f172a;
  const start = new THREE.Vector3(...dimDef.start);
  const end = new THREE.Vector3(...dimDef.end);
  const dir = new THREE.Vector3().subVectors(end, start);
  const length = dir.length();
  const unit = dir.clone().normalize();

  // Main solid dimension line
  const mainMat = new THREE.LineBasicMaterial({ color: colorHex, transparent: true, opacity: 0.92 });
  const mainGeo = new THREE.BufferGeometry().setFromPoints([start, end]);
  group.add(new THREE.Line(mainGeo, mainMat));

  // Extension witness lines (dashed)
  const extMat = new THREE.LineDashedMaterial({
    color: colorHex,
    dashSize: 3 * scaleFactor,
    gapSize: 2 * scaleFactor,
    transparent: true,
    opacity: 0.45,
  });

  if (dimDef.extStart) {
    const extStartGeo = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(...dimDef.extStart), start]);
    const extLine = new THREE.Line(extStartGeo, extMat);
    extLine.computeLineDistances();
    group.add(extLine);
  }
  if (dimDef.extEnd) {
    const extEndGeo = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(...dimDef.extEnd), end]);
    const extLine = new THREE.Line(extEndGeo, extMat);
    extLine.computeLineDistances();
    group.add(extLine);
  }

  // Conical arrowheads at start and end
  const arrowLen = Math.min(length * 0.28, 6.0 * scaleFactor);
  const arrowRad = Math.max(1.0 * scaleFactor, arrowLen * 0.28);
  const coneGeo = new THREE.ConeGeometry(arrowRad, arrowLen, 12);
  const coneMat = new THREE.MeshBasicMaterial({ color: colorHex });
  const upAxis = new THREE.Vector3(0, 1, 0);

  // End cone pointing toward +unit
  const endCone = new THREE.Mesh(coneGeo, coneMat);
  endCone.quaternion.setFromUnitVectors(upAxis, unit);
  endCone.position.copy(end).addScaledVector(unit, -arrowLen / 2);
  group.add(endCone);

  // Start cone pointing toward -unit
  const startCone = new THREE.Mesh(coneGeo, coneMat);
  startCone.quaternion.setFromUnitVectors(upAxis, unit.clone().negate());
  startCone.position.copy(start).addScaledVector(unit, arrowLen / 2);
  group.add(startCone);

  // Crisp CSS2D measurement badge at midpoint
  const badgeEl = document.createElement('div');
  badgeEl.className = `dim-badge ${dimDef.category}`;
  badgeEl.innerHTML = `<span class="dim-sub">${dimDef.label}</span>${dimDef.value}`;

  const labelObj = new CSS2DObject(badgeEl);
  labelObj.position.copy(start).lerp(end, 0.5);
  group.add(labelObj);

  group.userData.labelObj = labelObj;
  group.userData.badgeEl = badgeEl;

  return group;
}

export function setDimensionVisible(dimGroup, visible) {
  dimGroup.visible = visible;
  if (dimGroup.userData.labelObj) {
    dimGroup.userData.labelObj.visible = visible;
  }
  if (dimGroup.userData.badgeEl) {
    dimGroup.userData.badgeEl.style.display = visible ? '' : 'none';
  }
}
