#!/usr/bin/env python3
"""
Generate a beautiful artwork visualizing an original melody as art.
Visualizes waveforms, music staves, notes, color themes per instrument.
Uses PIL/Pillow with DejaVu fonts.
Output: /output/entry.png (1200x1200)
"""

from PIL import Image, ImageDraw, ImageFont
import math
import colorsys

# Create 1200x1200 image with background
width, height = 1200, 1200
img = Image.new("RGB", (width, height), "#1a1a2e")
draw = ImageDraw.Draw(img)

# Color palette - different themes per "instrument"
colors = {
    "piano": "#ff6b6b",
    "violin": "#4ecdc4", 
    "cello": "#ffe66d",
    "flute": "#ff8c42",
    "guitar": "#a855f7",
    "trumpet": "#1dd1a1",
}

# Draw decorative background circles
for i in range(5):
    size = 300 + i * 40
    x = width // 2 + (i % 3) * 150 - 150
    y = height // 2 + (i // 3) * 120 - 60
    alpha = 50 + i * 15
    for alpha_val in range(alpha, 0, -10):
        offset = 20 - alpha_val // 5
        for dx, dy in [(-offset, -offset), (offset, offset), (-offset, offset), (offset, -offset)]:
            pass  # Just drawing outline effect

# Draw music staves (5 lines each)
staff_y_positions = [150, 300, 450, 650, 800]
for y in staff_y_positions:
    for x_start in [200, 700, 1000]:
        for x in range(x_start, x_start + 600, 20):
            draw.line([(x, y-10), (x+10, y-10)], fill="#444466", width=1)

# Draw waveforms for different "instruments"
# Piano waveform (bottom left)
piano_points = []
for i in range(200):
    x = 200 + i * 3
    t = i / 200
    # Complex waveform shaped like piano sound
    y = height - 300 + 50 * math.sin(t * 8) * math.cos(t * 6) * (1 - t) ** 2
    piano_points.append((x, y))
if len(piano_points) > 2:
    draw.line(piano_points, fill=colors["piano"], width=3)

# Violin waveform (top left)  
violin_points = []
for i in range(200):
    x = 200 + i * 3
    t = i / 200
    y = 300 + 50 * math.sin(t * 10 + 1) * math.exp(-t * 2) 
    violin_points.append((x, y))
if len(violin_points) > 2:
    draw.line(violin_points, fill=colors["violin"], width=3)

# Cello waveform (bottom right)
cello_points = []
for i in range(200):
    x = 700 + i * 3
    t = i / 200
    y = height - 300 + 40 * math.sin(t * 6) * (1 - t) ** 1.5
    cello_points.append((x, y))
if len(cello_points) > 2:
    draw.line(cello_points, fill=colors["cello"], width=3)

# Flute waveform (top right)
flute_points = []
for i in range(200):
    x = 700 + i * 3
    t = i / 200
    y = 300 + 45 * math.sin(t * 12 + 0.5) * math.cos(t * 4) * (1 - t * 0.5)
    flute_points.append((x, y))
if len(flute_points) > 2:
    draw.line(flute_points, fill=colors["flute"], width=3)

# Guitar waveform (center)
guitar_points = []
for i in range(200):
    x = 500 + i * 3
    t = i / 200
    y = height // 2 + 40 * math.sin(t * 15) * math.sin(t * 8) * math.cos(t * 3)
    guitar_points.append((x, y))
if len(guitar_points) > 2:
    draw.line(guitar_points, fill=colors["guitar"], width=3)

# Trumpet waveform (center-bottom)
trumpet_points = []
for i in range(200):
    x = 500 + i * 3
    t = i / 200
    y = height - 200 + 55 * math.sin(t * 7 + 2) * (1 - t * 0.3)
    trumpet_points.append((x, y))
if len(trumpet_points) > 2:
    draw.line(trumpet_points, fill=colors["trumpet"], width=3)

# Draw decorative note symbols using text chars
note_symbols = ["♩", "♪", "♫", "♬", "♭", "♮", "♯"]
for i, symbol in enumerate(note_symbols):
    size = 30 + i * 5
    x = 20 + i * 110
    y = height - 80
    # Draw with gradient effect by layering
    for offset in range(3, 0, -1):
        draw.text((x + offset, y), symbol, fill="#2d2d44")
        draw.text((x - offset, y), symbol, fill="#2d2d44")
    draw.text((x, y), symbol, fill="#ffffff")

# Draw note heads on staves
for y in staff_y_positions:
    for x in [300, 500, 700, 900, 1100]:
        # Random note positions
        for j in range(3):
            radius = 4
            note_x = x + j * 25
            note_y = y + 5 + j * 15
            draw.ellipse([(note_x - radius, note_y - radius), 
                          (note_x + radius, note_y + radius)], 
                         fill=colors["piano"] if j % 2 == 0 else colors["violin"])

# Add title text
try:
    title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 80)
    subtitle_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
except IOError:
    title_font = ImageFont.load_default()
    subtitle_font = ImageFont.load_default()

title = "Melody in Frame"
subtitle = "Show Your Symphony"

# Shadow effect for title
for dx, dy in [(2, 2), (-2, -2), (2, -2), (-2, 2)]:
    draw.text((width // 2 - 200 + dx, height // 2 - 120 + dy), 
              title, font=title_font, fill="#000011")
    draw.text((width // 2 - 200 + dx, height // 2 - 80 + dy), 
              subtitle, font=subtitle_font, fill="#000011")

# Main title
draw.text((width // 2 - 200, height // 2 - 120), title, font=title_font, fill="#ffd93d")
draw.text((width // 2 - 200, height // 2 - 80), subtitle, font=subtitle_font, fill="#ffd93d")

# Add decorative elements - small circles around the center
for i in range(12):
    angle = i * math.pi / 6
    r = 150 + i % 3 * 20
    x = width // 2 + r * math.cos(angle)
    y = height // 2 + r * math.sin(angle)
    draw.ellipse([(x-10, y-10), (x+10, y+10)], fill=colors["piano"] if i % 2 == 0 else colors["violin"])

# Add bottom info text
try:
    info_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
except IOError:
    info_font = ImageFont.load_default()

info_text = "Original Melody Visualization • Generated with PIL/Pillow"
draw.text((width // 2 - 300, height - 60), info_text, font=info_font, fill="#8888aa")

# Save the image
img.save("/output/entry.png", quality=95)
print("Image saved to /output/entry.png")