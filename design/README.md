# SumNauta interface

A draft design, waiting for review. The [clickable version](https://claude.ai/artifact/A3waTA7FYVnprmdVcF8r4x) is private to its owner.

| Screen | The question it answers |
| --- | --- |
| Course (`Main`) | Where am I, and what does the system look like in this release? |
| Ask | What decision does this request support? |
| Brief | What is the risk, and which claims hold up? |
| Compare | Did the new release beat the old one, and which parts earned their place? |
| Operate | What needs my approval, and what went wrong? |

`sumnauta.css` starts with NautaSum's tokens and component styles, unchanged except that the fonts load from Google Fonts. The SumNauta layout rules follow, under their own heading. Take color and type changes from the [NautaSum design system](https://github.com/dinkycoder/nautasum/tree/main/design-system), so the two products stay alike.

**The racing yacht** is NautaSum's. `boat.py` is copied unchanged from NautaSum's `tools/`, so change the drawing there first. `yacht.py` draws it in two sizes:

- **Beside the name, on every screen.** The sails are solid with a coarser grid, because 76 squares would blur at that size. One square is red and three are blank, as in the full drawing, and the rest is `ink`, since NautaSum keeps `sea` for evidence. **This bends one NautaSum rule:** red should always be struck through and sit beside the words "not supported". Here it is only part of the picture.
- **On the Course page, in full.** The squares are part of the picture and never show a real result. It is hidden on phones.

`build.py` writes the screens. The `.dc.html` files open in the design canvas and are not web pages on their own. Every company, figure and quotation in them is invented.
