import apgu
print("APGU imported")
screen = apgu.display.set_mode(500, 500)
button = apgu.baseui.Button(action=print,action_args=["Button clicked"],color=(255,0,0),text="Click me")
print("Button created")
while True:
    button.blit(screen, (100, 100))
    for event in apgu.pygame.event.get():
        if event.type == apgu.pygame.QUIT:
            apgu.pygame.quit()
            exit()
        button.update(event)
    apgu.display.update()