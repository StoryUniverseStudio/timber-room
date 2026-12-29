"""Where every board of the room goes, and how it follows the controls. Imported by build.py. Sizes are in metres."""
import math, random
from mathutils import Matrix, Vector
NAME = 'Timber room'
from live import Live, control, frame, least, number


from live import choose, derive, most, when_less, whole
# The room is centred on zero, with the floor at Z = 0. The street is towards +Y, and the fireplace is on the left, at -X.
W = control('Width', 'W', 4.90, 4.2, 6.0, tip='Along the street wall, inside'); D = control('Depth', 'D', 4.30, 3.2, 5.5, tip='From the street wall to the back wall, inside'); H = control('Height', 'H', 2.40, 2.2, 2.7, tip='From the floor to the ceiling boards. The beams hang below'); THICK = control('Wall thickness', 'T', .13, .11, .30)
BOARD_W = control('Board width', 'B', .24, .20, .34, tip='About how wide the wall, floor and ceiling boards are'); SPACE = control('Beam spacing', 'S', .74, .50, 1.2, tip='About how far apart the beams are')
DOOR_X = control('Door position', 'P', -1.50, -2.4, 2.4, tip='Along the street wall. The windows are to its right'); DOOR_W = control('Door width', 'E', .86, .70, 1.1); DOOR_H = control('Door height', 'G', 1.90, 1.6, 2.2, tip='It stops below the beams'); OPEN = control('Door open', 'A', 0., 0., math.radians(110), 'ANGLE')
WIN_1 = control('Window 1 position', 'Q', .15, -2.4, 2.4, tip='It is kept clear of the door'); WIN_2 = control('Window 2 position', 'R', 1.45, -2.4, 2.4, tip='It is kept clear of the first window'); SILL = control('Window height', 'Z', .68, .40, 1.3, tip='From the floor to the sill')
ACROSS = control('Panes across', 'N', 3, 2, 4); UPPER = control('Rows above', 'U', 3, 1, 4, tip='In the upper sash'); LOWER = control('Rows below', 'L', 2, 1, 4, tip='In the lower sash'); PANE_W = control('Pane width', 'X', .197, .15, .26); PANE_H = control('Pane height', 'Y', .248, .18, .36); RAISE_1 = control('Raise window 1', 'I', 0., 0., 1.5); RAISE_2 = control('Raise window 2', 'J', 0., 0., 1.5)
FIRE_Y = control('Fireplace position', 'F', 0., -1.5, 1.5, tip='Along the left wall'); MORTAR = control('Mortar depth', 'M', .019, 0., .045, tip='How far the mortar sits behind the face of the stones')
BIGGEST = dict(W=6.0, D=5.5); NARROWEST = .20   # these say how many spare boards to keep
BEAM_W, BEAM_H = .125, .150
BREAST_W, BREAST_D, HEARTH_D = 1.70, .50, .44      # the fireplace's own sizes. They have to match stone-fireplace
SASH = dict(side=.045, bar=.018, meet=.032, top=.045, bottom=.070, gap=.0025)   # these have to match sash-window
w, d = derive('half_w', W / 2), derive('half_d', D / 2)
low = derive('low', LOWER * PANE_H + (LOWER - 1) * SASH['bar'] + SASH['bottom'] + SASH['meet']); up = derive('up', UPPER * PANE_H + (UPPER - 1) * SASH['bar'] + SASH['meet'] + SASH['top'])
win_w = derive('win_w', ACROSS * PANE_W + (ACROSS - 1) * SASH['bar'] + 2 * SASH['side'] + 2 * SASH['gap']); win_h = derive('win_h', low + up - SASH['meet'] + SASH['gap'])
sill = derive('sill', most(.16, least(SILL, H - BEAM_H - .110 - win_h))); door_h = derive('door_h', least(DOOR_H, H - BEAM_H - .135)); STEP = .015   # the threshold stands a little above the floor
door_x = derive('door_x', least(most(DOOR_X, -w + DOOR_W / 2 + .17), w - DOOR_W / 2 - .17 - 2 * win_w - .56)); gap = .125
win_1 = derive('win_1', least(most(WIN_1, door_x + DOOR_W / 2 + win_w / 2 + .24), w - 1.5 * win_w - .45)); win_2 = derive('win_2', least(most(WIN_2, win_1 + win_w + .27), w - win_w / 2 - .18))
swing = derive('swing', when_less(door_x - DOOR_W / 2, -w + BREAST_D + HEARTH_D + .16, DOOR_W, .14))   # keeps the hearth clear of the door when it opens
fire_y = derive('fire_y', most(least(FIRE_Y, d - BREAST_W / 2 - swing), -d + BREAST_W / 2 + .14))
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
pane = {'Panes across': ACROSS, 'Rows above': UPPER, 'Rows below': LOWER, 'Pane width': PANE_W, 'Pane height': PANE_H, 'Wall thickness': THICK}
FITTED = {   # name: file, collection, which wall it belongs to, where, and its controls
    'door': ('plank-door/Plank door', 'Plank door', 'front wall', frame(X, Y, (door_x, d + THICK / 2, STEP)), {'Width': DOOR_W, 'Height': door_h, 'Wall thickness': THICK, 'Open': OPEN}),
    'window 1': ('sash-window/Sash window', 'Sash window', 'front wall', frame(X, Y, (win_1, d + THICK / 2, sill)), dict(pane, Raise=RAISE_1)),
    'window 2': ('sash-window/Sash window', 'Sash window', 'front wall', frame(X, Y, (win_2, d + THICK / 2, sill)), dict(pane, Raise=RAISE_2)),
    'fireplace': ('stone-fireplace/Stone fireplace', 'Stone fireplace', 'left wall', frame(Y, (-1, 0, 0), (-w, fire_y, 0.)), {'Mortar depth': MORTAR})}
MOVING = []
MATERIALS = {'wood-pine-aged/Aged pine': ['Worn pine', 'Worn pine end grain', 'Weathered pine', 'Weathered pine end grain'], 'wood-oak/Oak wood': ['Oak', 'Oak end grain'], 'forged-iron/Forged iron': ['Forged iron'], 'limewash/Limewash': ['Limewash', 'Limewashed pine', 'Limewashed pine end grain']}
GROUPS = {'wooden-board/Wooden board': ['Wooden board'], 'metal-fastener/Metal fastener': ['Metal fastener']}


def pieces():
    out = []; R = random.Random(9); count = {}; V = Vector
    def add(name, home, **k): count[name] = count.get(name, 0) + 1; out.append(dict(name=f'{name} {count[name]}', home=home, **k)); return out[-1]
    def wood(name, home, length, width, thick, x, y, at, seed, mat='Worn pine', show=None, nominal=None, detail=None, **k):
        p = add(name, home, group='Wooden board', set=dict(dict(Length=length, Width=width, Thickness=thick, Seed=seed, Edge_radius=.0025, Edge_wear=.6, Tool_marks=.6, Warp=.05), **k), mat={'Wood': mat, 'End grain': mat + ' end grain'}, at=frame(x, y, at), detail=detail)
        if show is not None: p['show'] = show
        if nominal: p['nominal'] = nominal
    def nail(name, home, x, y, at, mat, show, k): add(name, home, group='Metal fastener', set=dict(Length=.05, Size_1=.012, Shaft_width=.004, Seed=k % 5 + 1), mat={'Metal': mat}, at=frame(x, y, at), show=show)
    def on(o, along, u, z): return [a + b * u for a, b in zip(o, along)][:2] + [o[2] + z]   # a place on a surface
    def bay(tag, name, home, o, along, normal, a, b, z0, z1, biggest, thick, mat, pitch=None, narrowest=NARROWEST, upright=True, rows=(), tight=.0012, nails=None, seeds=4, detail=None, shown=1, **k):
        """Fills from a to b with boards standing side by side. The number of boards follows the size of the bay, and spare ones are hidden."""
        pitch = pitch or BOARD_W; size = derive(tag + '_size', b - a); n = derive(tag + '_n', most(1, whole(size / pitch))); start = derive(tag + '_from', a); foot = derive(tag + '_z0', z0); length = derive(tag + '_len', z1 - z0); slots = max(1, math.floor(biggest / narrowest + .5)); J = [0.] + [R.uniform(-.13, .13) for _ in range(slots)]; edges = [0.] + [derive(f'{tag}_{i}', choose(i, n, size * (i + J[i]) / n, size)) for i in range(1, slots)] + [size]
        up_ = V(Z) if upright else V((0, 1, 0)) if abs(along[0]) else V((1, 0, 0))
        for i in range(slots):
            e0, e1 = edges[i], edges[i + 1]; wide = e1 - e0 - tight; mid = start + (e0 + e1) / 2; showing = choose(i, n, shown, 0); flip = 1 if R.random() < .5 else -1; x = up_ * flip; seed = i % seeds + 1; nominal = min((.18, .22, .27, .33, .41, .50, .60), key=lambda q: abs(math.log(max(number(wide), .02) / q)))
            at = on(o, along, mid, foot + length / 2) if upright else on(o, along, mid, 0.)
            if not upright: at = [(foot + length / 2) if up_[c] else at[c] for c in range(3)]
            at = [q - normal[c] * (thick / 2 + (.0 if R.random() < .5 else .0012)) for c, q in enumerate(at)]
            wood(name, home, length - .003, wide, thick, x, V(normal).cross(x), at, 100 + seed, mat, showing, nominal, detail, **k)
            for j, (row, on_) in enumerate(rows):
                for side in (-1, 1):
                    u = mid + side * (wide * .29) + R.uniform(-.005, .005); zz = row + R.uniform(-.006, .006); q = on(o, along, u, zz) if upright else [zz if up_[c] else v for c, v in enumerate(on(o, along, u, 0.))]
                    q = [v + normal[c] * .0004 for c, v in enumerate(q)]; t = R.uniform(0, 6.28); e = V(along) * math.cos(t) + V(normal).cross(V(along)) * math.sin(t); nail(nails[0], home, e, V(normal).cross(e), q, nails[1], choose(i, n, on_, 0) if isinstance(on_, Live) else showing, R.randrange(5))
    LW = 'Limewashed pine'; inn, tk = .047, .025; heads = ('wall nail', 'Limewash'); top = H - .002
    dw, ww = DOOR_W / 2 + .040, win_w / 2 + .032; dtop, wtop, wbot = STEP + door_h + .042, sill + win_h + .032, sill - .066
    big = BIGGEST['W'], BIGGEST['D']
    # the street wall: whole boards between the openings, and short ones over and under them
    front = dict(o=(0., d, 0.), along=V(X), normal=V((0, -1, 0))); full = [(.21, 1), (H * .5, 1), (H - .19, 1)]
    spans = [('f1', -w + inn, door_x - dw, 2.4), ('f2', door_x + dw, win_1 - ww, 2.4), ('f3', win_1 + ww, win_2 - ww, 2.4), ('f4', win_2 + ww, w - inn, 2.4)]; holes = [('door', door_x - dw, door_x + dw, None, dtop, 1.2), ('win1', win_1 - ww, win_1 + ww, wbot, wtop, 1.25), ('win2', win_2 - ww, win_2 + ww, wbot, wtop, 1.25)]
    for t, a, b, most_ in spans: bay(t, 'wall board', 'front wall', **front, a=a, b=b, z0=.002, z1=top, biggest=most_, thick=tk, mat=LW, Point_spacing=3.5, rows=full, nails=heads)
    for t, a, b, lo, hi, most_ in holes:
        bay(t + '_over', 'short wall board', 'front wall', **front, a=a, b=b, z0=hi, z1=top, biggest=most_, thick=tk, mat=LW, Point_spacing=3.5, seeds=3, nails=heads)
        if lo is not None: bay(t + '_under', 'short wall board', 'front wall', **front, a=a, b=b, z0=.002, z1=lo, biggest=most_, thick=tk, mat=LW, Point_spacing=3.5, seeds=3, rows=[(.21, when_less(.30, wbot, 1, 0)), (sill - .17, when_less(.42, wbot, 1, 0))], nails=heads)
    # the other walls
    left = dict(o=(-w, 0., 0.), along=V(Y), normal=V(X)); right = dict(o=(w, 0., 0.), along=V(Y), normal=V((-1, 0, 0))); back = dict(o=(0., -d, 0.), along=V(X), normal=V(Y)); half = BREAST_W / 2
    bay('l1', 'wall board', 'left wall', **left, a=-d + inn, b=fire_y - half + .012, z0=.002, z1=top, biggest=big[1] - 1.7, thick=tk, mat=LW, Point_spacing=3.5, rows=full, nails=heads); bay('l2', 'wall board', 'left wall', **left, a=fire_y + half - .012, b=d - inn, z0=.002, z1=top, biggest=big[1] - 1.7, thick=tk, mat=LW, Point_spacing=3.5, rows=full, nails=heads)
    bay('r', 'wall board', 'right wall', **right, a=-d + inn, b=d - inn, z0=.002, z1=top, biggest=big[1], thick=tk, mat=LW, Point_spacing=3.5, rows=full, nails=heads); bay('b', 'wall board', 'back wall', **back, a=-w + inn, b=w - inn, z0=.002, z1=top, biggest=big[0], thick=tk, mat=LW, Point_spacing=3.5, rows=full, nails=heads)
    # the outside boards. Their joints fall in different places from the ones inside
    o_ = dict(thick=tk, mat='Weathered pine', pitch=.31, narrowest=.27, detail='Standard', seeds=3, Tool_marks=.8, Edge_wear=.8, Knocks=.6, tight=.002); W2, D2 = w + THICK, d + THICK
    street = dict(o=(0., d + THICK - tk - .0015, 0.), along=V(X), normal=V((0, -1, 0)))
    for t, a, b, most_ in [('f1', -W2, door_x - dw, 2.6), *spans[1:3], ('f4', win_2 + ww, W2, 2.6)]: bay(t + '_out', 'outside board', 'front wall', **street, a=a, b=b, z0=-.16, z1=top, biggest=most_, **o_)
    for t, a, b, lo, hi, most_ in holes:
        bay(t + '_over_out', 'short outside board', 'front wall', **street, a=a, b=b, z0=hi, z1=top, biggest=most_, **o_); bay(t + '_under_out', 'short outside board', 'front wall', **street, a=a, b=b, z0=-.16, z1=lo if lo is not None else -.028, biggest=most_, **o_)
    bay('b_out', 'outside board', 'back wall', o=(0., -d - THICK + tk + .0015, 0.), along=V(X), normal=V(Y), a=-W2, b=W2, z0=-.16, z1=top, biggest=big[0] + .6, **o_)
    for s, home in ((-1, 'left wall'), (1, 'right wall')): bay(home[0] + '_out', 'outside board', home, o=(s * (w + THICK - tk - .0015), 0., 0.), along=V(Y), normal=V((-s, 0, 0)), a=-D2 + tk, b=D2 - tk, z0=-.16, z1=top, biggest=big[1] + .6, **o_)
    # hewn oak: corner posts, the sills under the walls, and the beams
    hewn = dict(Point_spacing=3., Adze_marks=.9, Tool_marks=0., Edge_radius=.007, Edge_wear=.7, Knocks=.5, Cracks=.75, Warp=.12); post = derive('post', THICK + .022)
    for i, (sx, sy, home) in enumerate(((-1, 1, 'front wall'), (1, 1, 'front wall'), (-1, -1, 'back wall'), (1, -1, 'back wall'))): wood('corner post', home, H - .006, post, post, (0, 0, 1 if i % 2 else -1), X, (sx * (w - .050 + post / 2), sy * (d - .050 + post / 2), H / 2 - .001), 201 + i % 2, 'Oak', **hewn)
    for s, home in ((1, 'front wall'), (-1, 'back wall')): wood('sill beam', home, W + 2 * THICK - .06, THICK - .056, .125, X, Y, (0., s * (d + THICK / 2), -.0925), 210, 'Oak', detail='Standard', **hewn)
    for s, home in ((1, 'front wall'), (-1, 'back wall')): wood('wall plate', home, W + 2 * THICK - .06, THICK - .056, .06, X, Y, (0., s * (d + THICK / 2), H - .0303), 212, 'Oak', detail='Standard', **hewn)
    for s, home in ((-1, 'left wall'), (1, 'right wall')): wood('wall plate', home, D - .01, THICK - .056, .06, Y, (-1, 0, 0), (s * (w + THICK / 2), 0., H - .0303), 213, 'Oak', detail='Standard', **hewn)
    for s, home in ((-1, 'left wall'), (1, 'right wall')): wood('sill beam', home, D - .01, THICK - .056, .125, Y, (-1, 0, 0), (s * (w + THICK / 2), 0., -.0925), 211, 'Oak', detail='Standard', **hewn)
    first = derive('beam_from', -w + BREAST_D + .10); run = derive('beam_run', w - .32 - first); nb = derive('beam_n', most(1, whole(run / SPACE))); beam_x = lambda i: first + run * i / nb; slots = math.floor((BIGGEST['W'] - .92) / .50 + .5) + 1
    for i in range(slots): wood('beam', 'ceiling', D + .10, BEAM_W, BEAM_H, (0, 1 if i % 2 else -1, 0), X, (beam_x(i), 0., H - BEAM_H / 2 - .001), 220 + i % 3, 'Oak', choose(i, nb + 1, 1, 0), **hewn)
    # floor and ceiling boards run from side to side, and stop at the chimney
    face = -w + BREAST_D + .010; hearth = -w + BREAST_D + HEARTH_D + .004; a, b = fire_y - half - .004, fire_y + half + .004
    floor_rows = [(beam_x(i), choose(i, nb + 1, 1, 0)) for i in range(slots)]; f_ = dict(o=(0., 0., 0.), along=V(Y), normal=V(Z), upright=False, Point_spacing=2.5, thick=.032, mat='Worn pine', nails=('floor nail', 'Forged iron'), Edge_wear=.9, Knocks=.75, Cracks=.5, Tool_marks=.35, Edge_radius=.0035, Warp=.09)
    bay('floor1', 'floor board', 'floor', a=-d + .002, b=a, z0=-w, z1=w, biggest=big[1] - 1.7, rows=floor_rows, seeds=5, **f_); bay('floor2', 'floor board', 'floor', a=a, b=b, z0=hearth, z1=w, biggest=1.75, rows=floor_rows[1:], seeds=5, **f_); bay('floor3', 'floor board', 'floor', a=b, b=d - .002, z0=-w, z1=w, biggest=big[1] - 1.7, rows=floor_rows, seeds=5, **f_)
    under = dict(o=(0., 0., -.036), along=V(Y), normal=V(Z), upright=False, thick=.022, mat='Worn pine', pitch=.50, narrowest=.42, detail='Background', seeds=2); bay('under1', 'under-floor board', 'floor', a=-d, b=a - .10, z0=-w, z1=w, biggest=big[1] - 1.7, **under); bay('under2', 'under-floor board', 'floor', a=a - .10, b=b + .10, z0=-w, z1=w, biggest=2., **under); bay('under3', 'under-floor board', 'floor', a=b + .10, b=d, z0=-w, z1=w, biggest=big[1] - 1.7, **under)
    c_ = dict(o=(0., 0., H), along=V(Y), normal=V((0, 0, -1)), upright=False, thick=.025, mat=LW, Point_spacing=5.); e = w + THICK - .004; g = d + THICK - .004
    bay('ceil1', 'ceiling board', 'ceiling', a=-g, b=a, z0=-e, z1=e, biggest=big[1] - 1.4, **c_); bay('ceil2', 'ceiling board', 'ceiling', a=a, b=b, z0=face, z1=e, biggest=1.75, **c_); bay('ceil3', 'ceiling board', 'ceiling', a=b, b=g, z0=-e, z1=e, biggest=big[1] - 1.4, **c_)
    attic = dict(c_, o=(0., 0., H + .030), mat='Worn pine', pitch=.50, narrowest=.42, detail='Background', seeds=2); bay('attic1', 'attic board', 'ceiling', a=-g, b=a + .025, z0=-e, z1=e, biggest=big[1] - 1.4, **attic); bay('attic2', 'attic board', 'ceiling', a=a + .025, b=b - .025, z0=face - .030, z1=e, biggest=2., **attic); bay('attic3', 'attic board', 'ceiling', a=b - .025, b=g, z0=-e, z1=e, biggest=big[1] - 1.4, **attic)
    # skirting boards
    def skirt(home, along, normal, o, a, b, seed): wood('skirting board', home, b - a, .135, .019, V(along), V(normal).cross(V(along)), [p + q * (a + b) / 2 + n * .0098 for p, q, n in zip(o, along, normal)][:2] + [.0695], seed, LW, Point_spacing=3., Edge_radius=.004, Edge_wear=.8, Knocks=.7)
    trim = DOOR_W / 2 + .100; i = .052; F, B, L_, R_ = (0., d, 0.), (0., -d, 0.), (-w, 0., 0.), (w, 0., 0.)
    skirt('front wall', X, (0, -1, 0), F, -w + i, door_x - trim, 301); skirt('front wall', X, (0, -1, 0), F, door_x + trim, w - i, 302); skirt('back wall', X, Y, B, -w + i, w - i, 303); skirt('right wall', Y, (-1, 0, 0), R_, -d + i, d - i, 304); skirt('left wall', Y, X, L_, -d + i, fire_y - half - .004, 305); skirt('left wall', Y, X, L_, fire_y + half + .004, d - i, 306)
    return out
