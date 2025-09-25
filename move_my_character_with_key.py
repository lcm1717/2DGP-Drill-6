from pico2d import *


open_canvas()
TUK_GROUND = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')


def handle_events():
    global running, dir, dir_y
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                dir += 1
            elif event.key == SDLK_LEFT:
                dir -= 1
            elif event.key == SDLK_UP:
                dir_y += 1
            elif event.key == SDLK_DOWN:
                dir_y -= 1
            elif event.key == SDLK_ESCAPE:
                running = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dir -= 1
            elif event.key == SDLK_LEFT:
                dir += 1
            elif event.key == SDLK_UP:
                dir_y -= 1
            elif event.key == SDLK_DOWN:
                dir_y += 1

running = True
x = 800 // 2
y = 90
frame = 0
dir = 0
dir_y = 0
last_dir = 'right'
while running:
    clear_canvas()
    TUK_GROUND.draw(400, 300)


    if dir < 0 or dir_y < 0:
        character.clip_draw(frame * 100, 0, 100, 100, x, y)
        last_dir = 'left'
    elif dir > 0 or dir_y > 0:
        character.clip_draw(frame * 100, 100, 100, 100, x, y)
        last_dir = 'right'
    elif dir == 0 and dir_y == 0:

        if last_dir == 'right':
            character.clip_draw(frame * 100, 300, 100, 100, x, y)  # 오른쪽 바라봄(첫번째 줄)
        else:
            character.clip_draw(frame * 100, 200, 100, 100, x, y)  # 왼쪽 바라봄(두번째 줄)
    update_canvas()
    handle_events()
    frame = (frame + 1) % 2
    next_x = x + dir * 5
    next_y = y + dir_y * 5
    if 50 <= next_x <= 800 - 30:
        x = next_x
    if 50 <= next_y <= 600 - 30:
        y = next_y
    if dir == 0 and dir_y == 0:
        delay(0.2)
    else:
        delay(0.05)

close_canvas()