"""Generate the two Adafruit PID 5545 host assemblies using CadQuery 2.8."""

from pathlib import Path

import cadquery as cq

OUTPUT = Path(__file__).resolve().parents[1] / "Adafruit.3dshapes"
PITCH = 2.54
BOARD_THICKNESS = 1.60
BLACK = cq.Color(0.12, 0.12, 0.13)
GOLD = cq.Color(0.82, 0.63, 0.24)
PCB = cq.Color(0.09, 0.13, 0.17)
CREAM = cq.Color(0.85, 0.80, 0.68)


def box(x, y, base, width, depth, height):
    return cq.Workplane("XY").box(width, depth, height, centered=(True, True, False)).translate((x, y, base))


def cylinder(x, y, z, radius, height):
    return cq.Workplane("XY").circle(radius).extrude(height).translate((x, y, z))


def build(socketed):
    mounting = "Socketed" if socketed else "Soldered"
    name = f"PCF8574_5545_{mounting}"
    assembly = cq.Assembly(name=name)
    gap = 2.54 + (8.50 if socketed else 0)
    top = gap + BOARD_THICKNESS
    board = box(6.35, 6.35, gap, 25.40, 17.78, BOARD_THICKNESS).edges("|Z").fillet(2.54)
    # Model coordinates are viewed from above, with JP1 pin 1 at the origin.
    for x in (-3.81, 16.51):
        board = board.cut(cylinder(x, 0, gap, 1.25, BOARD_THICKNESS))
    for row, count, first_x, y, upward in (("JP1", 6, 0, 0, False), ("JP3", 10, -5.08, 12.70, True)):
        center = first_x + (count - 1) * PITCH / 2
        collar_z = top if upward else gap - PITCH
        collar = box(center, y, collar_z, count * PITCH, PITCH, PITCH)
        for i in range(count):
            x = first_x + i * PITCH
            number = count - i if upward else i + 1
            board = board.cut(cylinder(x, y, gap, 0.50, BOARD_THICKNESS))
            for face, z in (("upper", top), ("lower", gap - 0.035)):
                ring = cq.Workplane("XY").circle(0.889).circle(0.50).extrude(0.035).translate((x, y, z))
                assembly.add(ring, name=f"{row}_{number}_{face}_land", color=GOLD)
            if upward:
                low, high = top - 3, top + PITCH + 6
            else:
                low = collar_z - 6 if socketed else -3
                high = gap + 3
            pin = box(x, y, low, 0.64, 0.64, high - low)
            collar = collar.cut(pin)
            assembly.add(pin, name=f"{row}_pin_{number}", color=GOLD)
        assembly.add(collar, name=row + "_collar", color=BLACK)
    if socketed:
        socket = box(6.35, 0, 0, 15.24, 2.54, 8.50)
        for i in range(6):
            x = i * PITCH
            socket = socket.cut(box(x, 0, 1, 0.90, 0.90, 7.50))
            assembly.add(box(x, 0, -3, 0.64, 0.64, 3), name=f"Socket_tail_{i + 1}", color=GOLD)
        assembly.add(socket, name="Host_socket", color=BLACK)
    assembly.add(board, name="Breakout_PCB", color=PCB)
    assembly.add(box(5.842, 6.35, top, 4.5, 3.5, 1.0), name="PCF8574", color=BLACK)
    for label, x, direction in (("left", -3.683, -1), ("right", 16.383, 1)):
        body = box(x, 6.35, top, 4.4, 6.0, 2.95)
        opening = box(x + direction * 0.8, 6.35, top + 0.45, 3.8, 4.55, 1.90)
        assembly.add(body.cut(opening), name="STEMMA_QT_" + label, color=CREAM)
    for label, x, y, w, d in (("C3", 1.778, 3.302, 2, 1.25), ("C1", 11.176, 3.429, 1.6, 0.8),
                               ("R3", 1.27, 6.35, 1.6, 3.2), ("R1", 11.43, 6.604, 1.6, 3.2),
                               ("D1", -2.794, 10.033, 0.8, 1.6)):
        assembly.add(box(x, y, top, w, d, 0.7), name=label, color=CREAM if label.startswith("C") else BLACK)
    assembly.export(str(OUTPUT / (name + ".step")))


if __name__ == "__main__":
    for has_socket in (False, True):
        build(has_socket)
