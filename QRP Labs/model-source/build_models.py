"""Rebuild the QRP Labs module STEP assemblies with CadQuery 2.8.0."""

import argparse
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import cadquery as cq


LIBRARY = Path(__file__).resolve().parents[1]
GPS_REVISION = "5d5c3b164aac680d77f5344524c13cce5232724a"
GPS_REFERENCE = "WsprryPico Synth Shield/wsprrypico-synth-shield.3dshapes/QLG3_GPS_UndersideHeader.step"
GPS_HEIGHT = 18.0975
HEADER_Y = 2.69875
GPS_MIDPLANE = 11.04 + 1.6 / 2
GOLD = cq.Color(0.78, 0.58, 0.16)
BLACK = cq.Color(0.09, 0.09, 0.10)


def export(directory, name, components):
    assembly = cq.Assembly(name=name)
    for label, shape, color in components:
        if not shape.isValid() or shape.Volume() <= 0:
            raise ValueError(f"Invalid solid in {name}: {label}")
        assembly.add(shape, name=label, color=color)
    assembly.export(str(directory / f"{name}.step"))


def turn_board_over(shape):
    axis = (0, GPS_HEIGHT / 2, GPS_MIDPLANE)
    return shape.rotate(axis, (1, *axis[1:]), 180)


def soldered_gps(components, pins_side, sma_side):
    """Two directly soldered boards. Dimensions below are nominal host design choices."""
    if sma_side == pins_side:
        gap = 10.16  # 8.50 mm host-facing SMA body
    elif pins_side == "Top":
        gap = 3.81  # 2.50 mm host-facing receiver
    else:
        gap = 2.54  # header collar seated on the host
    result = []
    for label, shape, color in components:
        if label.startswith(("provisional_M3_spacer", "provisional_screw_head", "KiCad_standard_PinSocket")):
            continue
        if label != "KiCad_standard_PinHeader_contacts":
            result.append((label, shape.translate((0, 0, gap - 11.04)), color))
    header_y = GPS_HEIGHT - HEADER_Y if pins_side == "Top" else HEADER_Y
    for i in range(5):
        x = 7.14375 + i * 2.54
        # Pin spans the board gap with 3 mm beyond each facing PCB surface.
        contact = box(x - 0.32, header_y - 0.32, -3, 0.64, 0.64, gap + 6)
        result.append((f"Solder_pin_{i + 1}", contact, GOLD))
    return result


def gps_parts(reference):
    """Keep the socket, male header, spacers and screw heads oriented toward their mating parts."""
    components = list(cq.Assembly.load(str(reference)))
    if len(components) != 24:
        raise ValueError("Expected the 24-component QLG3 reference assembly")
    for sma_side, pins_side in [
        ("Top", "Top"), ("Top", "Bottom"), ("Bottom", "Top"),
        ("Bottom", "Bottom"), (None, "Bottom"),
    ]:
        connector = f"SMA{sma_side}" if sma_side else "NoSMA"
        name = f"QLG3_{connector}_Pins{pins_side}"
        two_posts, single_post = [], []
        for shape, path, location, color in components:
            label = path.split("/")[-1]
            shape = shape.moved(location)
            spacer_or_screw = label.startswith(("provisional_M3_spacer", "provisional_screw_head"))
            if label == "provisional_M3_spacer_2":
                # Present a flat to pin 1 before translating the post to its installed row.
                center = shape.Center()
                shape = shape.rotate((center.x, center.y, 0), (center.x, center.y, 1), 30)
            if "SMA" in label:
                if sma_side is None:
                    continue
                if sma_side == pins_side:
                    shape = turn_board_over(shape)
                label = label.removeprefix("top_")
            elif pins_side == "Top":
                if spacer_or_screw or label.startswith("KiCad_standard"):
                    # Translate contact hardware to its mirrored row, retaining its Z orientation.
                    distance = GPS_HEIGHT - 2 * HEADER_Y
                    if spacer_or_screw and label.endswith("_1"):
                        distance = -distance
                    shape = shape.translate((0, distance, 0))
                else:
                    shape = turn_board_over(shape)
            part = (label, shape, color)
            two_posts.append(part)
            if not (spacer_or_screw and label.endswith("_1")):
                single_post.append(part)
        yield name, two_posts
        yield f"{name}_SinglePost", single_post
        yield f"{name}_Soldered_NoPosts", soldered_gps(two_posts, pins_side, sma_side)


def box(x, y, z, width, length, height):
    return cq.Solid.makeBox(width, length, height, cq.Vector(x, y, z))


def synthesizer_parts(edge_sma, socket):
    # The model origin is pin 1. STEP +Y points toward the CLK0 end of the PCB.
    thickness, standoff = 1.60, 2.54
    top = standoff + thickness
    pcb = box(-2.54, -30.48, standoff, 25.40, 33.02, thickness)
    parts = []
    for row, x in enumerate((0, 20.32), 1):
        strip = box(x - 1.27, -24.13, 0, 2.54, 25.4, standoff)
        for index in range(10):
            y = -2.54 * index
            pin = box(x - 0.32, y - 0.32, -3, 0.64, 0.64, 8.5)
            strip = strip.cut(pin)
            bore = cq.Solid.makeCylinder(0.5, thickness, cq.Vector(x, y, standoff))
            pcb = pcb.cut(bore)
            pad = cq.Workplane("XY").workplane(offset=top).center(x, y).circle(0.85).circle(0.5).extrude(0.035)
            parts.append((f"Header_{row}_contact_{index + 1}", pin, GOLD))
            parts.append((f"Header_{row}_land_{index + 1}", pad.val(), GOLD))
        parts.append((f"Header_{row}_insulator", strip, BLACK))
    parts.append(("Synthesizer_PCB_envelope", pcb, cq.Color(0.08, 0.32, 0.16)))

    # Approximate package centers read from the page 3 Rev6 placement drawing.
    # In the 1100-pixel-high page rendering pin 1 is at (579,514), pitch 34.4 px.
    def drawing_center(px, py):
        return (py - 514) * 2.54 / 34.4, (px - 579) * 2.54 / 34.4

    def package(label, px, py, width, length, height, color):
        x, y = drawing_center(px, py)
        parts.append((label, box(x - width / 2, y - length / 2, top, width, length, height), color))

    package("IC2_regulator_tab", 290, 578, 6.4, 5.9, 0.4, cq.Color(0.65, 0.66, 0.64))
    package("IC2_regulator_body", 302, 578, 6.5, 6.0, 2.3, BLACK)
    package("IC1_MS5351M_body", 501, 675, 3, 3, 1, BLACK)
    for label, px in [("Q1", 385), ("Q2", 304)]:
        package(label, px, 724, 2.9, 1.3, 1.05, BLACK)
    for label, px, py in [
        ("R1", 365, 757), ("R2", 292, 757), ("R3", 346, 721), ("R4", 287, 685),
        ("C1", 384, 575), ("C2", 450, 756), ("C4", 281, 640),
    ]:
        color = BLACK if label.startswith("R") else cq.Color(0.53, 0.39, 0.24)
        package(label, px, py, 0.8, 1.6, 0.6, color)
    for label, px, py in [("CLK0", 585, 651), ("CLK1", 193, 565), ("CLK2", 193, 736)]:
        x, y = drawing_center(px, py)
        for index, offset in enumerate((-4.0, 0, 4.0), 1):
            land = box(x + offset - 0.52, y - 2.0, top, 1.04, 4.0, 0.035)
            parts.append((f"{label}_land_{index}", land, GOLD))

    # The example Amphenol footprint has its board edge at X=2.54 and launches toward +X.
    connector = cq.importers.importStep(str(edge_sma)).val()
    connector = connector.rotate((0, 0, 0), (0, 0, 1), 90).translate((10.16, 0, top))
    socket_solid = cq.importers.importStep(str(socket)).val()
    socket_body = box(-1.27, -24.13, 0, 2.54, 25.40, 8.5)
    socket_pins = socket_solid.cut(socket_body)
    socket_plastic = socket_solid.intersect(socket_body)
    for population in ("NoSMA", "CLK0_EdgeSMA"):
        fitted = list(parts)
        if population == "CLK0_EdgeSMA":
            fitted.append(("CLK0_edge_launch_SMA", connector, GOLD))
        yield f"Si5351A_Synthesizer_Rev6_{population}_Soldered", fitted
        socketed = []
        for label, shape, color in fitted:
            if "_contact_" in label:
                # A plug's 6 mm mating pin enters the socket below its 2.54 mm collar.
                row, index = (int(number) for number in (label.split("_")[1], label.split("_")[3]))
                x, y = (row - 1) * 20.32, -(index - 1) * 2.54
                shape = box(x - 0.32, y - 0.32, -6, 0.64, 0.64, 6 + 2.54 + 3)
            socketed.append((label, shape.translate((0, 0, 8.5)), color))
        for row, x in enumerate((0, 20.32), 1):
            socketed.append((f"Socket_{row}_body", socket_plastic.translate((x, 0, 0)), BLACK))
            socketed.append((f"Socket_{row}_contacts", socket_pins.translate((x, 0, 0)), GOLD))
        yield f"Si5351A_Synthesizer_Rev6_{population}_Socketed", socketed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--edge-sma-step", type=Path, required=True, help="KiCad SMA_Amphenol_132289_EdgeMount.step")
    parser.add_argument("--socket-step", type=Path, help="KiCad PinSocket_1x10_P2.54mm_Vertical.step")
    parser.add_argument("--gps-step", type=Path, help="original two-post QLG3 assembly (defaults to repository history)")
    parser.add_argument("--output", type=Path, default=LIBRARY / "QRP_Labs.3dshapes")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temp:
        reference = args.gps_step
        if reference is None:
            reference = Path(temp) / "QLG3.step"
            source = subprocess.check_output(["git", "-C", str(LIBRARY), "show", f"{GPS_REVISION}:{GPS_REFERENCE}"])
            reference.write_bytes(source)
        for name, components in gps_parts(reference):
            export(args.output, name, components)
        socket = args.socket_step or (args.edge_sma_step.parent.parent / "Connector_PinSocket_2.54mm.3dshapes" / "PinSocket_1x10_P2.54mm_Vertical.step")
        for name, components in synthesizer_parts(args.edge_sma_step, socket):
            export(args.output, name, components)


if __name__ == "__main__":
    main()
