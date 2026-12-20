"""World's Worst Guard Dog: wordless snack-heist hospitality."""
import os
from PIL import Image, ImageDraw

# A moonlit pantry, one proud dog, and a burglar cat with excellent manners.
W, H = 1024, 768
scene = Image.new("RGB", (W, H), (34, 42, 78))
draw = ImageDraw.Draw(scene)
draw.rectangle([0, 560, W, H], fill=(112, 76, 52))
draw.rectangle([0, 535, W, 565], fill=(150, 104, 68))
for plank in range(0, W, 128):
    draw.line([plank, 565, plank - 45, H], fill=(92, 60, 40), width=5)
# Round window, crescent moon, and sleepy stars over the pantry shelves.
draw.ellipse([70, 55, 300, 285], fill=(18, 24, 58), outline=(214, 178, 112), width=12)
draw.ellipse([175, 92, 255, 210], fill=(250, 226, 145))
draw.ellipse([205, 82, 278, 205], fill=(18, 24, 58))
for star_x, star_y in [(105, 105), (135, 215), (245, 245), (92, 165)]:
    draw.polygon([(star_x, star_y - 14), (star_x + 5, star_y - 4),
                  (star_x + 15, star_y), (star_x + 5, star_y + 5),
                  (star_x, star_y + 15), (star_x - 5, star_y + 5),
                  (star_x - 15, star_y), (star_x - 5, star_y - 4)],
                 fill=(255, 240, 170))
# Shelves stacked with jars the guard is absolutely not protecting.
for shelf_y in (150, 300):
    draw.rectangle([430, shelf_y + 105, 985, shelf_y + 125], fill=(150, 104, 68))
jar_colours = [(238, 105, 95), (248, 190, 80), (125, 205, 140),
               (150, 175, 245), (205, 145, 235), (245, 150, 175)]
for index, colour in enumerate(jar_colours):
    jar_x = 455 + index * 88
    jar_y = 150 if index % 2 == 0 else 300
    draw.rounded_rectangle([jar_x, jar_y, jar_x + 68, jar_y + 105],
                           16, fill=colour, outline=(70, 48, 38), width=5)
    draw.rectangle([jar_x + 7, jar_y - 16, jar_x + 61, jar_y + 4],
                   fill=(86, 58, 42))

# The guard dog, sitting proudly beside an open pantry door he is holding.
draw.rectangle([330, 250, 455, 560], fill=(96, 64, 44), outline=(62, 40, 28), width=7)
draw.rectangle([350, 275, 435, 405], fill=(126, 88, 58), outline=(62, 40, 28), width=5)
draw.ellipse([415, 430, 445, 460], fill=(250, 205, 95), outline=(120, 82, 30), width=4)
draw.ellipse([120, 455, 365, 705], fill=(238, 190, 120), outline=(122, 80, 42), width=7)
draw.ellipse([150, 235, 380, 475], fill=(248, 208, 148), outline=(122, 80, 42), width=7)
draw.ellipse([135, 240, 215, 435], fill=(160, 100, 55))
draw.ellipse([320, 240, 400, 435], fill=(160, 100, 55))
draw.ellipse([205, 365, 335, 460], fill=(255, 242, 218))
draw.ellipse([245, 380, 295, 418], fill=(42, 32, 32))
draw.arc([225, 400, 320, 465], 15, 165, fill=(42, 32, 32), width=7)
for eye_x in (215, 320):
    draw.ellipse([eye_x - 24, 305, eye_x + 24, 355], fill=(42, 32, 32))
    draw.ellipse([eye_x - 8, 314, eye_x + 9, 332], fill=(255, 255, 255))
# One paw holds the door; the other waves the burglar through like a host.
draw.line([330, 535, 430, 450], fill=(238, 190, 120), width=58)
draw.ellipse([402, 420, 468, 486], fill=(248, 208, 148), outline=(122, 80, 42), width=5)
draw.line([155, 530, 75, 430], fill=(238, 190, 120), width=52)
draw.ellipse([42, 392, 112, 462], fill=(248, 208, 148), outline=(122, 80, 42), width=5)
for toe_x in (62, 80, 97):
    draw.line([toe_x, 408, toe_x, 434], fill=(122, 80, 42), width=4)
draw.polygon([(135, 650), (35, 610), (55, 700)], fill=(238, 190, 120),
             outline=(122, 80, 42))
# Burglar cat tiptoeing out with a sack of sausages and a grateful grin.
draw.ellipse([610, 430, 790, 650], fill=(92, 96, 118), outline=(48, 50, 66), width=6)
draw.ellipse([625, 285, 790, 455], fill=(118, 122, 145), outline=(48, 50, 66), width=6)
draw.polygon([(645, 315), (660, 235), (705, 295)], fill=(92, 96, 118))
draw.polygon([(725, 295), (775, 235), (785, 320)], fill=(92, 96, 118))
draw.polygon([(655, 300), (665, 260), (690, 292)], fill=(245, 170, 185))
draw.polygon([(740, 292), (765, 260), (772, 305)], fill=(245, 170, 185))
for stripe_y in (480, 525, 570):
    draw.arc([635, stripe_y, 770, stripe_y + 55], 20, 160,
             fill=(62, 65, 84), width=7)
for eye_x in (675, 745):
    draw.ellipse([eye_x - 20, 345, eye_x + 20, 390], fill=(255, 224, 130))
    draw.ellipse([eye_x - 6, 352, eye_x + 6, 384], fill=(25, 25, 35))
draw.polygon([(700, 400), (722, 400), (711, 416)], fill=(240, 130, 150))
draw.arc([675, 400, 750, 455], 15, 165, fill=(35, 35, 45), width=6)
for whisker_y in (405, 425):
    draw.line([650, whisker_y, 585, whisker_y - 12], fill=(230, 230, 240), width=4)
    draw.line([770, whisker_y, 835, whisker_y - 12], fill=(230, 230, 240), width=4)
# The loot sack, tied with a bow, sausages escaping over the top.
draw.ellipse([770, 455, 965, 665], fill=(176, 138, 92), outline=(105, 76, 45), width=6)
draw.polygon([(825, 470), (865, 405), (910, 470)], fill=(196, 158, 108),
             outline=(105, 76, 45))
for sausage_x, sausage_y in [(820, 420), (865, 398), (905, 425)]:
    draw.rounded_rectangle([sausage_x, sausage_y, sausage_x + 34, sausage_y + 95],
                           17, fill=(196, 92, 82), outline=(125, 52, 48), width=4)
draw.polygon([(862, 462), (815, 430), (820, 488)], fill=(240, 90, 110))
draw.polygon([(872, 462), (920, 430), (915, 488)], fill=(240, 90, 110))
draw.ellipse([852, 448, 884, 480], fill=(205, 62, 88))
draw.line([760, 520, 845, 500], fill=(92, 96, 118), width=42)
# Pawprints, crumbs, and hearts: evidence of a very successful heist.
for print_x, print_y in [(470, 650), (545, 690), (620, 655), (700, 700)]:
    draw.ellipse([print_x, print_y, print_x + 34, print_y + 26],
                 fill=(84, 56, 38))
    for toe_offset in (-16, 2, 20):
        draw.ellipse([print_x + toe_offset, print_y - 20,
                      print_x + toe_offset + 16, print_y - 2],
                     fill=(84, 56, 38))
for crumb_x, crumb_y in [(500, 560), (565, 585), (885, 690)]:
    draw.ellipse([crumb_x, crumb_y, crumb_x + 18, crumb_y + 13],
                 fill=(226, 172, 96))
for heart_x, heart_y in [(505, 205), (560, 150), (390, 150)]:
    draw.polygon([(heart_x, heart_y + 30), (heart_x - 28, heart_y),
                  (heart_x + 28, heart_y)], fill=(240, 90, 110))
    draw.ellipse([heart_x - 28, heart_y - 20, heart_x, heart_y + 10],
                 fill=(240, 90, 110))
    draw.ellipse([heart_x, heart_y - 20, heart_x + 28, heart_y + 10],
                 fill=(240, 90, 110))

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
scene.save(os.path.join(output_dir, "entry.png"))
print("entry.png written: guard dog held the pantry door")
# Final note: security review postponed until after sausage o'clock.
