import pgzrun, random, pyautogui

WIDTH,HEIGHT=pyautogui.size()
TITLE="Connect The Dots"
# fish_points = [
#     (100, 400),
#     (220, 300),
#     (340, 250),
#     (460, 300),
#     (580, 250),
#     (580, 400),
#     (580, 550),
#     (460, 500),
#     (340, 550),
#     (220, 520),
#     (140, 460),
#     (100, 400)
# ]
fish_points = [
    (100, 400),
    (160, 360),
    (220, 320),
    (280, 290),
    (340, 260),
    (400, 270),
    (460, 300),
    (520, 260),
    (580, 270),
    (640, 320),
    (700, 360),
    (800, 400),   # tail tip
    (700, 440),
    (640, 480),
    (580, 520),
    (520, 540),
    (460, 520),
    (400, 500),
    (340, 540),
    (280, 520),
    (220, 480),
    (160, 440),
    (120, 420),
    (100, 400)
]
dots=[]
for i in range(len(fish_points)):
    fish=Actor("fishy.png")
    fish.pos=fish_points[i]
    dots.append(fish)

def draw():
    for i in range(len(dots)):
        dots[i].draw()
        screen.draw.text(str(i+1),(dots[i].pos))

pgzrun.go()