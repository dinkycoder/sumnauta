"""The NautaSum racing yacht, in the two sizes SumNauta uses. boat.py is copied unchanged from NautaSum's tools/."""
import boat

def small():
    """The emblem beside the name. The 76 squares would blur at this size, so each sail is solid, cut by a coarser grid.
    It is drawn in ink because NautaSum keeps sea for evidence."""
    pen = boat.Pen(1, 6, 90)
    sails, hull = ("".join(pen.path(p) for p in shapes) for shapes in ((boat.MAIN, boat.JIB), (boat.HULL, boat.FOIL, boat.RUDDER)))
    grid = "".join(f"M10 {90 - y}h64" for y in range(14, 86, 12)) + "".join(f"M{x + 6} 3v86" for x in (22, 48))
    return ('<svg class="sn-emblem" viewBox="0 0 84 114" aria-hidden="true">'
            f'<path d="{sails}" fill="var(--ink)"/><path d="{grid}" stroke="var(--ground)" stroke-width="2.2"/><path d="{hull}" fill="var(--ink)"/>'
            f'<path d="{pen.path(boat.MAST, False)}{pen.path(boat.SPRIT, False)}" fill="none" stroke="var(--ink)" stroke-width="1.6"/></svg>')

def full():
    """The whole drawing, for the Course page."""
    pen = boat.Pen(3.6, 40, 322)
    return (f'<svg class="sn-yacht" viewBox="0 0 340 412" role="img" aria-label="The NautaSum racing yacht. Its sails are made of squares, one for each claim that has been checked.">'
            f'{pen.water(0, 340)}{pen.checked()}</svg>')
