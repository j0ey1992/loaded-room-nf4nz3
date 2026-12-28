"""Moonmelon Market at night: a wall of glowing fridges under the shop's sign, a brick oven, the evening street behind tall windows, and a melon laid into a polished floor."""
from kit import *
from parts import *
import os

HEIGHT = 4.5
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
LAB = ('#e8503f', '#f2a63a', '#2f8f7a', '#f4d35e', '#3c6fb4', '#8a4fa3', '#f08a9c', '#7cc46a')


def text(s, size, depth, m, mw, align='CENTER'):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.extrude = depth / 2; c.align_x = align; c.align_y = 'CENTER'; c.space_character = 1.14
    c.bevel_depth = min(.012, depth / 5); c.bevel_resolution = 2; c.font = bpy.data.fonts.load(FONT, check_existing=True)
    o = bpy.data.objects.new('t', c); o.matrix_world = mw
    return add(o, m, smooth=False)


BACK = lambda x, z, y=-.5: T(x, -y, z, rx=pi / 2)               # on the right wall, facing the room
SIDE = lambda y, z, x=-.5: T(x, -y, z, rx=pi / 2, rz=pi / 2)    # on the left wall, facing the room


def terrazzo(name, base, chips, rough=.16):
    """Polished stone with chips of other colours in it."""
    m = mat(name, base, rough, coat=.6); nt = m.node_tree; n = nt.nodes; l = nt.links
    b = n['Principled BSDF']; g = n.new('ShaderNodeNewGeometry')
    mix = b.inputs['Base Color'].links[0].from_node; prev = None
    for i, (c, sc, th) in enumerate(chips):
        v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = sc; l.new(g.outputs['Position'], v.inputs['Vector'])
        r = n.new('ShaderNodeMath'); r.operation = 'LESS_THAN'; r.inputs[1].default_value = th; l.new(v.outputs['Distance'], r.inputs[0])
        k = n.new('ShaderNodeMix'); k.data_type = 'RGBA'; k.inputs['A'].default_value = lin(base); k.inputs['B'].default_value = lin(c); l.new(r.outputs[0], k.inputs['Factor'])
        if prev: l.new(prev, k.inputs['A'])
        prev = k.outputs['Result']
    l.new(prev, mix.inputs['A'])
    return m


def sector(cx, cy, r0, r1, a0, a1, z, h, m, N=64, edge=.004):
    P = [(r1 * math.cos(a0 + (a1 - a0) * i / N), r1 * math.sin(a0 + (a1 - a0) * i / N)) for i in range(N + 1)]
    if r0: P += [(r0 * math.cos(a1 - (a1 - a0) * i / N), r0 * math.sin(a1 - (a1 - a0) * i / N)) for i in range(N + 1)]
    elif a1 - a0 > 6.2: P = P[:-1]
    return extrude(P, h, cx, cy, z, m, edge=edge, seg=1)


def make():
    dark = mat('dark', '#17242a', .5)
    green = mat('tilegreen', '#1c5f4a', .16, coat=.7)
    green2 = mat('tilegreen2', '#237058', .16, coat=.7)
    deep = mat('deep', '#123c33', .5)
    cream = mat('plaster', '#f3dfb8', .8, bump=.15, scale=30)
    wood = mat('wood', '#7c4827', .4, kind='wood', coat=.25)
    brass = mat('brass', '#d8a048', .25, metal=.9)
    steel = mat('steel', '#c2ccd2', .3, metal=.8)
    white = mat('white', '#f7f2e6', .4, coat=.3)
    ink = mat('ink', '#20242c', .5)
    flesh = mat('flesh', '#e9493f', .3, coat=.5)
    rind = mat('rind', '#8fcf72', .3, coat=.5)
    warm = mat('warm', '#ffd694', emit=2.6)
    cool = mat('cool', '#d8f6ff', emit=2.4)

    # ---- floor: big cream and mint slabs, a green border with a brass line
    a = terrazzo('floorA', '#efe0c0', (('#d9a878', 11, .16), ('#7fa890', 9, .13), ('#c9695a', 7, .09)))
    b = terrazzo('floorB', '#cfdcc0', (('#8fb498', 11, .16), ('#f3e8cc', 9, .15), ('#c9695a', 7, .08)))
    e = terrazzo('floorE', '#1f5c49', (('#3f8a6c', 10, .16), ('#d9b070', 8, .09)))
    ca = terrazzo('cafeA', '#e2604f', (('#f3a08c', 10, .15), ('#f6e7c6', 8, .09)))
    cb = terrazzo('cafeB', '#f6e9cd', (('#e0a58c', 10, .14), ('#8fb498', 8, .1)))
    for x, y, z in floors():
        bx(x - .5, x + .5, y - .5, y + .5, z - .42, z - .02, dark, 0)
        edge = x in (0, W - 1) or y in (0, D - 1)
        if 12 <= x <= 14 + 1 and 4 <= y <= 8:
            for i in (0, 1):
                for j in (0, 1): bx(x - .496 + i * .5, x - .004 + i * .5, y - .496 + j * .5, y - .004 + j * .5, z - .05, z, (ca, cb)[(i + j) % 2], .006, seg=1)
        else:
            bx(x - .494, x + .494, y - .494, y + .494, z - .05, z, e if edge else (a, b)[(x + y) % 2], .008, seg=1)
    for y in (.52, D - 1.52): bx(.5, W - 1.5, y - .02, y + .02, 0, .004, brass, 0)
    bx(.5, .54, .5, D - 1.5, 0, .004, brass, 0); bx(W - 1.54, W - 1.5, .5, 3.5, 0, .004, brass, 0); bx(W - 1.54, W - 1.5, 8.5, D - 1.5, 0, .004, brass, 0)
    # a melon, five and a half steps across, laid into the floor round the fruit
    cx, cy = 9, -5; tau = 2 * pi
    mf = terrazzo('mf', '#e8503f', (('#f58a78', 9, .17), ('#c9352f', 7, .12)), .12)
    mw = terrazzo('mw', '#f3efc9', (('#cfe3a4', 9, .15),), .14)
    mg = terrazzo('mg', '#2c7a45', (('#6fb85c', 8, .18), ('#1d5633', 6, .14)), .14)
    sector(cx, cy, 0, 2.36, 0, tau, 0, .006, mf, 96); sector(cx, cy, 2.36, 2.52, 0, tau, 0, .007, mw, 96); sector(cx, cy, 2.52, 2.80, 0, tau, 0, .008, mg, 96)
    for r in (2.36, 2.52, 2.80): loop(r, .006, brass, .012, x=cx, y=cy)
    for i in range(20):
        t = i * tau / 20 + .16; r = 1.98 if i % 2 else 1.72
        P = [(.055 * math.cos(q) * (1 - .35 * math.sin(q)), .10 * math.sin(q)) for q in np.linspace(0, tau, 20)[:-1]]
        extrude(P, .006, cx + r * math.cos(t), cy + r * math.sin(t), .003, ink, edge=.002, rz=t - pi / 2, seg=1)
    # a coir mat at the door
    slab(1.5, 2.1, .03, .08, .42, -10, .0, mat('mat', '#7d5a38', .95, bump=1, scale=90), .01); ringline(outline(1.3, 1.9, .05)[::4], .012, mat('matline', '#e8d5a6', .8), .42, -10, .031)
    # the edge of the floor
    bx(-.5, W - .5, D - .5, D - .44, -.42, -.0, wood, .02); bx(W - .5, W - .44, -.5, D - .44, -.42, -.0, wood, .02)
    bx(-.5, W - .5, D - .47, D - .42, -.10, -.03, brass, .01); bx(W - .47, W - .42, -.5, D - .44, -.10, -.03, brass, .01)

    x1, y1, top = W - .5, D - .5, HEIGHT - .35

    # ---- right wall
    f0, f1, zb, zt = .55, 9.25, .22, 2.42                 # the fridges
    o0, o1 = 10.55, 15.05                                  # the bakery
    bx(-.86, x1, -1.25, -1.05, -.42, top, deep, .01)
    bx(-.86, f0, -1.05, -.5, -.42, top, cream, 0); bx(f1, o0, -1.05, -.5, -.42, top, cream, 0); bx(o1, x1, -1.05, -.5, -.42, top, cream, 0)
    bx(f0, f1, -1.05, -.5, zt + .02, top, cream, 0); bx(o0, o1, -1.05, -.5, 2.55, top, cream, 0); bx(f0, f1, -1.05, -.5, -.42, zb, dark, 0); bx(o0, o1, -1.05, -.5, -.42, .05, dark, 0)
    # fridges: a bright box, shelves of bottles, cartons and cheese, glass doors
    bx(f0, f1, -1.04, -1.01, zb, zt, mat('fback', '#e4f7fb', emit=.75), 0)
    bx(f0, f1, -1.01, -.55, zt - .08, zt, white, 0); n = 6; w = (f1 - f0) / n
    for i in range(n + 1): bx(f0 + i * w - .035, f0 + i * w + .035, -1.01, -.56, zb, zt, white, .008)
    zs = (.30, .82, 1.32, 1.82)
    for k, z in enumerate(zs):
        bx(f0, f1, -1.01, -.66, z - .035, z, white, .006); bx(f0, f1, -.67, -.64, z - .05, z + .025, steel, .004)
        for i in range(n):
            xx = f0 + i * w + .10; end = f0 + (i + 1) * w - .10
            while xx < end - .06:
                kind = R.choice('bbcmjy'); col = R.choice(LAB); run = R.randint(3, 5)
                for q in range(run):
                    if xx > end - .08: break
                    if kind == 'b':
                        lathe([(.045, 0), (.05, .01), (.05, .22), (.022, .32), (.02, .38), (.024, .385), (.024, .41)], xx + .05, .76, z, mat('btl' + col, col, .15, coat=.5), 16)
                        lathe([(.0515, .07), (.0515, .17)], xx + .05, .76, z, white, 16, cap=False); xx += .115
                    elif kind == 'c':
                        bx(xx, xx + .12, -.84, -.70, z, z + .28, mat('crt' + col, col, .5), .006, seg=1); bx(xx + .015, xx + .105, -.70, -.697, z + .08, z + .18, white, 0); extrude([(-.06, 0), (.06, 0), (0, .07)], .13, xx + .06, .835, z + .28, white, edge=.004, rx=pi / 2, seg=1); xx += .135
                    elif kind == 'm':
                        lathe([(.05, 0), (.055, .01), (.055, .20), (.03, .27), (.03, .31)], xx + .06, .76, z, white, 16); lathe([(.034, .29), (.034, .33)], xx + .06, .76, z, mat('btl' + col, col, .3), 14); xx += .125
                    elif kind == 'j':
                        for s in (0, 1): lathe([(.058, 0), (.05, .10), (.056, .105)], xx + .065, .76, z + s * .11, mat('crt' + col, col, .4), 16)
                        xx += .135
                    else:
                        sector(xx + .1, .76, 0, .1, .0, 2 * pi - (.9 if q % 2 else 0), z, .10, mat('cheese' + str(q % 2), ('#f2b632', '#f7dc8a')[q % 2], .5), 24); sector(xx + .1, .76, 0, .1, .0, 2 * pi - (.9 if q % 2 else 0), z + .11, .10, mat('cheese2', '#d9452f', .4), 24); xx += .22
                xx += .03
    for i in range(n):  # doors: a frame, a pane with a streak of light, a long brass handle
        xa, xb = f0 + i * w + .02, f0 + (i + 1) * w - .02
        for p in ((xa, xa + .06, zb + .02, zt - .02), (xb - .06, xb, zb + .02, zt - .02), (xa, xb, zb + .02, zb + .09), (xa, xb, zt - .09, zt - .02)): bx(p[0], p[1], -.53, -.47, p[2], p[3], ink, .012)
        s = 1 if i % 2 else 0; hx = xa + .11 if s else xb - .11
        tube([(hx, .47, .85), (hx, .41, .90), (hx, .41, 1.55), (hx, .47, 1.60)], .02, brass)
        q = xa + w * .30
        add(mesh([(q, .495, zb + .1), (q + .13, .495, zb + .1), (q + .62, .495, zt - .1), (q + .42, .495, zt - .1)], [(0, 1, 2, 3)]), mat('streak', '#ffffff', emit=.6, trans=.88))
        bx(xa + .1, xb - .1, -.60, -.57, zt - .13, zt - .10, cool, 0)
    # a green canopy with a scalloped edge over the fridges
    bx(f0 - .15, f1 + .15, -.52, -.22, zt + .02, zt + .16, wood, .03); bx(f0 - .13, f1 + .13, -.225, -.205, zt + .05, zt + .13, brass, .008); bx(f0, f1, -.40, -.36, zt - .0, zt + .022, cool, 0)
    board = mat('board', '#12382f', .35, coat=.4)
    for bw, bh, bxx, bz in ((8.5, 1.36, 4.95, 3.36), (3.3, .84, 12.8, 3.48)):  # dark boards, so that the letters read
        slab(bw, bh, .10, .25, 0, 0, 0, board, .03); Item.cur.objs[-1].matrix_world = Item.cur.m @ BACK(bxx, bz, -.49); ringline(outline(bw - .14, bh - .14, .2)[::3], .018, brass, 0, 0, 0); Item.cur.objs[-1].matrix_world = Item.cur.m @ BACK(bxx, bz, -.385)
    # the sign: a melon like a moon, and the name in lit letters
    mx, mz = 1.75, 3.46; nn = count()
    for r0, r1, h, m in ((0, .52, .10, mat('nflesh', '#ff5a4a', emit=.9)), (.52, .575, .11, mat('ncream', '#fff0c0', emit=1.0)), (.575, .66, .12, mat('ngreen', '#3fb45c', emit=.7))): sector(0, 0, r0, r1, pi, 2 * pi, 0, h, m, 40, .01)
    for q, k in ((.40, 5), (.2, 2)):
        for i in range(k): t = pi + pi * (i + .5) / k; egg(.022, .042, .03, q * math.cos(t), q * math.sin(t), .10, ink, Matrix.Rotation(t - pi / 2, 4, 'Z'))
    group(nn, BACK(mx, mz + .10, -.38) @ Matrix.Rotation(-.42, 4, 'Z'))
    for i, (sx, sz, r) in enumerate(((1.15, 3.12, .045), (2.45, 3.72, .035), (2.36, 3.02, .03))): o = ball(r, sx, .36, sz, mat('star', '#fff0c0', emit=2)); 
    text('MOONMELON', .84, .02, mat('letters', '#ffe9bd', emit=.95), BACK(5.8, 3.50, -.37))
    text('MARKET', .31, .02, mat('letters2', '#ff6a55', emit=1.0), BACK(5.8, 2.94, -.37))
    for s in (-1, 1): tube([(5.8 + s * 1.05, .37, 2.94), (5.8 + s * 2.8, .37, 2.94)], .02, mat('ngreen', '#4fc46a', emit=.95))

    # bakery: an arch of brick, a fire, racks of bread
    bx(o0, o1, -1.05, -1.02, .05, 2.55, wood, 0); mid = (o0 + o1) / 2
    br = [mat('brick%d' % i, c, .75, bump=.4, scale=40) for i, c in enumerate(('#a8492f', '#b9573a', '#94402b', '#c4694a'))]
    bx(mid - 1.02, mid + 1.02, -1.02, -.56, .05, 2.55, mat('mortar', '#d9b48c', .9), 0)
    z = .06; row = 0
    while z < 2.5:
        x = mid - 1.02 - (.14 if row % 2 else 0)
        while x < mid + 1.02:
            xa, xb = max(x, mid - 1.02), min(x + .27, mid + 1.02); xm = (xa + xb) / 2; ym = z + .06
            inside = abs(xm - mid) < .66 and .86 < ym and (ym < 1.25 or math.hypot(xm - mid, ym - 1.25) < .72)
            if xb - xa > .03 and not inside: bx(xa, xb, -.58, -.51, z, z + .115, R.choice(br), .012, seg=2)
            x += .285
        z += .13; row += 1
    P = [(-.56, 0), (.56, 0)] + [(.56 * math.cos(q), .36 + .56 * math.sin(q)) for q in np.linspace(0, pi, 30)]
    extrude(P, .05, mid, .60, .90, mat('hole', '#1a0d0a', .9), edge=0, rx=pi / 2)
    extrude([(x * .9, y * .9 + .02) for x, y in P], .02, mid, .54, .90, mat('ember', '#ff7a2a', emit=1.1), edge=0, rx=pi / 2)
    for i in range(9):  # flames, each a pointed leaf of light
        h = (.30, .46, .38, .62, .52, .66, .40, .48, .28)[i]; fx = mid - .40 + i * .10
        Q = [(-.075, 0), (.075, 0), (.085, h * .3), (.03, h * .7), (.015 * (-1) ** i, h), (-.05, h * .6), (-.085, h * .25)]
        extrude(Q, .012, fx, .515 - .006 * (i % 3), .92, mat('fl%d' % (i % 3), ('#ffb02e', '#ffe07a', '#ff8a24')[i % 3], emit=(2.6, 3.4, 2)[i % 3]), edge=.004, rx=pi / 2, seg=1)
    for i in range(3): o = tube([(mid - .38 + i * .22, .47, .95 + .03 * i), (mid - .02 + i * .2, .45, .98)], .05, mat('log', '#5a3220', .9, bump=.6))
    for i in range(15):  # the arch stones
        t = pi * (i + .5) / 15; o = box(.13, .12, .20, 0, 0, -.1, br[i % 4] if i % 2 else mat('keystone', '#e3c493', .7, bump=.3), .018); o.matrix_world = Item.cur.m @ BACK(mid + .66 * math.cos(t), 1.26 + .66 * math.sin(t), -.47) @ Matrix.Rotation(t - pi / 2, 4, 'Z') @ Matrix.Rotation(-pi / 2, 4, 'X') @ T(0, 0, 0)
    bx(mid - .85, mid + .85, -.58, -.30, .80, .90, mat('ledge', '#e3c493', .5, bump=.2), .025)
    bx(mid - .5, mid + .5, -.56, -.47, .22, .62, ink, .03); tube([(mid - .25, .42, .42), (mid + .25, .42, .42)], .022, brass)
    for s in (-1, 1):  # racks
        xa, xb = (o0 + .06, mid - 1.08) if s < 0 else (mid + 1.08, o1 - .06)
        for z in (.36, .86, 1.36, 1.86):
            bx(xa, xb, -1.02, -.58, z - .04, z, wood, .01); bx(xa, xb, -.60, -.56, z - .06, z + .05, brass, .008); bx(xa, xb, -1.02, -.99, z + .38, z + .41, warm, 0); x = xa + .13
            while x < xb - .08:
                c = R.choice(('#c98138', '#b86c2e', '#dc9c4e', '#a35a28')); crust = mat('cr' + c, c, .5, vary=.25, scale=40, coat=.2)
                if R.random() < .5: egg(.12, .20, .10, x, .80, z + .09, crust); [egg(.07, .012, .012, x, .74 + j * .07, z + .175, mat('flour', '#f6dfae', .8), Matrix.Rotation(.4, 4, 'Z')) for j in range(3)]
                else: [egg(.055, .25, .05, x - .05 + j * .09, .82, z + .06 + .03 * j, crust) for j in range(2)]
                x += .26
        for xq in (xa, xb): bx(xq - .03, xq + .03, -1.02, -.54, .05, 2.5, wood, .012)
    # striped awning over the bakery
    N = 15; aw = (o1 - o0 + .3) / N
    for i in range(N):
        m = mat('awA', '#ea5546', .75, bump=.2) if i % 2 else mat('awB', '#fbf0d8', .75, bump=.2); xa = o0 - .15 + i * aw; xb = xa + aw; pr = [(.47, 2.92), (.22, 2.82), (.02, 2.68), (-.06, 2.55)]
        V = [(x, y, z) for y, z in pr for x in (xa, xb)]; add(mesh(V, [(k * 2, k * 2 + 2, k * 2 + 3, k * 2 + 1)[::-1] for k in range(3)]), m).modifiers.new('s', 'SOLIDIFY').thickness = .02
        sc = [(-aw / 2, 0), (-aw / 2, -.08)] + [(-aw / 2 * math.cos(q), -.08 - .09 * math.sin(q)) for q in np.linspace(0, pi, 10)[1:-1]] + [(aw / 2, -.08), (aw / 2, 0)]; extrude(sc[::1], .02, xa + aw / 2, -.055, 2.56, m, edge=.003, rx=pi / 2, seg=1)
    text('BAKERY', .56, .02, M['letters'], BACK(mid, 3.48, -.37))

    # ---- left wall: the street at night behind tall windows, then the sliding door
    bx(-1.05, -.86, -1.25, y1, -.42, top, deep, .01)
    wins = [(.55, 2.95), (3.15, 5.55), (5.75, 8.15)]; door = (8.85, 11.15); lo, hi = .95, 3.55
    segs = [(-.95, wins[0][0]), (2.95, 3.15), (5.55, 5.75), (8.15, door[0]), (door[1], y1)]
    for p, q in segs: bx(-.86, -.5, p, q, -.42, top, cream, 0)
    for p, q in wins: bx(-.86, -.5, p, q, hi, top, cream, 0); bx(-.86, -.5, p, q, -.42, lo, cream, 0)
    bx(-.86, -.5, door[0], door[1], 2.75, top, cream, 0)
    skyA = mat('skyA', '#2b2a63', emit=.9); skyB = mat('skyB', '#6a4b9a', emit=.9); skyC = mat('skyC', '#d9738a', emit=.9); skyD = mat('skyD', '#f3a673', emit=.9)
    def night(p, q, z0, z1):
        cuts = [(-1, 1.45, skyD), (1.45, 1.95, skyC), (1.95, 2.6, skyB), (2.6, 9, skyA)]
        for za, zb_, m in cuts:
            u, v = max(za, z0), min(zb_, z1)
            if v > u: bx(-.855, -.85, p, q, u, v, m, 0)
    for p, q in wins: night(p, q, lo, hi)
    night(*door, 0, 2.75)
    # moon, clouds, houses
    sector(0, 0, 0, .50, 0, 2 * pi, 0, .01, mat('moon', '#fff3cf', emit=2.0), 48).matrix_world = Item.cur.m @ SIDE(3.85, 2.42, -.848); [setattr(sector(0, 0, 0, r, 0, 2 * pi, 0, .01, mat('crater', '#f0d99a', emit=1.5), 24), 'matrix_world', Item.cur.m @ SIDE(3.85 + a_, 2.42 + b_, -.84)) for a_, b_, r in ((.18, .12, .09), (-.15, -.1, .12), (.05, -.28, .06))]
    q = random.Random(4); y = .3
    while y < 11.3:
        w_ = q.uniform(.55, 1.0); h = q.uniform(1.35, 2.0); m = mat('town%d' % q.randrange(3), ('#262a66', '#35327a', '#1d2150')[q.randrange(3)], .9); bx(-.835, -.82, y, y + w_, 0, h, m, 0)
        if q.random() < .5: extrude([(-w_ / 2, 0), (w_ / 2, 0), (0, .3)], .02, 0, 0, 0, m, edge=0).matrix_world = Item.cur.m @ SIDE(y + w_ / 2, h, -.838)
        for i in range(int(w_ / .2)):
            for j in range(int(h / .28)):
                if q.random() < .45: bx(-.818, -.812, y + .06 + i * .2, y + .16 + i * .2, .15 + j * .28, .30 + j * .28, mat('win%d' % (i % 2), ('#ffd27a', '#ffb35c')[i % 2], emit=1.5), 0)
        y += w_ + q.uniform(-.08, .1)
    for s in range(26): yy = q.uniform(.5, 8.2); zz = q.uniform(2.7, 3.5); (abs(yy - 3.85) > .6) and bx(-.848, -.843, yy, yy + .03, zz, zz + .03, mat('star', '#fff0c0', emit=2), 0)
    # window frames, sills with herbs, a scalloped blind
    for p, q_ in wins:
        for yy in (p, (p + q_) / 2, q_): bx(-.66, -.46, yy - .05, yy + .05, lo, hi, green, .015)
        for zz in (lo, 2.75, hi): bx(-.66, -.46, p - .05, q_ + .05, zz - .05, zz + .05, green, .015)
        add(mesh([(-.55, -(p + .5), lo), (-.55, -(p + .9), lo), (-.55, -(p + 1.7), hi), (-.55, -(p + 1.25), hi)], [(0, 1, 2, 3)]), mat('streak', '#ffffff', emit=.6, trans=.88))
        bx(-.60, -.28, p - .12, q_ + .12, lo - .10, lo - .02, wood, .025); N = 8; sw = (q_ - p + .2) / N
        for i in range(N):
            m = mat('awA', '#ea5546') if (i % 2) else mat('awB', '#fbf0d8'); c = p - .1 + (i + .5) * sw; sc = [(-sw / 2, 0), (-sw / 2, -.30)] + [(-sw / 2 * math.cos(t), -.30 - .11 * math.sin(t)) for t in np.linspace(0, pi, 10)[1:-1]] + [(sw / 2, -.30), (sw / 2, 0)]
            extrude(sc, .03, 0, 0, 0, m, edge=.004, seg=1).matrix_world = Item.cur.m @ SIDE(c, hi + .12, -.44)
        tube([(-.41, -(p - .14), hi + .12), (-.41, -(q_ + .14), hi + .12)], .035, brass)
    # herb pots on the sill nearest the door
    for i in range(4):
        yy = 6.1 + i * .55; lathe([(.07, 0), (.10, .15), (.11, .16), (.10, .17)], -.38, -yy, lo - .02, mat('potc%d' % (i % 2), ('#c8643f', '#f3dfb8')[i % 2], .5), 24); V, F, C = [], [], []; cloud(V, F, C, -.38, -yy, lo + .27, .14, .13, (('#2f7a3c', '#63b354'), ('#4b9a48', '#9fd66b')), mat('core', '#1d5030', .9), random.Random(i), L=(.05, .08), dens=1500, wide=.4); coloured(V, F, C, mat('leafc', rough=.5, attr=True), smooth=False)
    # sliding door
    d0, d1 = door; dm = (d0 + d1) / 2
    for yy in (d0, d1): bx(-.70, -.42, yy - .09, yy + .09, 0, 2.75, green, .025)
    bx(-.70, -.38, d0 - .12, d1 + .12, 2.66, 3.06, green, .035); bx(-.39, -.37, d0 + .0, d1 - .0, 2.70, 2.73, warm, 0); text('OPEN LATE', .25, .02, M['letters'], SIDE(dm, 2.88, -.36))
    for p, q_ in ((d0 + .08, dm - .28), (dm + .28, d1 - .08)):
        for a_, b_, c_, d_ in ((p, p + .06, .03, 2.66), (q_ - .06, q_, .03, 2.66), (p, q_, .03, .14), (p, q_, 2.56, 2.66)): bx(-.62, -.54, a_, b_, c_, d_, brass, .01)
        add(mesh([(-.58, -p, .1), (-.58, -q_, .1), (-.58, -q_, 2.6), (-.58, -p, 2.6)], [(0, 1, 2, 3)]), mat('pane', '#d9f2f5', .05, trans=.88)); sector(0, 0, 0, .15, 0, 2 * pi, 0, .015, flesh, 32).matrix_world = Item.cur.m @ SIDE((p + q_) / 2, 1.35, -.56)
        sector(0, 0, .15, .19, 0, 2 * pi, 0, .015, green, 32).matrix_world = Item.cur.m @ SIDE((p + q_) / 2, 1.35, -.56)
    # a chalk board and a clock beside the door
    bx(-.52, -.44, 11.65, 13.05, 1.05, 2.35, wood, .03); bx(-.45, -.43, 11.75, 12.95, 1.15, 2.25, mat('chalk', '#22302c', .9), 0); ck = mat('ck', '#f4efdc', .9); ck2 = mat('ck2', '#ff9a86', .9)
    text('TONIGHT', .22, .01, ck2, SIDE(12.35, 2.06, -.425)); text('2 melons\nfor 1', .24, .01, ck, SIDE(12.35, 1.66, -.425)); sector(0, 0, 0, .13, pi, 2 * pi, 0, .01, ck2, 20).matrix_world = Item.cur.m @ SIDE(12.35, 1.38, -.43)
    disc(.42, .08, 0, 0, 0, brass, .025, seg=60); Item.cur.objs[-1].matrix_world = SIDE(12.35, 3.02, -.5); disc(.36, .03, 0, 0, 0, white, .008, seg=60); Item.cur.objs[-1].matrix_world = SIDE(12.35, 3.02, -.44)
    for i in range(12): t = i * pi / 6; o = box(.025, .07, .012, 0, 0, 0, ink, .002, seg=1); o.matrix_world = Item.cur.m @ SIDE(12.35, 3.02, -.405) @ Matrix.Rotation(t, 4, 'Z') @ T(0, .29, 0)
    for t, L, w_ in ((-.35, .18, .035), (.95, .27, .024)): o = box(w_, L, .012, 0, 0, 0, flesh if L > .2 else ink, .003, seg=1); o.matrix_world = Item.cur.m @ SIDE(12.35, 3.02, -.395) @ Matrix.Rotation(t, 4, 'Z') @ T(0, L / 2 - .03, 0)

    # ---- glazed tiles along the foot of both walls, a rail, a cap with hidden light
    def tiles(along, p, q, z1=.92):
        s = .235; k = int((q - p) / s); s = (q - p) / k; rows = 4; hz = z1 / rows
        for i in range(k):
            for j in range(rows):
                m = green if R.random() < .72 else green2; a_, b_ = p + i * s + .006, p + (i + 1) * s - .006
                bx(a_, b_, -.5, -.47, j * hz + .006, (j + 1) * hz - .006, m, .012, seg=2) if along == 'x' else bx(-.5, -.47, a_, b_, j * hz + .006, (j + 1) * hz - .006, m, .012, seg=2)
        bx(p, q, -.5, -.44, z1, z1 + .07, wood, .015) if along == 'x' else bx(-.5, -.44, p, q, z1, z1 + .07, wood, .015)
    tiles('x', -.5, f0 - .02); tiles('x', f1 + .02, o0 - .02); tiles('x', o1 + .02, x1); tiles('y', -.47, door[0] - .1, .82); tiles('y', door[1] + .1, y1)
    bx(f0, f1, -.52, -.45, 0, zb, green, .02)
    for i in range(24): xx = f0 + .2 + i * (f1 - f0 - .4) / 23; bx(xx - .1, xx + .1, -.455, -.445, .07, .10, ink, 0)
    for xx in (f0 - .02, f1 + .02): bx(xx - .07, xx + .07, -.55, -.40, 0, zt + .1, wood, .02)
    for xx in (o0 - .02, o1 + .02): bx(xx - .07, xx + .07, -.55, -.40, 0, 2.62, wood, .02)
    cap = mat('cap', '#143d34', .35, coat=.4); bx(-1.08, -.40, -1.28, y1 + .04, top, top + .2, cap, .03); bx(-.41, x1 + .04, -1.28, -.40, top, top + .199, cap, .03); bx(-.42, -.40, -.4, y1, top + .03, top + .07, brass, 0); bx(-.4, x1, -.42, -.40, top + .03, top + .07, brass, 0)
    bx(-.5, -.45, -.42, y1 - .06, top - .06, top - .015, warm, 0); bx(-.42, x1 - .06, -.5, -.45, top - .06, top - .015, warm, 0)
    bx(-1.05, -.5, y1 - .001, y1 + .03, -.42, top, cap, .01); bx(x1 - .001, x1 + .03, -1.25, -.5, -.42, top, cap, .01)

    # ---- light: even and warm, cool out of the fridges, orange from the oven
    studio(strength=.72)
    for i in range(3): area((f0 + (i + .5) * (f1 - f0) / 3, -.42, 1.7), (f0 + (i + .5) * (f1 - f0) / 3, 2.2, 0), 2.6, 1.6, 75, '#c4f0ff')
    lamp(mid, .1, 1.3, 60, '#ff9a48', .25); area((mid, 0, 2.5), (mid, 1.8, 0), 3.6, .6, 70, '#ffd49a')
    for s in range(3): lamp(3.6 + s * 2.3, .15, 3.3, 8, '#ffd0a8', .3)
    lamp(1.75, .2, 3.35, 12, '#ff8a78', .3)
    area((-.42, 10, 2.5), (1.6, 10, 0), 2, .5, 45, '#ffd49a')
    area((14, 6.5, 5), (14, 6.5, 0), 2.2, 2.2, 130, '#ffcf96'); area((9, 5, 6), (9, 5, 0), 2.6, 2.6, 150, '#fff0d8')
