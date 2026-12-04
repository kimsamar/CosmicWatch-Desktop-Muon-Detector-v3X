// CosmicWatch v3X Complete Enclosure Kit (With Logo)
// --------------------------------------------------
// This script generates:
// 1. Accurate Faceplates (extruded directly from your DXF)
// 2. A matching Enclosure Box with ENGRAVED TEXT

/* [Render Selection] */
// Select which part to generate
part_to_render = "assembly"; // [faceplates: Faceplates (DXF), box: Enclosure Box, assembly: Assembly Preview]

/* [Decoration Settings] */
// Text to engrave on the box
custom_text = "CosmicWatch"; 
// Size of the text (Reduced to fit)
text_size = 6.5; 
// How deep to engrave (mm)
text_depth = 0.6;

/* [File Settings] */
// Ensure this filename matches your DXF exactly
dxf_filename = "faceplates_UD_printed.dxf";
// Adjust if DXF is in inches (use 25.4) or mm (use 1.0)
dxf_scale_factor = 1.0; 
faceplate_thickness = 3.0;

/* [Enclosure Dimensions] */
// Dimensions from Enclosures & Cases Inc PN 2506 PDF
box_length = 2.90 * 25.4;   // 2.9 inches extruded length
box_width  = 2.615 * 25.4;  // Width
box_height = 1.570 * 25.4;  // Height
corner_radius = 0.156 * 25.4;
wall_thickness = 2.0;       // Thickness of the printed box walls

// Mounting Hole Spacing (from PDF)
mount_x = 2.3332 * 25.4;
mount_y = 1.2741 * 25.4;
screw_hole_dia = 2.5; // Pilot hole for M3 screw

/* [Hidden] */
$fn = 60; // Smoothness of curves

// Logic to render the selected part
if (part_to_render == "faceplates") {
    render_faceplates();
} else if (part_to_render == "box") {
    render_box_with_logo();
} else {
    // Assembly View
    color("Teal") render_box_with_logo();
    color("DarkSlateGray") translate([0, 0, box_length/2]) render_faceplates();
    color("DarkSlateGray") translate([0, 0, -box_length/2 - faceplate_thickness]) render_faceplates();
}

module render_faceplates() {
    linear_extrude(height = faceplate_thickness) {
        scale([dxf_scale_factor, dxf_scale_factor, 1])
        import(dxf_filename);
    }
}

module render_box_with_logo() {
    difference() {
        // Start with the basic box
        render_basic_box();
        
        // Subtract the text (Engraving)
        // Position: Centered on the "Top" face 
        // Rotated 90 degrees to run along the length (like the original logo)
        translate([0, (box_height/2), 0]) // Move to the top wall
        rotate([90, 0, 180])              // Orient flat on wall
        rotate([0, 0, 90])                // Rotate text to run along length
        linear_extrude(height = wall_thickness + 1, center=true)
            text(custom_text, size=text_size, font="Arial:style=Bold", halign="center", valign="center");
    }
}

module render_basic_box() {
    difference() {
        // Outer Shell
        rounded_rect(box_width, box_height, box_length, corner_radius);
        
        // Inner Cavity
        translate([0, 0, -1])
        rounded_rect(box_width - (wall_thickness*2), box_height - (wall_thickness*2), box_length + 2, corner_radius - wall_thickness);
    }
    generate_bosses();
}

module generate_bosses() {
    boss_positions = [
        [mount_x/2, mount_y/2], [-mount_x/2, mount_y/2],
        [mount_x/2, -mount_y/2], [-mount_x/2, -mount_y/2]
    ];

    for (pos = boss_positions) {
        translate([pos[0], pos[1], -box_length/2]) {
            difference() {
                cylinder(h = box_length, r = 3.5, center = false);
                translate([0,0,-1])
                cylinder(h = box_length + 2, d = screw_hole_dia, center = false);
            }
        }
        // Connect boss to outer walls
        translate([pos[0], pos[1], 0])
            hull() {
                 translate([0,0,-box_length/2]) cylinder(h=box_length, r=3.5);
                 translate([sign(pos[0])*3, sign(pos[1])*3, -box_length/2]) cylinder(h=box_length, r=1);
            }
    }
}

module rounded_rect(w, h, l, r) {
    translate([0,0, -l/2])
    linear_extrude(height = l)
    offset(r = r)
    square([w - (2*r), h - (2*r)], center = true);
}

function sign(x) = (x > 0) ? 1 : ((x < 0) ? -1 : 0);