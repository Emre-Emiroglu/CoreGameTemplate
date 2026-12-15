#!/usr/bin/env python3
"""GameStudioKit local placeholder generator (Python 3.8+, standard library only).

Makes simple, usable placeholder assets so a prototype stays playable without any paid provider:

  sprite       PNG shape on a transparent background
  icon         PNG shape on a rounded-square plate
  spritesheet  PNG strip of N frames (pulse, bob or spin)
  texture      tileable PNG (checker, stripes, noise, grid)
  model        Wavefront OBJ + MTL primitive (cube, sphere, cylinder, plane, cone)
  sfx          WAV sound effect from a preset (click, coin, jump, hit, explosion, powerup, fail, blip, whoosh)
  music        WAV loop (chord arpeggio over a bass line)

Every command prints one JSON line: {"kind", "files", "params"}. The same arguments and --seed always give
the same file. Run `placeholder.py <kind> --help` for the options of a kind.
"""

import argparse
import json
import math
import os
import random
import struct
import sys
import wave
import zlib

# ---------------------------------------------------------------- helpers


def parse_color(text):
    text = text.lstrip("#")
    if len(text) not in (6, 8):
        raise argparse.ArgumentTypeError("colour must be RRGGBB or RRGGBBAA")
    values = [int(text[i:i + 2], 16) for i in range(0, len(text), 2)]
    if len(values) == 3:
        values.append(255)
    return tuple(values)


def parse_size(text):
    if "x" in text:
        w, h = text.lower().split("x", 1)
        return int(w), int(h)
    return int(text), int(text)


def write_png(path, width, height, pixels):
    """pixels: bytearray of RGBA rows (width * height * 4)."""
    raw = bytearray()
    stride = width * 4
    for y in range(height):
        raw.append(0)
        raw.extend(pixels[y * stride:(y + 1) * stride])

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def blend(pixels, width, x, y, color, coverage):
    if coverage <= 0:
        return
    i = (y * width + x) * 4
    a = color[3] / 255.0 * min(1.0, coverage)
    da = pixels[i + 3] / 255.0
    out_a = a + da * (1 - a)
    if out_a <= 0:
        return
    for c in range(3):
        pixels[i + c] = int(round((color[c] * a + pixels[i + c] * da * (1 - a)) / out_a))
    pixels[i + 3] = int(round(out_a * 255))


def shape_distance(shape, px, py, radius, angle=0.0):
    """Signed distance (negative inside) from a shape centred at the origin."""
    if angle:
        ca, sa = math.cos(-angle), math.sin(-angle)
        px, py = px * ca - py * sa, px * sa + py * ca
    if shape == "circle":
        return math.hypot(px, py) - radius
    if shape == "square":
        dx, dy = abs(px) - radius * 0.85, abs(py) - radius * 0.85
        outside = math.hypot(max(dx, 0), max(dy, 0))
        return outside + min(max(dx, dy), 0)
    if shape == "diamond":
        return (abs(px) + abs(py) - radius) / math.sqrt(2)
    if shape in ("triangle", "star", "hexagon"):
        sides = {"triangle": 3, "hexagon": 6, "star": 5}[shape]
        theta = math.atan2(px, -py)
        dist = math.hypot(px, py)
        if shape == "star":
            sector = 2 * math.pi / sides
            local = (theta % sector) - sector / 2
            # star: interpolate between outer and inner radius
            t = abs(local) / (sector / 2)
            edge = radius * (0.45 + 0.55 * (1 - t) ** 1.6)
            return dist - edge
        sector = 2 * math.pi / sides
        local = (theta % sector) - sector / 2
        apothem = radius * math.cos(math.pi / sides)
        return dist * math.cos(local) - apothem
    raise ValueError("unknown shape " + shape)


def draw_shape(pixels, width, height, cx, cy, shape, radius, color, outline, outline_px, angle=0.0):
    x0, x1 = max(0, int(cx - radius - outline_px - 2)), min(width, int(cx + radius + outline_px + 3))
    y0, y1 = max(0, int(cy - radius - outline_px - 2)), min(height, int(cy + radius + outline_px + 3))
    for y in range(y0, y1):
        for x in range(x0, x1):
            d = shape_distance(shape, x + 0.5 - cx, y + 0.5 - cy, radius, angle)
            if outline_px > 0:
                blend(pixels, width, x, y, outline, 0.5 - (d - outline_px))
            fill = color
            if d < 0:
                # simple top-light shading for readability
                shade = 1.0 + 0.18 * max(-1.0, min(1.0, -(y + 0.5 - cy) / max(radius, 1)))
                fill = (min(255, int(color[0] * shade)), min(255, int(color[1] * shade)),
                        min(255, int(color[2] * shade)), color[3])
            blend(pixels, width, x, y, fill, 0.5 - d)


def palette(seed, count):
    rng = random.Random(seed)
    base = rng.random()
    colors = []
    for i in range(count):
        h = (base + i / max(count, 1)) % 1.0
        colors.append(hsv(h, 0.65, 0.95))
    return colors


def hsv(h, s, v):
    i = int(h * 6) % 6
    f = h * 6 - int(h * 6)
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    r, g, b = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)][i]
    return int(r * 255), int(g * 255), int(b * 255), 255


def ensure_dir(path):
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)


# ---------------------------------------------------------------- images


def cmd_sprite(a, plate=False):
    w, h = a.size
    pixels = bytearray(w * h * 4)
    color = a.color or palette(a.seed, 1)[0]
    if plate:
        plate_color = a.plate or (40, 44, 52, 255)
        r = min(w, h) / 2 - 1
        for y in range(h):
            for x in range(w):
                dx = max(abs(x + 0.5 - w / 2) - (r - r * 0.3), 0)
                dy = max(abs(y + 0.5 - h / 2) - (r - r * 0.3), 0)
                d = math.hypot(dx, dy) - r * 0.3
                blend(pixels, w, x, y, plate_color, 0.5 - d)
        radius = min(w, h) * 0.30
    else:
        radius = min(w, h) * 0.42
    outline_px = max(1, round(min(w, h) / 48)) if a.outline_color[3] else 0
    draw_shape(pixels, w, h, w / 2, h / 2, a.shape, radius, color, a.outline_color, outline_px)
    ensure_dir(a.out)
    write_png(a.out, w, h, pixels)
    return [a.out]


def cmd_spritesheet(a):
    fw, fh = a.size
    n = a.frames
    cols = min(n, a.columns or n)
    rows = (n + cols - 1) // cols
    w, h = fw * cols, fh * rows
    pixels = bytearray(w * h * 4)
    color = a.color or palette(a.seed, 1)[0]
    outline_px = max(1, round(min(fw, fh) / 48)) if a.outline_color[3] else 0
    for f in range(n):
        t = f / n
        cx = (f % cols) * fw + fw / 2
        cy = (f // cols) * fh + fh / 2
        radius = min(fw, fh) * 0.36
        angle = 0.0
        if a.motion == "pulse":
            radius *= 1 + 0.12 * math.sin(2 * math.pi * t)
        elif a.motion == "bob":
            cy -= min(fw, fh) * 0.08 * abs(math.sin(math.pi * t))
        elif a.motion == "spin":
            angle = 2 * math.pi * t
        draw_shape(pixels, w, h, cx, cy, a.shape, radius, color, a.outline_color, outline_px, angle)
    ensure_dir(a.out)
    write_png(a.out, w, h, pixels)
    return [a.out]


def cmd_texture(a):
    w, h = a.size
    pixels = bytearray(w * h * 4)
    c1 = a.color or (180, 180, 180, 255)
    c2 = a.color2 or tuple(int(v * 0.7) for v in c1[:3]) + (255,)
    rng = random.Random(a.seed)
    cell = max(1, a.cell)
    # value noise on a tileable lattice
    gw, gh = max(1, w // cell), max(1, h // cell)
    lattice = [[rng.random() for _ in range(gw)] for _ in range(gh)]

    def noise(x, y):
        fx, fy = x / cell, y / cell
        x0, y0 = int(fx) % gw, int(fy) % gh
        x1, y1 = (x0 + 1) % gw, (y0 + 1) % gh
        sx, sy = fx - int(fx), fy - int(fy)
        sx, sy = sx * sx * (3 - 2 * sx), sy * sy * (3 - 2 * sy)
        top = lattice[y0][x0] * (1 - sx) + lattice[y0][x1] * sx
        bottom = lattice[y1][x0] * (1 - sx) + lattice[y1][x1] * sx
        return top * (1 - sy) + bottom * sy

    for y in range(h):
        for x in range(w):
            if a.pattern == "checker":
                t = 1.0 if ((x // cell) + (y // cell)) % 2 else 0.0
            elif a.pattern == "stripes":
                t = 1.0 if (x // cell) % 2 else 0.0
            elif a.pattern == "grid":
                t = 1.0 if (x % cell == 0 or y % cell == 0) else 0.0
            else:
                t = noise(x, y)
            i = (y * w + x) * 4
            for c in range(3):
                pixels[i + c] = int(c1[c] * (1 - t) + c2[c] * t)
            pixels[i + 3] = 255
    ensure_dir(a.out)
    write_png(a.out, w, h, pixels)
    return [a.out]


# ---------------------------------------------------------------- models


def cmd_model(a):
    s = a.scale
    verts, faces = [], []
    seg = max(3, a.segments)
    if a.primitive == "cube":
        h = s / 2
        verts = [(x, y, z) for x in (-h, h) for y in (-h, h) for z in (-h, h)]
        quads = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        faces = [q for q in quads]
    elif a.primitive == "plane":
        h = s / 2
        verts = [(-h, 0, -h), (h, 0, -h), (h, 0, h), (-h, 0, h)]
        faces = [(0, 3, 2, 1)]
    elif a.primitive == "sphere":
        rings = seg // 2
        r = s / 2
        verts.append((0, r, 0))
        for i in range(1, rings):
            phi = math.pi * i / rings
            for j in range(seg):
                th = 2 * math.pi * j / seg
                verts.append((r * math.sin(phi) * math.cos(th), r * math.cos(phi), r * math.sin(phi) * math.sin(th)))
        verts.append((0, -r, 0))
        bottom = len(verts) - 1
        for j in range(seg):
            faces.append((0, 1 + (j + 1) % seg, 1 + j))
        for i in range(rings - 2):
            for j in range(seg):
                a0 = 1 + i * seg + j
                a1 = 1 + i * seg + (j + 1) % seg
                b0, b1 = a0 + seg, a1 + seg
                faces.append((a0, a1, b1, b0))
        last = 1 + (rings - 2) * seg
        for j in range(seg):
            faces.append((bottom, last + j, last + (j + 1) % seg))
    elif a.primitive in ("cylinder", "cone"):
        r, h = s / 2, s / 2
        for j in range(seg):
            th = 2 * math.pi * j / seg
            verts.append((r * math.cos(th), -h, r * math.sin(th)))
        if a.primitive == "cylinder":
            for j in range(seg):
                th = 2 * math.pi * j / seg
                verts.append((r * math.cos(th), h, r * math.sin(th)))
            for j in range(seg):
                faces.append((j, seg + j, seg + (j + 1) % seg, (j + 1) % seg))
            faces.append(tuple(range(seg, 2 * seg)))
        else:
            verts.append((0, h, 0))
            apex = len(verts) - 1
            for j in range(seg):
                faces.append((j, apex, (j + 1) % seg))
        faces.append(tuple(reversed(range(seg))))
    base = os.path.splitext(a.out)[0]
    mtl_path = base + ".mtl"
    name = os.path.basename(base)
    color = a.color or palette(a.seed, 1)[0]
    ensure_dir(a.out)
    with open(mtl_path, "w") as f:
        f.write("newmtl {}\nKd {:.3f} {:.3f} {:.3f}\nd 1.0\n".format(name, *(c / 255 for c in color[:3])))
    with open(a.out, "w") as f:
        f.write("# GameStudioKit placeholder {} ({})\nmtllib {}\no {}\nusemtl {}\n".format(
            a.primitive, s, os.path.basename(mtl_path), name, name))
        for v in verts:
            f.write("v {:.5f} {:.5f} {:.5f}\n".format(*v))
        for face in faces:
            f.write("f " + " ".join(str(i + 1) for i in face) + "\n")
    return [a.out, mtl_path]


# ---------------------------------------------------------------- audio

RATE = 44100


def write_wav(path, samples, volume):
    peak = max(1e-9, max(abs(s) for s in samples))
    scale = volume / peak
    ensure_dir(path)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, s * scale)) * 32767)) for s in samples))


def osc(kind, phase, rng):
    if kind == "sine":
        return math.sin(2 * math.pi * phase)
    if kind == "square":
        return 1.0 if (phase % 1.0) < 0.5 else -1.0
    if kind == "saw":
        return 2.0 * (phase % 1.0) - 1.0
    if kind == "triangle":
        return 4.0 * abs((phase % 1.0) - 0.5) - 1.0
    return rng.uniform(-1, 1)


SFX = {
    # wave, start Hz, end Hz, duration s, attack s, vibrato Hz, second step (ratio, at)
    "click": ("square", 1200, 900, 0.05, 0.001, 0, None),
    "blip": ("square", 660, 660, 0.09, 0.002, 0, None),
    "coin": ("square", 988, 988, 0.28, 0.002, 0, (1.335, 0.07)),
    "jump": ("square", 300, 720, 0.25, 0.005, 0, None),
    "powerup": ("triangle", 330, 990, 0.55, 0.01, 12, None),
    "fail": ("saw", 440, 110, 0.6, 0.01, 6, None),
    "hit": ("noise", 0, 0, 0.18, 0.001, 0, None),
    "explosion": ("noise", 0, 0, 0.9, 0.002, 0, None),
    "whoosh": ("noise", 0, 0, 0.45, 0.15, 0, None),
}


def cmd_sfx(a):
    kind, f0, f1, dur, attack, vib, step = SFX[a.preset]
    dur *= a.length
    rng = random.Random(a.seed)
    n = int(RATE * dur)
    out, phase, low = [], 0.0, 0.0
    for i in range(n):
        t = i / RATE
        p = t / dur
        freq = (f0 + (f1 - f0) * p) * a.pitch
        if step and t >= step[1] * a.length:
            freq *= step[0]
        if vib:
            freq *= 1 + 0.03 * math.sin(2 * math.pi * vib * t)
        phase += freq / RATE
        s = osc(kind, phase, rng)
        if kind == "noise":
            # low-pass the noise; explosions darker over time
            cutoff = 0.5 if a.preset == "hit" else (0.25 * (1 - p) + 0.02)
            if a.preset == "whoosh":
                cutoff = 0.05 + 0.25 * math.sin(math.pi * p)
            low += cutoff * (s - low)
            s = low
        env = min(1.0, t / max(attack, 1e-4)) * (1 - p) ** (1.5 if kind != "noise" else 2.2)
        out.append(s * env)
    write_wav(a.out, out, a.volume)
    return [a.out]


NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def midi_freq(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def cmd_music(a):
    root = 48 + NOTE[a.key[0].upper()] + (1 if a.key[1:2] == "#" else 0)
    minor = a.mode == "minor"
    scale = [0, 2, 3, 5, 7, 8, 10] if minor else [0, 2, 4, 5, 7, 9, 11]
    progression = [0, 5, 3, 4] if minor else [0, 4, 5, 3]  # scale degrees
    beat = 60.0 / a.bpm
    bar = beat * 4
    total = int(RATE * bar * a.bars)
    out = [0.0] * total
    rng = random.Random(a.seed)

    def add_note(start, length, midi, wave_kind, gain):
        f = midi_freq(midi)
        s0, n = int(start * RATE), int(length * RATE)
        phase = 0.0
        for i in range(n):
            if s0 + i >= total:
                break
            t = i / RATE
            env = min(1.0, t / 0.01) * math.exp(-3.0 * t / length)
            phase += f / RATE
            out[s0 + i] += osc(wave_kind, phase, rng) * env * gain

    for b in range(a.bars):
        degree = progression[b % len(progression)]
        chord = [scale[(degree + k) % 7] + 12 * ((degree + k) // 7) for k in (0, 2, 4)]
        start = b * bar
        add_note(start, bar * 0.95, root - 12 + chord[0], "triangle", 0.5)
        for s in range(8):
            note = chord[s % 3] + 12 * (1 if s % 4 == 3 else 0)
            add_note(start + s * beat / 2, beat / 2 * 0.9, root + 12 + note, a.lead, 0.25)
    write_wav(a.out, out, a.volume)
    return [a.out]


# ---------------------------------------------------------------- cli


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="kind", required=True)

    def common(p, ext):
        p.add_argument("--out", required=True, help="output file (" + ext + ")")
        p.add_argument("--seed", type=int, default=1)

    for name in ("sprite", "icon"):
        p = sub.add_parser(name)
        common(p, ".png")
        p.add_argument("--size", type=parse_size, default=(128, 128), help="N or WxH")
        p.add_argument("--shape", default="circle", choices=["circle", "square", "diamond", "triangle", "hexagon", "star"])
        p.add_argument("--color", type=parse_color)
        p.add_argument("--outline-color", type=parse_color, default=(20, 20, 24, 255))
        if name == "icon":
            p.add_argument("--plate", type=parse_color)
    p = sub.add_parser("spritesheet")
    common(p, ".png")
    p.add_argument("--size", type=parse_size, default=(64, 64), help="frame size, N or WxH")
    p.add_argument("--frames", type=int, default=8)
    p.add_argument("--columns", type=int, default=0, help="0 = one row")
    p.add_argument("--motion", default="pulse", choices=["pulse", "bob", "spin"])
    p.add_argument("--shape", default="circle", choices=["circle", "square", "diamond", "triangle", "hexagon", "star"])
    p.add_argument("--color", type=parse_color)
    p.add_argument("--outline-color", type=parse_color, default=(20, 20, 24, 255))
    p = sub.add_parser("texture")
    common(p, ".png")
    p.add_argument("--size", type=parse_size, default=(256, 256))
    p.add_argument("--pattern", default="noise", choices=["noise", "checker", "stripes", "grid"])
    p.add_argument("--cell", type=int, default=32)
    p.add_argument("--color", type=parse_color)
    p.add_argument("--color2", type=parse_color)
    p = sub.add_parser("model")
    common(p, ".obj")
    p.add_argument("--primitive", default="cube", choices=["cube", "sphere", "cylinder", "plane", "cone"])
    p.add_argument("--scale", type=float, default=1.0, help="size in metres")
    p.add_argument("--segments", type=int, default=16)
    p.add_argument("--color", type=parse_color)
    p = sub.add_parser("sfx")
    common(p, ".wav")
    p.add_argument("--preset", default="blip", choices=sorted(SFX))
    p.add_argument("--pitch", type=float, default=1.0)
    p.add_argument("--length", type=float, default=1.0, help="duration multiplier")
    p.add_argument("--volume", type=float, default=0.8)
    p = sub.add_parser("music")
    common(p, ".wav")
    p.add_argument("--bpm", type=int, default=110)
    p.add_argument("--bars", type=int, default=8)
    p.add_argument("--key", default="C")
    p.add_argument("--mode", default="major", choices=["major", "minor"])
    p.add_argument("--lead", default="square", choices=["sine", "square", "triangle", "saw"])
    p.add_argument("--volume", type=float, default=0.7)

    a = parser.parse_args(argv)
    handlers = {
        "sprite": cmd_sprite, "icon": lambda x: cmd_sprite(x, plate=True), "spritesheet": cmd_spritesheet,
        "texture": cmd_texture, "model": cmd_model, "sfx": cmd_sfx, "music": cmd_music,
    }
    files = handlers[a.kind](a)
    params = {k: v for k, v in vars(a).items() if k not in ("out",)}
    print(json.dumps({"kind": a.kind, "provider": "local", "files": files, "params": params}, default=list))
    return 0


if __name__ == "__main__":
    sys.exit(main())
