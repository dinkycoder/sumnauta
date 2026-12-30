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

`build.py` writes the screens. The `.dc.html` files open in the design canvas and are not web pages on their own. Every company, figure and quotation in them is invented.
