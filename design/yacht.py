"""The NautaSum racing yacht, in the two sizes SumNauta uses. boat.py is copied unchanged from NautaSum's tools/."""
import boat

def small():
    """The emblem beside the name. The 76 squares would blur at this size, so each sail is solid, cut by a coarser grid.
    One square is red and three are blank, as in the full drawing. The rest is ink because NautaSum keeps sea for evidence."""
    pen, cell = boat.Pen(1, 6, 90), 11
    sails, hull = ("".join(pen.path(p) for p in shapes) for shapes in ((boat.MAIN, boat.JIB), (boat.HULL, boat.FOIL, boat.RUDDER)))
    main, jib, foot = 39.4, 42.4, 88.5  # the mainsail's right edge, the jib's left edge and the foot of both sails
    def square(x, row, inset=0):
        side = cell - 2 * inset
        return f"M{x + inset:.1f} {foot - (row + 1) * cell + inset:.1f}h{side:.1f}v{side:.1f}h-{side:.1f}z"
    red = square(main - cell, 4)
    blank = square(main - cell, 6, 2.4) + square(main - 2 * cell, 1, 2.4) + square(jib, 2, 2.4)
    grid = "".join(f"M10 {foot - r * cell:.1f}h64" for r in range(1, 8)) + "".join(f"M{x:.1f} 3v86" for x in (main - cell, main - 2 * cell, jib + cell, jib + 2 * cell))
    return ('<svg class="sn-emblem" viewBox="0 0 84 114" aria-hidden="true">'
            f'<path d="{sails}" fill="var(--ink)"/><path d="{blank}" fill="var(--ground)"/><path d="{red}" fill="var(--buoy)"/>'
            f'<path d="{grid}" stroke="var(--ground)" stroke-width="2"/><path d="{hull}" fill="var(--ink)"/>'
            f'<path d="{pen.path(boat.MAST, False)}{pen.path(boat.SPRIT, False)}" fill="none" stroke="var(--ink)" stroke-width="1.6"/></svg>')

def full():
    """The whole drawing, for the Course page."""
    pen = boat.Pen(3.6, 40, 322)
    return (f'<svg class="sn-yacht" viewBox="0 0 340 412" role="img" aria-label="The NautaSum racing yacht. Its sails are made of squares, one for each claim that has been checked.">'
            f'{pen.water(0, 340)}{pen.checked()}</svg>')
