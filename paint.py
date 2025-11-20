import pygame
from pygame.locals import *

pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
MENU_HEIGHT = 70
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("paint task")
FPS = pygame.time.Clock()

active_brush = 0
active_color = 'white'
painting = []
active_shape = None
drawing_shape = False
shape_start_pos = (0, 0)

def draw_menu():
    pygame.draw.rect(screen, 'gray', (0, 0, SCREEN_WIDTH, MENU_HEIGHT))
    pygame.draw.line(screen, 'black', (0, MENU_HEIGHT), (SCREEN_WIDTH, MENU_HEIGHT), 3)

   
    XL_brush = pygame.draw.rect(screen, 'black', (10, 10, 50, 50))
    pygame.draw.circle(screen, 'white', (35, 35), 20)
    L_brush = pygame.draw.rect(screen, 'black', (70, 10, 50, 50))
    pygame.draw.circle(screen, 'white', (95, 35), 15)
    M_brush = pygame.draw.rect(screen, 'black', (130, 10, 50, 50))
    pygame.draw.circle(screen, 'white', (155, 35), 10)
    S_brush = pygame.draw.rect(screen, 'black', (190, 10, 50, 50))
    pygame.draw.circle(screen, 'white', (215, 35), 5)
    brush_list = [XL_brush, L_brush, M_brush, S_brush]

    
    shape_names = ['circle', 'rectangle', 'square', 'right_triangle', 'equilateral_triangle', 'diamond']
    shape_buttons = []
    start_x = SCREEN_WIDTH - 350
    for i, name in enumerate(shape_names):
        rect = pygame.Rect(start_x + i * 60, 10, 50, 50)
        pygame.draw.rect(screen, 'gray', rect)
        pygame.draw.rect(screen, 'black', rect, 3)
        shape_buttons.append(rect)

        
        center = rect.center
        if name == 'circle':
            pygame.draw.circle(screen, 'black', center, 22)
        elif name == 'rectangle':
            pygame.draw.rect(screen, 'black', (rect.x+5, rect.y+10, 40, 30), 2)
        elif name == 'square':
            pygame.draw.rect(screen, 'black', (rect.x+10, rect.y+10, 30, 30), 2)
        elif name == 'right_triangle':
            points = [(rect.x+5, rect.y+40), (rect.x+40, rect.y+40), (rect.x+5, rect.y+10)]
            pygame.draw.polygon(screen, 'black', points, 2)
        elif name == 'equilateral_triangle':
            points = [(center[0], rect.y+10), (rect.x+5, rect.y+40), (rect.x+45, rect.y+40)]
            pygame.draw.polygon(screen, 'black', points, 2)
        elif name == 'diamond':
            points = [
                (center[0], rect.y+5),
                (rect.x+45, center[1]),
                (center[0], rect.y+45),
                (rect.x+5, center[1])
            ]
            pygame.draw.polygon(screen, 'black', points, 2)

  
    blue = pygame.draw.rect(screen, 'blue', (SCREEN_WIDTH - 35, 10, 25, 25))
    red = pygame.draw.rect(screen, 'red', (SCREEN_WIDTH - 65, 10, 25, 25))
    green = pygame.draw.rect(screen, 'green', (SCREEN_WIDTH - 95, 10, 25, 25))
    yellow = pygame.draw.rect(screen, 'yellow', (SCREEN_WIDTH - 125, 10, 25, 25))
    teal = pygame.draw.rect(screen, 'teal', (SCREEN_WIDTH - 35, 40, 25, 25))
    purple = pygame.draw.rect(screen, 'purple', (SCREEN_WIDTH - 65, 40, 25, 25))
    black = pygame.draw.rect(screen, 'black', (SCREEN_WIDTH - 95, 40, 25, 25))
    white = pygame.draw.rect(screen, 'white', (SCREEN_WIDTH - 125, 40, 25, 25))
    color_list = [blue, red, green, yellow, teal, purple, black, white]
    rgb_list = ['blue', 'red', 'green', 'yellow', 'teal', 'purple', 'black', 'white']

  
    clear_btn = pygame.draw.rect(screen, 'darkred', (270, 20, 80, 30))
    font = pygame.font.SysFont(None, 24)
    text = font.render("Clear", True, 'white')
    screen.blit(text, (290, 26))

    return brush_list, shape_buttons, color_list, rgb_list, clear_btn

def draw_painting(paints):
    for item in paints:
        shape = item[0]
        color = item[1]
        if shape == 'circle':
            pos, radius = item[2], item[3]
            pygame.draw.circle(screen, color, pos, radius, 2)
        elif shape == 'rect':
            pos, size = item[2], item[3]
            pygame.draw.rect(screen, color, pygame.Rect(pos, size), 2)
        elif shape == 'square':
            pos, size = item[2], item[3]
            pygame.draw.rect(screen, color, pygame.Rect(pos, (size, size)), 2)
        elif shape == 'right_triangle':
            pos, size = item[2], item[3]
            x, y = pos
            width, height = size
            points = [(x, y), (x + width, y), (x, y + height)]
            pygame.draw.polygon(screen, color, points, 2)
        elif shape == 'equilateral_triangle':
            pos, size = item[2], item[3]
            x, y = pos
            side = size
            height = int(side * (3 ** 0.5) / 2)
            points = [
                (x, y + height),
                (x + side // 2, y),
                (x + side, y + height)
            ]
            pygame.draw.polygon(screen, color, points, 2)
        elif shape == 'diamond':
            pos, size = item[2], item[3]
            x, y = pos
            half = size // 2
            points = [
                (x + half, y),
                (x + size, y + half),
                (x + half, y + size),
                (x, y + half)
            ]
            pygame.draw.polygon(screen, color, points, 2)
        else:
            # Free brush strokes (color, pos, size)
            pygame.draw.circle(screen, shape, color, item[2])

running = True
while running:
    screen.fill('white')
    mouse_pos = pygame.mouse.get_pos()
    LCM = pygame.mouse.get_pressed()[0]

    draw_painting(painting)

    
    if active_shape is None and mouse_pos[1] > MENU_HEIGHT:
        if LCM:
            painting.append((active_color, mouse_pos, active_brush))
        pygame.draw.circle(screen, active_color, mouse_pos, active_brush)

  
    elif drawing_shape and mouse_pos[1] > MENU_HEIGHT:
        x0, y0 = shape_start_pos
        x1, y1 = mouse_pos
        width = x1 - x0
        height = y1 - y0

        if active_shape == 'circle':
            radius = int(((width) ** 2 + (height) ** 2) ** 0.5)
            pygame.draw.circle(screen, active_color, shape_start_pos, radius, 2)
        elif active_shape == 'rectangle':
            pygame.draw.rect(screen, active_color, pygame.Rect(shape_start_pos, (width, height)), 2)
        elif active_shape == 'square':
            side = min(abs(width), abs(height))
            rect_pos = (x0, y0)
            if width < 0:
                rect_pos = (x0 - side, rect_pos[1])
            if height < 0:
                rect_pos = (rect_pos[0], y0 - side)
            pygame.draw.rect(screen, active_color, pygame.Rect(rect_pos, (side, side)), 2)
        elif active_shape == 'right_triangle':
            points = [(x0, y0), (x0 + width, y0), (x0, y0 + height)]
            pygame.draw.polygon(screen, active_color, points, 2)
        elif active_shape == 'equilateral_triangle':
            side = int(((width) ** 2 + (height) ** 2) ** 0.5)
            height_eq = int(side * (3 ** 0.5) / 2)
            points = [
                (x0, y0 + height_eq),
                (x0 + side // 2, y0),
                (x0 + side, y0 + height_eq)
            ]
            pygame.draw.polygon(screen, active_color, points, 2)
        elif active_shape == 'diamond':
            side = int(((width) ** 2 + (height) ** 2) ** 0.5)
            half = side // 2
            points = [
                (x0 + half, y0),
                (x0 + side, y0 + half),
                (x0 + half, y0 + side),
                (x0, y0 + half)
            ]
            pygame.draw.polygon(screen, active_color, points, 2)

    brushes, shapes, colors, rgbs, clear_button = draw_menu()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            # brush's buttons
            for i in range(len(brushes)):
                if brushes[i].collidepoint(event.pos):
                    active_brush = 20 - i * 5
                    active_shape = None

            
            for i in range(len(colors)):
                if colors[i].collidepoint(event.pos):
                    active_color = rgbs[i]

            
            for i in range(len(shapes)):
                if shapes[i].collidepoint(event.pos):
                    active_shape = ['circle', 'rectangle', 'square', 'right_triangle', 'equilateral_triangle', 'diamond'][i]

            
            if clear_button.collidepoint(event.pos):
                painting.clear()

            
            if active_shape and event.pos[1] > MENU_HEIGHT:
                drawing_shape = True
                shape_start_pos = event.pos

        
        if event.type == pygame.MOUSEBUTTONUP:
            if drawing_shape and mouse_pos[1] > MENU_HEIGHT:
                shape_end_pos = event.pos
                x0, y0 = shape_start_pos
                x1, y1 = shape_end_pos
                width = x1 - x0
                height = y1 - y0

                if active_shape == 'circle':
                    radius = int(((width) ** 2 + (height) ** 2) ** 0.5)
                    painting.append(('circle', active_color, shape_start_pos, radius))
                elif active_shape == 'rectangle':
                    painting.append(('rect', active_color, shape_start_pos, (width, height)))
                elif active_shape == 'square':
                    side = min(abs(width), abs(height))
                    rect_pos = (x0, y0)
                    if width < 0:
                        rect_pos = (x0 - side, rect_pos[1])
                    if height < 0:
                        rect_pos = (rect_pos[0], y0 - side)
                    painting.append(('square', active_color, rect_pos, side))
                elif active_shape == 'right_triangle':
                    painting.append(('right_triangle', active_color, shape_start_pos, (width, height)))
                elif active_shape == 'equilateral_triangle':
                    side = int(((width) ** 2 + (height) ** 2) ** 0.5)
                    painting.append(('equilateral_triangle', active_color, shape_start_pos, side))
                elif active_shape == 'diamond':
                    side = int(((width) ** 2 + (height) ** 2) ** 0.5)
                    painting.append(('diamond', active_color, shape_start_pos, side))
                drawing_shape = False

    pygame.display.update()
    FPS.tick(60)

pygame.quit()

