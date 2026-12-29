"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories in folders beside this one: forged-iron, lime-mortar, limestone, limewash, metal-fastener, plank-door, sash-window, stone-fireplace, wood-oak, wood-pine-aged and wooden-board.
Change sizes and where things go in timber_room.py. Don't edit the .blend files by hand.
"""
import bmesh, bpy, os, sys
from mathutils import Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import live
import timber_room as model
NAME = model.NAME; BESIDE = os.path.dirname(os.path.dirname(HERE))


def load(path, kind, names, link):
    path = os.path.join(BESIDE, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Get it with asset_tool.py fetch, from the asset-format repository.')
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        lost = set(names) - set(getattr(src, kind))
        if lost: sys.exit(f'{os.path.basename(path)} has no {sorted(lost)}')
        setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; return s


def materials(level):   # linked, so the pictures are only stored once
    got = {}
    for path, names in model.MATERIALS.items():
        end = {'Hero': '', 'Standard': ' - 4K', 'Background': ' - 1K'}[level]; end = end if os.path.exists(os.path.join(BESIDE, path + end + '.blend')) else ''; got |= load(path + end, 'materials', names, True)
    return got


def groups():
    got = {}
    for path, names in model.GROUPS.items(): got |= load(path, 'node_groups', names, False)
    for own in model.own_groups() if hasattr(model, 'own_groups') else (): got[own.name] = own
    [g.asset_clear() for g in got.values() if g.asset_data]; return got


def modifier(o, group, **k):
    md = o.modifiers.new(group.name, 'NODES'); md.node_group = group; ids = {s.name: s.identifier for s in group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items():
        i = ids[n.replace('_', ' ')]; getattr(md.properties.inputs, i).value = live.number(v)
        if ROOT and isinstance(v, live.Live): live.drive(o, f'modifiers["{md.name}"].properties.inputs.{i}.value', -1, v, ROOT)


def live_limits(e, limits):   # stops a moving part going further than the real one could
    for kind, axis, lo, hi in limits:
        c = e.constraints.new('LIMIT_' + kind); c.owner_space = 'LOCAL'; c.use_transform_limit = True
        for a in 'xyz':
            if kind == 'ROTATION': setattr(c, 'use_limit_' + a, True); setattr(c, 'min_' + a, live.number(lo) if a == axis else 0.); setattr(c, 'max_' + a, live.number(hi) if a == axis else 0.)
            else:
                v = 'xyz'.index(a); [setattr(c, f'use_{s}_{a}', True) for s in ('min', 'max')]; setattr(c, 'min_' + a, e.location[v] + (live.number(lo) if a == axis else 0.)); setattr(c, 'max_' + a, e.location[v] + (live.number(hi) if a == axis else 0.))


ROOT = None   # the control object, in the adjustable file only
spot = lambda p: (p.matrix, p.live) if hasattr(p, 'live') else (p, (0., 0., 0.))


def settle(o, at, up):   # keeps a piece in the right place when the sizes change
    for i, (a, b) in enumerate(zip(at, up)):
        v = a - b
        if ROOT and isinstance(v, live.Live): live.drive(o, 'location', i, v, ROOT)


FITTED = {}   # the door, windows and fireplace, by name: every object that came with each


def fit(col, mid, level, adjustable):   # brings in the finished door, windows and fireplace, and ties their controls to the room's
    for name, (path, title, home, at, k) in model.FITTED.items():
        got = load(path + ('' if adjustable else f' - {level}'), 'collections', [title], False)[title]; got.asset_clear() if got.asset_data else None; got.name = f'{NAME}, {name}'; home_of(col, home).children.link(got); obs = list(got.objects); FITTED[name] = [o.name for o in obs]; top = next(o for o in obs if not o.parent)
        if not adjustable:   # the shapes stay in their own files
            want = sorted({o.data.name for o in obs if o.type == 'MESH'}); far = load(path + f' - {level}', 'meshes', want, True); old = {o.data for o in obs if o.type == 'MESH'}
            for o in obs:
                if o.type == 'MESH': o.data = far[o.data.name]
            [bpy.data.meshes.remove(d) for d in old if not d.users]
        here, where = spot(at); top.parent = mid; top.matrix_local = here; settle(top, where, (0., 0., 0.))
        for n, v in k.items():
            if adjustable: top[n] = live.number(v); live.drive(top, f'["{n}"]', -1, v, mid) if isinstance(v, live.Live) else None
        for o in obs: o.name = f'{NAME}, {name}' + o.name.split('.')[0][len(title):]
        FITTED[name] = [o.name for o in obs]
    for x in list(bpy.data.node_groups):   # two windows, one set of tools
        base, dot, n = x.name.rpartition('.')
        if dot and n.isdigit() and not x.library and base in bpy.data.node_groups and sockets(x) == sockets(bpy.data.node_groups[base]): x.user_remap(bpy.data.node_groups[base]); bpy.data.node_groups.remove(x)


def sockets(g): return [(i.name, i.identifier) for i in g.interface.items_tree if i.item_type == 'SOCKET']


def home_of(col, name):   # one collection for each wall, so a wall can be hidden for the camera
    full = f'{NAME}, {name}'
    if full not in bpy.data.collections: col.children.link(bpy.data.collections.new(full))
    return bpy.data.collections[full]


def show(o, v):   # spare boards wait, hidden, until the room is big enough to need them
    for path in ('hide_viewport', 'hide_render'): live.drive(o, path, -1, 1 - v, ROOT)


def assemble(s, level, m, g, adjustable=False):
    global ROOT
    col = bpy.data.collections.new(NAME); s.collection.children.link(col); mid = bpy.data.objects.new(NAME, None); mid.empty_display_type = 'PLAIN_AXES'; mid.empty_display_size = .2; col.objects.link(mid); parents = {None: (mid, Matrix(), (0., 0., 0.))}; shared = {}; ROOT = mid if adjustable else None
    pieces = [p for p in model.pieces() if adjustable or live.number(p.get('show', 1))]; nails = {}
    if adjustable: live.add_controls(mid); w = bpy.data.objects.new(f'{NAME}, workings', None); w.empty_display_size = .05; col.objects.link(w); w.parent = mid; w.hide_set(True); live.add_workings(w, mid)
    fit(col, mid, level, adjustable)
    for name, at, limits, path, index, v in model.MOVING:   # an empty that carries the pieces that move together
        e = bpy.data.objects.new(f'{NAME}, {name}', None); e.empty_display_type = 'ARROWS'; e.empty_display_size = .15; col.objects.link(e); e.parent = mid; at, where = spot(at); e.matrix_local = at; parents[name] = (e, at, where); settle(e, where, (0., 0., 0.))
        if ROOT: live.drive(e, path, index, v, ROOT)
        else: live_limits(e, limits)
    for p in pieces:
        o = bpy.data.objects.new(f'{NAME}, {p["name"]}', bpy.data.meshes.new(f'{NAME} {p["name"]}')); home_of(col, p['home']).objects.link(o); up, at, base = parents[p.get('on')]; here, where = spot(p['at']); o.parent = up; o.matrix_local = at.inverted() @ here; settle(o, where, base); k = dict(p['set']); fixed = p.get('detail')
        if adjustable and isinstance(p.get('show'), live.Live): show(o, p['show'])
        if not adjustable and 'nominal' in p: o.scale.y = live.number(k['Width']) / p['nominal']; k['Width'] = p['nominal']   # boards of nearly the same width share a shape
        if p['group'] != 'Keyhole cutter': k['Detail'] = level if not fixed or level == 'Background' else fixed
        key = (p['group'], str(sorted(k.items())), str(p['mat']))
        if adjustable and p['group'] == 'Metal fastener':   # hundreds of nails, five shapes
            if key in nails: old = o.data; o.data = nails[key]; bpy.data.meshes.remove(old); continue
            modifier(o, g[p['group']], **k, **{a: m[b] for a, b in p['mat'].items()}); bpy.context.view_layer.update(); old = o.data; me = bake(o); o.modifiers.clear(); o.data = nails[key] = me; bpy.data.meshes.remove(old); continue
        modifier(o, g[p['group']], **k, **{a: m[b] for a, b in p['mat'].items()}); shared[o.name] = key
    return col, shared


def bake(o):   # swaps an object for the mesh its modifiers make
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.name = o.data.name + ' mesh'
    bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); vol = bm.calc_volume(signed=True); bm.free()
    if gaps or vol <= 0 or not len(me.polygons): sys.exit(f'{o.name} is not a closed surface: {gaps} gaps')
    used = sorted({f.material_index for f in me.polygons})
    if any(i >= len(me.materials) or not me.materials[i] for i in used): sys.exit(f'{o.name} has faces with no material')
    keep = []; [keep.append(me.materials[i]) for i in used if me.materials[i] not in keep]; to = {i: keep.index(me.materials[i]) for i in used}; idx = [to[f.material_index] for f in me.polygons]; me.materials.clear(); [me.materials.append(x) for x in keep]; me.polygons.foreach_set('material_index', idx); return me


def save(name): bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


def tidy(): [bpy.data.materials.remove(x) for x in list(bpy.data.materials) if not x.library and not x.users]


if 'Master' in os.environ.get('LEVELS', 'Master'): s = fresh(); col, _ = assemble(s, 'Standard', materials('Standard'), groups(), True); col.asset_mark(); bpy.context.view_layer.update(); wrong = [o.name for o in bpy.data.objects if o.animation_data for f in o.animation_data.drivers if not f.driver.is_valid or not f.driver.is_simple_expression]; sys.exit(f'Broken controls: {wrong}') if wrong else None; tidy(); save(NAME); print('BUILT', NAME, len(col.all_objects), 'objects')   # every piece keeps its own settings
for level in ('Hero', 'Standard', 'Background'):   # the light ones: fixed shapes
    if level not in os.environ.get('LEVELS', 'Hero Standard Background'): continue
    s = fresh(); col, shared = assemble(s, level, materials(level), groups()); bpy.context.view_layer.update(); made = {}; swaps = []
    for o in [o for o in col.all_objects if o.modifiers and o.display_type != 'WIRE']:   # identical pieces, such as nails, share one mesh
        key = shared[o.name] or o.name
        if key not in made: made[key] = bake(o)
        swaps.append((o, made[key]))
    for o, me in swaps: old = o.data; o.modifiers.clear(); o.data = me; bpy.data.meshes.remove(old) if not old.users else None
    [bpy.data.objects.remove(o) for o in [o for o in col.objects if o.display_type == 'WIRE' and o.type == 'MESH']]
    for x in [x for x in bpy.data.node_groups if not x.library]: bpy.data.node_groups.remove(x)
    tidy(); bpy.data.orphans_purge(do_recursive=True); col.asset_mark(); mesh = [o for o in col.all_objects if o.type == 'MESH']; print('BUILT', level, NAME, '|', len(mesh), 'pieces,', len({o.data.name for o in mesh}), 'different shapes,', sum(len(d.polygons) for d in {o.data for o in mesh}), 'faces stored,', sum(len(o.data.polygons) for o in mesh), 'shown'); save(f'{NAME} - {level}')
