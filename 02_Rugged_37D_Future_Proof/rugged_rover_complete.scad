// ============================================================
// Rugged Future-Proof 4WD Rover — Audited & Corrected Master
// Units: mm | Coordinate system: Front = -X, Rear = +X,
// Axles along Y, Structural Frame Underside Datum Z = 0.
// Nominal ground plane Z = -GROUND_CLEARANCE.
// Printable / fabricable part modules start at local Z = 0;
// assembly() and assembly_component(i) apply spatial placements.
//
// Structural note: Primary frame (side_rail, cross_member) and
// motor_mount are intended for aluminium fabrication; trays,
// carriers, bumpers, panels, LiDAR mount and prototype wheels/hubs
// are PETG/ASA (or purchased rubber tyres + metal 6 mm hubs).
// Reference motor: Pololu 37D / JGB37-520 12 V encoder family
// (six M3 holes on R=15.5 mm hexagon / 31 mm PCD; 6 mm D-shaft).
// Verify exact purchased motor/battery/LiDAR drawings before final print.
// ============================================================

$fn = 96;
EPS = 0.02;

// ---------- 1. Primary Vehicle & Frame Configuration ----------
BASE_L = 360;                  // overall bumper-to-bumper structural length
BASE_W = 290;                  // wheel center-to-center track width
GROUND_CLEARANCE = 24;         // nominal clearance below rail underside Z=0

RAIL_L = 330;                  // longitudinal aluminium side rails (-165..+165)
RAIL_W = 24;
RAIL_H = 24;
RAIL_OUTER_Y = 121;
RAIL_INNER_Y = RAIL_OUTER_Y - RAIL_W;    // 97 mm
RAIL_CENTER_Y = RAIL_OUTER_Y - RAIL_W / 2; // 109 mm

CROSS_L = 2 * RAIL_INNER_Y;    // 194 mm exact flush fit between side rails
CROSS_W = 24;
CROSS_H = 24;
CROSS_X = 66;                  // crossmember X centers (-66, +66; 3 mm clear of motor mounts)

// ---------- 2. Wheels, Hubs & Drivetrain Configuration ----------
WHEEL_D = 100;
WHEEL_W = 32;
WHEEL_X = 115;                 // wheelbase = 230 mm (tyres X = +-65..+-165)
WHEEL_FACE_GAP = 2.0;          // axial running clearance from motor plate outer face

MOTOR_D = 37.0;
MOTOR_GEARBOX_L = 26.5;
MOTOR_CAN_D = 34.5;
MOTOR_CAN_L = 37.5;
MOTOR_ENCODER_D = 35.0;
MOTOR_ENCODER_L = 9.0;
MOTOR_TOTAL_L = MOTOR_GEARBOX_L + MOTOR_CAN_L + MOTOR_ENCODER_L; // 73.0 mm
MOTOR_BOSS_D = 12.0;
MOTOR_BOSS_H = 3.5;
MOTOR_SHAFT_D = 6.0;
MOTOR_SHAFT_FLAT = 5.5;        // 6 mm D-shaft flat chord
MOTOR_SHAFT_L = 20.0;          // shaft projection from gearbox face (Pololu 19.5 / JGB37 21)
MOTOR_HOLE_NEIGHBOR = 15.5;
MOTOR_FACE_HOLE_CIRCLE_R = MOTOR_HOLE_NEIGHBOR; // regular hexagon: R = neighbor spacing = 15.5 mm (PCD 31 mm)
MOTOR_PILOT_BORE = 14.0;       // clears 12 mm gearbox boss with 6.8 mm metal ligament to M3 holes
MOTOR_PLATE_T = 6.0;
MOTOR_MOUNT_W = 68.0;
MOTOR_MOUNT_H = 46.0;
MOTOR_MOUNT_Z0 = 3.0;          // stays 3 mm above rail underside Z=0
MOTOR_POCKET_D = MOTOR_D + 2.0; // 39 mm U-pocket in side rail (1 mm radial clearance)

SHAFT_Z = WHEEL_D / 2 - GROUND_CLEARANCE; // 26.0 mm above frame underside Z=0
WHEEL_INBOARD_Y = RAIL_OUTER_Y + MOTOR_PLATE_T + WHEEL_FACE_GAP; // 129.0 mm
WHEEL_Y = WHEEL_INBOARD_Y + WHEEL_W / 2; // 145.0 mm -> Track = 290.0 mm
SHAFT_ENGAGEMENT = MOTOR_SHAFT_L - MOTOR_PLATE_T - WHEEL_FACE_GAP; // 12.0 mm

// Hub & coupling dimensions
HUB_FLANGE_D = 42.0;
HUB_FLANGE_H = 10.0;
HUB_BOSS_D = 20.0;
HUB_H = 15.0;
HUB_BOLT_R = 15.0;
HUB_BOLT_ANGLES = [45, 135, 225, 315];
HUB_SET_ANGLE = 0;             // free 0 deg sector between 45/315 deg axial bolts
HUB_SET_Z = 5.0;               // axial center of radial M4 set screw inside flange
HUB_POCKET_CLEARANCE = 0.4;    // diametral prototype clearance
WHEEL_BORE = 6.6;

// Optional 626-2RS shaft support bearing block (6 mm ID x 19 mm OD x 6 mm W)
BEARING_626_OD = 19.15;        // 19 mm bearing + 0.15 mm prototype seat allowance
BEARING_626_W = 6.2;
BEARING_BLOCK_W = 48.0;
BEARING_BLOCK_T = 10.0;

// ---------- 3. Fasteners & Tolerances ----------
M25 = 2.9;                     // M2.5 clearance for Raspberry Pi 5 mounting holes
M3 = 3.4;
M3_HEAD_D = 6.4;
M4 = 4.4;
M4_HEAD_D = 8.2;
M4_NUT_AF = 7.2;
M4_NUT_H = 3.4;

// ---------- 4. Lower Battery Bay (Low-CoG Center Placement) ----------
BATTERY_L = 200;               // clear internal cavity length
BATTERY_W = 80;                // clear internal cavity width
BATTERY_WALL = 4;
BATTERY_FLOOR = 4;
BATTERY_RIM_H = 20;            // 4 mm floor + 16 mm retaining rim
BATTERY_OUTER_L = BATTERY_L + 2 * BATTERY_WALL; // 208 mm
BATTERY_OUTER_W = BATTERY_W + 2 * BATTERY_WALL; // 88 mm (Y = +-44; clears motors at +-48 by 4 mm)
BATTERY_MOUNT_Y = 54;          // external mounting tabs on crossmembers (outside cavity!)
BATTERY_POINTS = [for (x = [-CROSS_X, CROSS_X], y = [-BATTERY_MOUNT_Y, BATTERY_MOUNT_Y]) [x, y]];

// ---------- 5. Upper Electronics Deck & Standoffs ----------
DECK_L = 220;
DECK_W = 180;
DECK_T = 6;
DECK_Z = 84;                   // 9 mm above wheel tops (Z=75) and 56 mm clear above battery floor (Z=28)
STAND_D = 14;
STAND_H = DECK_Z - CROSS_H;    // 60 mm structural pillars resting on crossmembers
STAND_Y = 78;
STAND_POINTS = [for (x = [-CROSS_X, CROSS_X], y = [-STAND_Y, STAND_Y]) [x, y]];

// ---------- 6. Compute, Sensor, LiDAR & Body Placements ----------
PI5_POS = [70, 0];             // rear bay on electronics deck (70 x 90 carrier)
PI5_DECK_POINTS = [for (x = [-28, 28], y = [-38, 38]) [x, y]];
PI5_PCB_POINTS = [for (x = [-24.5, 24.5], y = [-29, 29]) [x, y]]; // exact 49 x 58 mm Pi 5 hole spacing

ESP32_POS = [-56, 0];          // forward-mid bay on electronics deck (42 x 65 carrier)
ESP32_DECK_POINTS = [for (x = [-15, 15], y = [-26, 26]) [x, y]];

CAMERA_POS = [-98, 0];         // front edge of electronics deck, facing -X
CAMERA_DECK_POINTS = [[-5, -20], [-5, 20], [6, -16], [6, 16]];

LIDAR_POS = [0, 0];            // centered over vehicle origin for 360 deg SLAM
LIDAR_MAST_W = 38;
LIDAR_MAST_FLANGE = 54;
LIDAR_MAST_H = 70;             // deck top Z=90 -> plate underside Z=160
LIDAR_MAST_POINTS = [for (x = [-21, 21], y = [-21, 21]) [x, y]];
LIDAR_PLATE_W = 110;
LIDAR_PLATE_T = 6;             // top at Z=166 -> overall height = 190 mm

BUMPER_T = 15;                 // X span 165..180 -> overall length = 360 mm exact
BUMPER_W = 2 * RAIL_OUTER_Y;   // 242 mm (8 mm clear laterally from inner tyres at +-129)
BUMPER_H = 30;                 // 24 mm beam + 6 mm rail-cap tabs
BUMPER_TAB_L = 14;             // X = +-151..+-165 (2 mm clear of motor mount ear at +-149)
BUMPER_TAB_BOLT_X = 7;         // global X = +-158 (centered on 14 mm tab)
BUMPER_TAB_BOLT_DY = 6;        // global Y = +-(109 +- 6) = +-103, +-115
TOF_MOUNT_Y = 58;              // 2x M4 holes on top of front bumper

SIDE_PANEL_L = 114;            // X = -57..+57 (8 mm wheel-arch clearance to tyres at +-65)
SIDE_PANEL_T = 4;              // Y = +-121..+-125 (4 mm clear of inner tyres at +-129)
SIDE_PANEL_Z0 = 4;             // 4 mm above rail bottom Z=0
SIDE_PANEL_H = DECK_Z - SIDE_PANEL_Z0; // 80 mm (Z=4..84)
SIDE_PANEL_BOLT_X = 40;

// Shared rail mounting coordinates (global X along rail)
MOTOR_EAR_DX = 28;             // vertical M4 rail bolts at +-115 +- 28 = +-87, +-143
MOTOR_SIDE_DX = 22;            // horizontal M4 rail bolts at +-115 +- 22 = +-93, +-137, Z=12
CROSS_BOLT_DX = 6;             // horizontal M4 joint bolts at +-70 +- 6 = +-64, +-76, Z=12

// ---------- Parametric Engineering Assertions ----------
assert(BASE_L == RAIL_L + 2 * BUMPER_T, "Overall length must equal rail length + 2x bumper thickness");
assert(BASE_W == 2 * WHEEL_Y, "Track width must match 2 * WHEEL_Y");
assert(GROUND_CLEARANCE >= 20, "Rugged rover requires >=20 mm ground clearance");
assert(SHAFT_Z - MOTOR_POCKET_D / 2 >= 5.5, "Continuous solid aluminium web under rail motor pocket must be >=5.5 mm");
assert(MOTOR_FACE_HOLE_CIRCLE_R - M3 / 2 > MOTOR_PILOT_BORE / 2 + 4.0, "Motor plate ligament between pilot bore and M3 holes too thin");
assert(SHAFT_ENGAGEMENT >= 10.0, "6 mm D-shaft hub engagement too short");
assert(RAIL_OUTER_Y - MOTOR_TOTAL_L > BATTERY_OUTER_W / 2 + 2.0, "37D motor rear encoders must clear battery tray");
assert(WHEEL_INBOARD_Y > RAIL_OUTER_Y + MOTOR_PLATE_T + 1.5, "Wheels must clear motor mount plates");
assert(WHEEL_INBOARD_Y > RAIL_OUTER_Y + SIDE_PANEL_T + 2.0, "Wheels must clear side panels");
assert(WHEEL_X - WHEEL_D / 2 > SIDE_PANEL_L / 2 + 5.0, "Front/rear tyres must clear side panel ends");
assert(DECK_Z > SHAFT_Z + WHEEL_D / 2 + 5.0, "Electronics deck must clear wheel tops");
assert(DECK_Z - (CROSS_H + BATTERY_FLOOR) >= 50.0, "Insufficient battery vertical height below electronics deck");
assert(STAND_Y - STAND_D / 2 > BATTERY_MOUNT_Y + 7.0 + 2.0, "Deck standoffs must clear battery mounting tabs");
assert(WHEEL_X - MOTOR_MOUNT_W / 2 > CROSS_X + CROSS_W / 2 + 1.0, "Motor mounts must clear crossmembers");
assert(RAIL_L / 2 - BUMPER_TAB_L > WHEEL_X + MOTOR_MOUNT_W / 2, "Bumper mounting tabs must clear motor mounts");

// ---------- Shared Utility Modules ----------
// center means XY-centred, always starting at Z=0.
module rounded_box(x, y, z, r = 4, center = false) {
    assert(x >= 2 * r && y >= 2 * r && z > 0 && r > 0, "rounded_box requires x>=2r and y>=2r");
    translate(center ? [-x / 2, -y / 2, 0] : [0, 0, 0])
        hull() for (xx = [r, x - r], yy = [r, y - r])
            translate([xx, yy, 0]) cylinder(r = r, h = z);
}

module hole_z(p, h, d = M4) {
    translate([p[0], p[1], -EPS]) cylinder(d = d, h = h + 2 * EPS);
}

module hex_nut_m4(h = M4_NUT_H) {
    cylinder(r = M4_NUT_AF / sqrt(3), h = h, $fn = 6);
}

module side_placement(sx, sy) {
    translate([sx * WHEEL_X, sy * RAIL_OUTER_Y, MOTOR_MOUNT_Z0])
        if (sy == 1) children(); else mirror([0, 1, 0]) children();
}

module axle_placement(sx, sy) {
    translate([sx * WHEEL_X, sy * WHEEL_INBOARD_Y, SHAFT_Z])
        rotate([sy == -1 ? 90 : -90, 0, 0]) children();
}

// ---------- 1. Structural Aluminium Side Rail (qty 2) ----------
module side_rail() {
    difference() {
        rounded_box(RAIL_L, RAIL_W, RAIL_H, 3, true);
        // Open-top semicircular clearance pockets for 37D motor bodies
        for (sx = [-1, 1]) {
            translate([sx * WHEEL_X, 0, SHAFT_Z])
                rotate([90, 0, 0]) cylinder(d = MOTOR_POCKET_D, h = RAIL_W + 2 * EPS, center = true);
            translate([sx * WHEEL_X - MOTOR_POCKET_D / 2, -RAIL_W / 2 - EPS, SHAFT_Z])
                cube([MOTOR_POCKET_D, RAIL_W + 2 * EPS, RAIL_H]);
        }
        // Vertical M4 holes for motor mount top ears
        for (sx = [-1, 1], dx = [-MOTOR_EAR_DX, MOTOR_EAR_DX])
            hole_z([sx * WHEEL_X + dx, 0], RAIL_H, M4);
        // Horizontal M4 holes for motor mount lower faceplate bolts
        for (sx = [-1, 1], dx = [-MOTOR_SIDE_DX, MOTOR_SIDE_DX])
            translate([sx * WHEEL_X + dx, 0, RAIL_H / 2])
                rotate([90, 0, 0]) cylinder(d = M4, h = RAIL_W + 2 * EPS, center = true);
        // Horizontal M4 holes for crossmember end joints
        for (sx = [-1, 1], dx = [-CROSS_BOLT_DX, CROSS_BOLT_DX])
            translate([sx * CROSS_X + dx, 0, RAIL_H / 2])
                rotate([90, 0, 0]) cylinder(d = M4, h = RAIL_W + 2 * EPS, center = true);
        // Horizontal M4 holes for side body panels
        for (x = [-SIDE_PANEL_BOLT_X, SIDE_PANEL_BOLT_X])
            translate([x, 0, RAIL_H / 2])
                rotate([90, 0, 0]) cylinder(d = M4, h = RAIL_W + 2 * EPS, center = true);
        // Vertical M4 holes for front/rear bumper top mounting tabs
        for (sx = [-1, 1], dy = [-BUMPER_TAB_BOLT_DY, BUMPER_TAB_BOLT_DY])
            hole_z([sx * (RAIL_L / 2 - BUMPER_TAB_BOLT_X), dy], RAIL_H, M4);
    }
}

// ---------- 2. Structural Aluminium Cross Member (qty 2) ----------
// Local X spans the chassis width (194 mm); assembly rotates 90 deg about Z to connect rails!
module cross_member() {
    difference() {
        rounded_box(CROSS_L, CROSS_W, CROSS_H, 2, true);
        // Vertical M4 holes for battery tray external mounting tabs
        for (y = [-BATTERY_MOUNT_Y, BATTERY_MOUNT_Y])
            hole_z([y, 0], CROSS_H, M4);
        // Vertical M4 holes for upper deck structural standoffs
        for (y = [-STAND_Y, STAND_Y])
            hole_z([y, 0], CROSS_H, M4);
        // Tapped/pilot M4 end-joint bores into both ends (align with side_rail)
        for (sx = [-1, 1], dy = [-CROSS_BOLT_DX, CROSS_BOLT_DX])
            translate([sx * (CROSS_L / 2 - 12), dy, CROSS_H / 2])
                rotate([0, sx == 1 ? 90 : -90, 0])
                    cylinder(d = M4, h = 14);
        // Auxiliary center cable/tie holes
        for (x = [-20, 0, 20]) hole_z([x, 0], CROSS_H, M4);
    }
}

// ---------- 3. 37D Motor L-Bracket Mount (qty 4; aluminium preferred) ----------
// Local Y=0 mates against side_rail outer face; +Y is outward toward wheel.
module motor_mount() {
    local_shaft_z = SHAFT_Z - MOTOR_MOUNT_Z0; // 23.0 mm
    ear_z0 = RAIL_H - MOTOR_MOUNT_Z0;         // 21.0 mm (rests flush on rail top Z=24)
    ear_t = 6.0;
    difference() {
        union() {
            // Vertical gearbox faceplate
            translate([-MOTOR_MOUNT_W / 2, 0, 0])
                cube([MOTOR_MOUNT_W, MOTOR_PLATE_T, MOTOR_MOUNT_H]);
            // Twin horizontal top mounting ears resting on side_rail top (clear of Ø37 motor)
            for (sx = [-1, 1]) {
                x0 = sx == -1 ? -MOTOR_MOUNT_W / 2 : 21;
                ear_w = MOTOR_MOUNT_W / 2 - 21; // 13 mm wide
                translate([x0, -RAIL_W, ear_z0])
                    cube([ear_w, RAIL_W + EPS, ear_t]);
                // Inner stiffening gusset rib clear of M4 bolt head at +-28
                rib_x = sx == -1 ? -23.5 : 21;
                translate([rib_x, 0, ear_z0 + ear_t])
                    rotate([0, 90, 0])
                        linear_extrude(height = 2.5)
                            polygon([[0, 0], [-12, 0], [0, -12]]);
            }
        }
        // Central pilot boss clearance bore (Ø14 clears Ø12 Pololu boss)
        translate([0, -EPS, local_shaft_z])
            rotate([-90, 0, 0]) cylinder(d = MOTOR_PILOT_BORE, h = MOTOR_PLATE_T + 2 * EPS);
        // Six M3 gearbox faceplate holes on exact R=15.5 mm hexagon (PCD 31 mm)
        // Outer counterbore recesses M3 socket heads flush below wheel running gap
        for (a = [0 : 60 : 300]) {
            hx = MOTOR_FACE_HOLE_CIRCLE_R * cos(a);
            hz = local_shaft_z + MOTOR_FACE_HOLE_CIRCLE_R * sin(a);
            translate([hx, -EPS, hz])
                rotate([-90, 0, 0]) cylinder(d = M3, h = MOTOR_PLATE_T + 2 * EPS);
            translate([hx, MOTOR_PLATE_T - 2.5, hz])
                rotate([-90, 0, 0]) cylinder(d = M3_HEAD_D, h = 2.5 + EPS);
        }
        // Twin vertical M4 bolt holes through top ears into side_rail
        for (sx = [-1, 1])
            translate([sx * MOTOR_EAR_DX, -RAIL_W / 2, ear_z0 - EPS])
                cylinder(d = M4, h = ear_t + 2 * EPS);
        // Twin lower horizontal M4 holes through faceplate into side_rail outer face
        for (sx = [-1, 1])
            translate([sx * MOTOR_SIDE_DX, -EPS, RAIL_H / 2 - MOTOR_MOUNT_Z0])
                rotate([-90, 0, 0]) cylinder(d = M4, h = MOTOR_PLATE_T + 2 * EPS);
    }
}

// Flat outer faceplate on bed: prints completely support-free!
module motor_mount_print() {
    translate([0, 0, MOTOR_PLATE_T]) rotate([-90, 0, 0]) motor_mount();
}

// ---------- 4. Assembly-Only 37D Encoder Motor Envelope (NEVER print) ----------
module motor_placeholder() {
    local_shaft_z = SHAFT_Z - MOTOR_MOUNT_Z0;
    translate([0, 0, local_shaft_z]) {
        // Gearbox behind face (Y = -26.5..0)
        rotate([90, 0, 0]) cylinder(d = MOTOR_D, h = MOTOR_GEARBOX_L);
        // Motor can (Y = -64..-26.5)
        translate([0, -MOTOR_GEARBOX_L, 0])
            rotate([90, 0, 0]) cylinder(d = MOTOR_CAN_D, h = MOTOR_CAN_L);
        // Rear AB quadrature encoder cap (Y = -73..-64)
        translate([0, -MOTOR_GEARBOX_L - MOTOR_CAN_L, 0])
            rotate([90, 0, 0]) cylinder(d = MOTOR_ENCODER_D, h = MOTOR_ENCODER_L);
        // Front pilot boss (Y = 0..3.5)
        rotate([-90, 0, 0]) cylinder(d = MOTOR_BOSS_D, h = MOTOR_BOSS_H);
        // 6 mm D-shaped output shaft (Y = 0..20)
        difference() {
            rotate([-90, 0, 0]) cylinder(d = MOTOR_SHAFT_D, h = MOTOR_SHAFT_L);
            translate([MOTOR_SHAFT_FLAT - MOTOR_SHAFT_D / 2, MOTOR_BOSS_H, -MOTOR_SHAFT_D / 2])
                cube([MOTOR_SHAFT_D, MOTOR_SHAFT_L, MOTOR_SHAFT_D]);
        }
    }
}

// ---------- 5. 100 mm Off-Road Wheel (qty 4; purchased rubber tyre preferred) ----------
module wheel() {
    difference() {
        cylinder(d = WHEEL_D, h = WHEEL_W);
        // Matching stepped hub pocket on inboard face (Z=0)
        translate([0, 0, -EPS])
            cylinder(d = HUB_FLANGE_D + HUB_POCKET_CLEARANCE, h = HUB_FLANGE_H + 0.2 + EPS);
        translate([0, 0, -EPS])
            cylinder(d = HUB_BOSS_D + HUB_POCKET_CLEARANCE, h = HUB_H + 0.2 + EPS);
        // Central shaft clearance bore
        translate([0, 0, -EPS]) cylinder(d = WHEEL_BORE, h = WHEEL_W + 2 * EPS);
        // Four M4 axial hub mounting holes + outboard socket-head counterbores
        for (a = HUB_BOLT_ANGLES) {
            p = [HUB_BOLT_R * cos(a), HUB_BOLT_R * sin(a)];
            hole_z(p, WHEEL_W, M4);
            translate([p[0], p[1], WHEEL_W - 4.0]) cylinder(d = M4_HEAD_D, h = 4.0 + EPS);
        }
        // Four lightweighting rim ports (aligned at 45 deg, clear of 0 deg radial set-screw channel)
        for (a = HUB_BOLT_ANGLES)
            hole_z([34 * cos(a), 34 * sin(a)], WHEEL_W, 12);
        // Radial driver window aligned with hub M4 set screw at HUB_SET_ANGLE
        rotate([0, 0, HUB_SET_ANGLE]) translate([0, 0, HUB_SET_Z])
            rotate([0, 90, 0]) cylinder(d = 5.2, h = WHEEL_D / 2 + EPS);
        // Aggressive angled off-road tread grooves (18 lugs, 20 deg pitch)
        for (a = [0 : 20 : 340])
            rotate([0, 0, a])
                translate([WHEEL_D / 2 - 2.0, 0, WHEEL_W / 2])
                    rotate([15, 0, 0])
                        cube([4.4, 5.0, WHEEL_W + 6], center = true);
    }
}

// Broad outboard face down on bed, hub pocket facing up
module wheel_print() { translate([0, 0, WHEEL_W]) rotate([180, 0, 0]) wheel(); }

// ---------- 6. 6 mm D-Shaft Locking Wheel Hub (qty 4; metal preferred) ----------
module wheel_hub() {
    bore_r = (MOTOR_SHAFT_D + 0.25) / 2;
    flat_x = (MOTOR_SHAFT_FLAT + 0.15) - MOTOR_SHAFT_D / 2; // positive-lock D-flat chord
    difference() {
        union() {
            cylinder(d = HUB_FLANGE_D, h = HUB_FLANGE_H);
            cylinder(d = HUB_BOSS_D, h = HUB_H);
        }
        // 6 mm D-shaped bore (cylinder intersected with flat chord -> true D-profile!)
        intersection() {
            translate([0, 0, -EPS]) cylinder(r = bore_r, h = HUB_H + 2 * EPS);
            translate([-bore_r - 1, -bore_r - 1, -EPS])
                cube([bore_r + 1 + flat_x, 2 * bore_r + 2, HUB_H + 2 * EPS]);
        }
        // Four M4 axial wheel holes with inboard hex nut pockets
        for (a = HUB_BOLT_ANGLES) {
            p = [HUB_BOLT_R * cos(a), HUB_BOLT_R * sin(a)];
            hole_z(p, HUB_H, M4);
            translate([p[0], p[1], -EPS]) hex_nut_m4(M4_NUT_H + EPS);
        }
        // Radial M4 set-screw bore + captured hex nut pocket pressing directly onto D-flat
        rotate([0, 0, HUB_SET_ANGLE]) {
            translate([0, 0, HUB_SET_Z]) rotate([0, 90, 0]) cylinder(d = M4, h = HUB_FLANGE_D / 2 + EPS);
            translate([10.0, 0, HUB_SET_Z]) rotate([0, 90, 0]) rotate([0, 0, 30]) hex_nut_m4();
            translate([10.0, -M4_NUT_AF / sqrt(3), HUB_SET_Z])
                cube([M4_NUT_H, 2 * M4_NUT_AF / sqrt(3), HUB_FLANGE_H]);
        }
    }
}

// ---------- 7. Optional 626-2RS Shaft Support Bearing Block (standalone) ----------
// Corrected for 6 mm shaft (626-2RS: 19 mm OD x 6 mm ID x 6 mm W) with shoulder stop.
// Optional for extended-shaft / coupler builds; omitted from default direct-drive assembly
// to preserve full 12 mm D-shaft hub engagement.
module wheel_bearing_block() {
    difference() {
        rounded_box(BEARING_BLOCK_W, BEARING_BLOCK_W, BEARING_BLOCK_T, 6, true);
        // Through shaft bore (clears 6 mm shaft and 12 mm inner race shoulder)
        translate([0, 0, -EPS]) cylinder(d = 14.0, h = BEARING_BLOCK_T + 2 * EPS);
        // 626-2RS bearing outer-race pocket (3.8 mm solid shoulder backing remains)
        translate([0, 0, BEARING_BLOCK_T - BEARING_626_W])
            cylinder(d = BEARING_626_OD, h = BEARING_626_W + EPS);
        // Four M4 mounting holes
        for (x = [-17, 17], y = [-17, 17]) hole_z([x, y], BEARING_BLOCK_T, M4);
    }
}

// ---------- 8. Lower Battery Tray (qty 1; open-top, solid floor, external tabs) ----------
module battery_tray() {
    difference() {
        union() {
            rounded_box(BATTERY_OUTER_L, BATTERY_OUTER_W, BATTERY_RIM_H, 6, true);
            // External M4 mounting ears resting cleanly on crossmembers at X=+-70, Y=+-54
            for (sx = [-1, 1], sy = [-1, 1]) {
                hull() {
                    translate([sx * CROSS_X, sy * (BATTERY_OUTER_W / 2 - 4), 0])
                        cylinder(d = 14, h = 6);
                    translate([sx * CROSS_X, sy * BATTERY_MOUNT_Y, 0])
                        cylinder(d = 14, h = 6);
                }
            }
        }
        // Open-top internal battery cavity starting ABOVE solid 4 mm floor!
        translate([-BATTERY_L / 2, -BATTERY_W / 2, BATTERY_FLOOR])
            cube([BATTERY_L, BATTERY_W, BATTERY_RIM_H + EPS]);
        // External M4 fastener holes (completely outside battery cell cavity!)
        for (p = BATTERY_POINTS) hole_z(p, 6, M4);
        // Battery retention strap slots clear of crossmembers (X = +-35)
        for (x = [-35, 35], y = [-32, 32])
            translate([x, y, BATTERY_FLOOR / 2])
                cube([20, 4.5, BATTERY_FLOOR + 2 * EPS], center = true);
        // Front & rear XT60 / BMS cable exit notches
        for (sx = [-1, 1])
            translate([sx * (BATTERY_OUTER_L / 2), 0, BATTERY_FLOOR + 11])
                cube([BATTERY_WALL * 2 + 2, 26, 14], center = true);
    }
}

// ---------- 9. Upper Electronics Deck (qty 1) ----------
module electronics_tray() {
    difference() {
        rounded_box(DECK_L, DECK_W, DECK_T, 8, true);
        // Shared M4 standoff holes (align with crossmembers & deck_standoffs)
        for (p = STAND_POINTS) hole_z(p, DECK_T, M4);
        // Shared M3 holes for Raspberry Pi 5 carrier
        for (p = PI5_DECK_POINTS) hole_z([PI5_POS[0] + p[0], PI5_POS[1] + p[1]], DECK_T, M3);
        // Shared M3 holes for ESP32-S3 carrier
        for (p = ESP32_DECK_POINTS) hole_z([ESP32_POS[0] + p[0], ESP32_POS[1] + p[1]], DECK_T, M3);
        // Shared M3 holes for forward camera bracket
        for (p = CAMERA_DECK_POINTS) hole_z([CAMERA_POS[0] + p[0], CAMERA_POS[1] + p[1]], DECK_T, M3);
        // Shared M3 holes & central cable bore for LiDAR mast
        for (p = LIDAR_MAST_POINTS) hole_z([LIDAR_POS[0] + p[0], LIDAR_POS[1] + p[1]], DECK_T, M3);
        hole_z(LIDAR_POS, DECK_T, 16);
        // Full-through cable routing slots (clear of battery & standoffs)
        for (sy = [-1, 1])
            translate([0, sy * 52, DECK_T / 2])
                cube([28, 14, DECK_T + 2 * EPS], center = true);
        // Symmetrical M3 side-bay accessory mounting holes (motor drivers / 5 V buck / PDB)
        for (x = [-30, -10, 10, 30], y = [-72, 72]) hole_z([x, y], DECK_T, M3);
        for (x = [-30, 30], y = [-52, 52]) hole_z([x, y], DECK_T, M3);
    }
}

// ---------- 10. Structural Deck Standoffs (1 pack of 4 pillars) ----------
module deck_standoff() {
    difference() {
        cylinder(d = STAND_D, h = STAND_H);
        hole_z([0, 0], STAND_H, M4);
    }
}

module deck_standoffs() {
    for (x = [-12, 12], y = [-12, 12]) translate([x, y, 0]) deck_standoff();
}

// ---------- 11. Raspberry Pi 5 Carrier Mount (qty 1; true M2.5 risers + through-vent) ----------
module pi5_mount() {
    difference() {
        union() {
            rounded_box(70, 90, 5, 5, true);
            // Four 4 mm built-in PCB standoffs keep Pi underside solder pins clear of plate
            for (p = PI5_PCB_POINTS) translate([p[0], p[1], 5]) cylinder(d = 6.5, h = 4);
        }
        // True M2.5 clearance holes (Ø2.9) on exact 49 x 58 mm Raspberry Pi 5 pattern
        for (p = PI5_PCB_POINTS) hole_z(p, 9, M25);
        // Four M3 carrier-to-deck mounting holes
        for (p = PI5_DECK_POINTS) hole_z(p, 5, M3);
        // Full through-cut cooling / airflow opening
        translate([0, 0, 2.5]) cube([36, 48, 5 + 2 * EPS], center = true);
    }
}

// ---------- 12. ESP32-S3 Carrier Mount (qty 1) ----------
module esp32_mount() {
    difference() {
        union() {
            rounded_box(42, 65, 5, 4, true);
            for (x = [-14, 14], y = [-20, 20]) translate([x, y, 5]) cylinder(d = 6, h = 3);
        }
        for (p = ESP32_DECK_POINTS) hole_z(p, 5, M3);
        // Central through ventilation & wire access
        translate([0, 0, 2.5]) cube([16, 34, 5 + 2 * EPS], center = true);
        // Insulated tie retention slots
        for (y = [-14, 14]) translate([0, y, 2.5]) cube([28, 3, 5 + 2 * EPS], center = true);
    }
}

// ---------- 13. Forward Camera Bracket (qty 1; faces -X on deck front edge) ----------
module camera_mount() {
    difference() {
        union() {
            rounded_box(24, 56, 5, 3, true);
            translate([-12, -28, 0]) cube([5, 56, 38]);
            // Outer-edge stiffening gussets (Y = -28..-25 and +25..+28: clear of lens, tie slots, and M3 heads)
            for (y = [-28, 25])
                translate([-7, y, 5]) rotate([-90, 0, 0])
                    linear_extrude(height = 3)
                        polygon([[0, 0], [14, 0], [0, -18]]);
        }
        for (p = CAMERA_DECK_POINTS) hole_z(p, 5, M3);
        // Forward lens / camera PCB aperture
        translate([-13, -13, 11]) cube([7, 26, 20]);
        // Flanking tie / M2 mounting slots
        for (y = [-19, 19]) translate([-13, y - 1.5, 10]) cube([7, 3, 22]);
    }
}

// Flat front upright face on bed: prints completely support-free!
module camera_mount_print() { translate([0, 0, 12]) rotate([0, -90, 0]) camera_mount(); }

// ---------- 14. Forward 3x ToF Sensor Bracket (qty 1; mounts on front bumper) ----------
module tof_bracket() {
    difference() {
        union() {
            // Horizontal mounting foot resting on front bumper top
            rounded_box(14, 140, 6, 3, true);
            // Vertical forward-facing sensor beam
            translate([-7, -70, 0]) rounded_box(5, 140, 26, 2, false);
        }
        // Two M4 vertical bolts matching front bumper top holes
        for (y = [-TOF_MOUNT_Y, TOF_MOUNT_Y]) hole_z([0, y], 6, M4);
        // Three forward-facing Ø10 mm ToF optical apertures (-X)
        for (y = [-45, 0, 45])
            translate([-8, y, 16]) rotate([0, 90, 0]) cylinder(d = 10, h = 8);
        // Flanking sensor retention slots
        for (y = [-45, 0, 45], dy = [-10, 10])
            translate([-8, y + dy - 1.5, 9]) cube([8, 3, 14]);
    }
}

// Flat front face on bed: prints support-free!
module tof_bracket_print() { translate([0, 0, 7]) rotate([0, -90, 0]) tof_bracket(); }

// ---------- 15. LiDAR Support Mast (qty 1; deck Z=90 -> plate Z=160) ----------
module lidar_mast() {
    difference() {
        union() {
            // Bottom flange bolting onto electronics_tray
            rounded_box(LIDAR_MAST_FLANGE, LIDAR_MAST_FLANGE, 5, 5, true);
            // Central rigid square column
            rounded_box(LIDAR_MAST_W, LIDAR_MAST_W, LIDAR_MAST_H, 5, true);
            // Self-supporting 45-degree chamfer transition up to top flange (no print supports!)
            hull() {
                translate([0, 0, LIDAR_MAST_H - 13])
                    rounded_box(LIDAR_MAST_W, LIDAR_MAST_W, 1, 5, true);
                translate([0, 0, LIDAR_MAST_H - 5])
                    rounded_box(LIDAR_MAST_FLANGE, LIDAR_MAST_FLANGE, 5, 5, true);
            }
        }
        // Full-height central cable passage (100% through!)
        hole_z([0, 0], LIDAR_MAST_H, 16);
        // Bottom flange M3 mounting holes
        for (p = LIDAR_MAST_POINTS) hole_z(p, 5, M3);
        // Top flange M3 mounting holes (matching lidar_plate)
        for (p = LIDAR_MAST_POINTS)
            translate([p[0], p[1], LIDAR_MAST_H - 14]) cylinder(d = M3, h = 15);
    }
}

// ---------- 16. Top LiDAR Deck Plate (qty 1; seated flush on lidar_mast at Z=160) ----------
module lidar_plate() {
    difference() {
        rounded_box(LIDAR_PLATE_W, LIDAR_PLATE_W, LIDAR_PLATE_T, 8, true);
        // Central cable exit bore
        hole_z([0, 0], LIDAR_PLATE_T, 22);
        // Four M3 mounting holes matching lidar_mast top flange
        for (p = LIDAR_MAST_POINTS) hole_z(p, LIDAR_PLATE_T, M3);
        // Modular 2D LiDAR / payload mounting grid (perimeter rings at +-30, +-40)
        for (x = [-40, -20, 0, 20, 40], y = [-40, -20, 0, 20, 40])
            if (max(abs(x), abs(y)) >= 30)
                hole_z([x, y], LIDAR_PLATE_T, M3);
    }
}

// ---------- 17. Front & Rear Bumpers (qty 2; mounted at true X ends +-165..+-180) ----------
// Local X = -15..0 is bumper wall; X = 0..+16 are rail-cap tabs resting on rail top Z=24.
module bumper() {
    difference() {
        union() {
            // Main impact beam spanning full frame width (clears tyres by 8 mm each side)
            translate([-BUMPER_T, -BUMPER_W / 2, 0])
                rounded_box(BUMPER_T, BUMPER_W, BUMPER_H, 4, false);
            // Twin top mounting tabs capping side_rail ends (Z=24..30)
            for (sy = [-1, 1]) {
                y0 = sy == 1 ? RAIL_INNER_Y : -RAIL_OUTER_Y;
                translate([-EPS, y0, RAIL_H])
                    cube([BUMPER_TAB_L + EPS, RAIL_W, BUMPER_H - RAIL_H]);
            }
        }
        // Four M4 vertical mounting holes (2 per rail side) matching side_rail ends
        for (sy = [-1, 1], dy = [-BUMPER_TAB_BOLT_DY, BUMPER_TAB_BOLT_DY])
            translate([BUMPER_TAB_BOLT_X, sy * RAIL_CENTER_Y + dy, RAIL_H - EPS])
                cylinder(d = M4, h = BUMPER_H - RAIL_H + 2 * EPS);
        // Two M4 vertical holes on top of beam for ToF bracket / rear accessory
        for (y = [-TOF_MOUNT_Y, TOF_MOUNT_Y])
            hole_z([-BUMPER_T / 2, y], BUMPER_H, M4);
    }
}

// Flipped upside down: continuous flat Z=30 top face lies on bed -> zero supports!
module bumper_print() { translate([0, 0, BUMPER_H]) rotate([180, 0, 0]) bumper(); }

// ---------- 18. Protective Side Body Panels (qty 2; center bay between wheels) ----------
// Local Y = 0..4 thickness, X = -57..+57, Z = 0..80 (placed at global Z = 4..84).
module side_panel() {
    r = 6;
    difference() {
        // Rounded XZ silhouette with exact 4 mm thickness along Y
        hull() for (xx = [-SIDE_PANEL_L / 2 + r, SIDE_PANEL_L / 2 - r],
                    zz = [r, SIDE_PANEL_H - r])
            translate([xx, 0, zz]) rotate([-90, 0, 0]) cylinder(r = r, h = SIDE_PANEL_T);
        // Two M4 horizontal mounting holes centered on side_rail (global Z=12 -> local Z=8)
        for (x = [-SIDE_PANEL_BOLT_X, SIDE_PANEL_BOLT_X])
            translate([x, -EPS, RAIL_H / 2 - SIDE_PANEL_Z0])
                rotate([-90, 0, 0]) cylinder(d = M4, h = SIDE_PANEL_T + 2 * EPS);
        // Passive airflow ventilation louver slots in upper battery bay
        for (x = [-30, 0, 30])
            translate([x, SIDE_PANEL_T / 2, 52])
                cube([18, SIDE_PANEL_T + 2 * EPS, 7], center = true);
    }
}

// Flat on bed (114 x 80 x 4 mm): prints completely support-free!
module side_panel_print() {
    translate([0, SIDE_PANEL_H / 2, 0]) rotate([90, 0, 0]) side_panel();
}

// ---------- Indexed Placed Assembly Components (0..31) ----------
// 0..1: side rails (-Y, +Y)
// 2..3: cross members (-X, +X)
// 4..7: 37D motor L-brackets (FL, RL, FR, RR)
// 8..11: 37D motor hardware envelopes (assembly visual only)
// 12..15: 100 mm wheels
// 16..19: 6 mm D-shaft wheel hubs
// 20: lower battery tray
// 21..24: 60 mm deck standoffs
// 25: upper electronics deck
// 26: Raspberry Pi 5 mount
// 27: ESP32-S3 mount
// 28: forward camera mount
// 29: forward 3x ToF bracket
// 30: LiDAR support mast
// 31: LiDAR top plate
// 32..33: front (-X) and rear (+X) bumpers
// 34..35: left (-Y) and right (+Y) side body panels
module assembly_component(i) {
    if (i == 0) translate([0, -RAIL_CENTER_Y, 0]) side_rail();
    else if (i == 1) translate([0, RAIL_CENTER_Y, 0]) side_rail();
    else if (i == 2) translate([-CROSS_X, 0, 0]) rotate([0, 0, 90]) cross_member();
    else if (i == 3) translate([CROSS_X, 0, 0]) rotate([0, 0, 90]) cross_member();
    else if (i >= 4 && i <= 19) {
        idx = (i - 4) % 4;
        sx = idx % 2 == 0 ? -1 : 1;
        sy = floor(idx / 2) == 0 ? -1 : 1;
        if (i <= 7) side_placement(sx, sy) motor_mount();
        else if (i <= 11) side_placement(sx, sy) motor_placeholder();
        else if (i <= 15) axle_placement(sx, sy) wheel();
        else axle_placement(sx, sy) wheel_hub();
    }
    else if (i == 20) translate([0, 0, CROSS_H]) battery_tray();
    else if (i >= 21 && i <= 24)
        translate([STAND_POINTS[i - 21][0], STAND_POINTS[i - 21][1], CROSS_H]) deck_standoff();
    else if (i == 25) translate([0, 0, DECK_Z]) electronics_tray();
    else if (i == 26) translate([PI5_POS[0], PI5_POS[1], DECK_Z + DECK_T]) pi5_mount();
    else if (i == 27) translate([ESP32_POS[0], ESP32_POS[1], DECK_Z + DECK_T]) esp32_mount();
    else if (i == 28) translate([CAMERA_POS[0], CAMERA_POS[1], DECK_Z + DECK_T]) camera_mount();
    else if (i == 29) translate([-(RAIL_L / 2 + BUMPER_T / 2), 0, BUMPER_H]) tof_bracket();
    else if (i == 30) translate([LIDAR_POS[0], LIDAR_POS[1], DECK_Z + DECK_T]) lidar_mast();
    else if (i == 31) translate([LIDAR_POS[0], LIDAR_POS[1], DECK_Z + DECK_T + LIDAR_MAST_H]) lidar_plate();
    else if (i == 32) translate([-RAIL_L / 2, 0, 0]) bumper();
    else if (i == 33) translate([RAIL_L / 2, 0, 0]) rotate([0, 0, 180]) bumper();
    else if (i == 34) translate([0, -RAIL_OUTER_Y, SIDE_PANEL_Z0]) mirror([0, 1, 0]) side_panel();
    else if (i == 35) translate([0, RAIL_OUTER_Y, SIDE_PANEL_Z0]) side_panel();
}

module assembly(show_motors = true, show_wheels = true, show_deck = true, show_panels = true) {
    for (i = [0 : 35])
        if ((show_motors || i < 8 || i > 11) &&
            (show_wheels || i < 12 || i > 19) &&
            (show_deck || i < 25 || i > 31) &&
            (show_panels || i < 34 || i > 35))
            color(i <= 3 ? "#b8bec6"            // aluminium frame rails & crossmembers
                : i <= 7 ? "#7c8691"            // aluminium motor L-brackets
                : i <= 11 ? "#c9cfd6"           // 37D motor envelopes
                : i <= 15 ? "#262a2e"           // 100 mm off-road tyres
                : i <= 19 ? "#d49b35"           // machined metal / anodized hubs
                : i == 20 ? "#d96b27"           // lower battery tray
                : i <= 24 ? "#9aa3ad"           // structural deck standoffs
                : i == 25 ? "#38414a"           // upper electronics deck
                : i == 26 ? "#2f855a"           // Pi 5 carrier
                : i == 27 ? "#2b6cb0"           // ESP32-S3 carrier
                : i == 28 || i == 29 ? "#e07a22"// forward camera & ToF brackets
                : i == 30 || i == 31 ? "#4a5568"// LiDAR mast & top deck plate
                : i <= 33 ? "#2d3748"           // front & rear bumpers
                : "#475569")                    // protective side panels
                assembly_component(i);
}

assembly();
