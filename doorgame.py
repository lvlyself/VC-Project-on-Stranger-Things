import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
state = {'choice_made': False, 'upgrade': None}  # Tracks locks

while True:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if not state['choice_made']:  # Only choose once
                if event.key == pygame.K_1:  # Speed
                    state['upgrade'] = 'speed'; state['choice_made'] = True
                elif event.key == pygame.K_2:  # Strength  
                    state['upgrade'] = 'strength'; state['choice_made'] = True
    
    # Draw current path based on choice
    if state['upgrade'] == 'speed':
        # Fast movement code only
        pass
    elif state['upgrade'] == 'strength':
        # Heavy combat code only  
        pass
    else:
        # Choice screen
        screen.blit(choice_text, (100, 100))  # "Press 1=Speed or 2=Strength"
    
    pygame.display.flip()
    clock.tick(60)
