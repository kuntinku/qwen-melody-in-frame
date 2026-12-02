# Melody in Frame: Show Your Symphony

An original melody visualization artwork generated with Python 3 + Pillow.

## Overview

This project creates a beautiful original artwork visualizing anmelody as art, featuring:
- Waveforms for multiple instruments (piano, violin, cello, flute, guitar, trumpet)
- Music staves with decorative note symbols
- Color themes per instrument
- Elegant composition with decorative elements

## Output

- `/output/entry.png` - 1200x1200 PNG visualization
- `main.py` - Python script using PIL/Pillow to generate the artwork

## Technical Details

- Uses Python 3.12.3 with PIL/Pillow
- All drawing done with PIL shapes (no font issues)
- DejaVu Sans fonts from `/usr/share/fonts/truetype/dejavu/`
- Color palette assigned per instrument type
- Waveforms generated with mathematical functions (sin, cos, exp)

## License

SPDX-License-Identifier: MIT

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.