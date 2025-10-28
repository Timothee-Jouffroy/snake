from pyray import *

init_window(800,450,'Mon jeu')
set_target_fps(60)

while not window_should_close():
    begin_drawing()
    clear_background(RAYWHITE)
    draw_text('HELLO RAYLIB!', 190, 200, 20, LIGHTGRAY)
    draw_circle(400, 225, 50, RED)
    end_drawing()

close_window() 





