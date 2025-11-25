import pygame, sys, random

# === CONFIGURACIÓN INICIAL ===
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🧙‍♂️ The Wizard's Tower - Retro Edition")

# === SONIDO Y MÚSICA ===
pygame.mixer.init()
pygame.mixer.music.load("assets/music.mp3")
pygame.mixer.music.play(-1)  # Sonará en bucle infinito
hit_sound = pygame.mixer.Sound("assets/hit.mp3")

# === FUENTES Y RELOJ ===
font = pygame.font.Font(None, 40)
clock = pygame.time.Clock()

# === IMÁGENES ===
player_img = pygame.image.load("assets/wizard.png").convert_alpha()
enemy_img = pygame.image.load("assets/enemy.png").convert_alpha()
backgrounds = [
    pygame.image.load("assets/background1.png").convert(),
    pygame.image.load("assets/background2.png").convert(),
    pygame.image.load("assets/background3.png").convert(),
    pygame.image.load("assets/background4.png").convert(),
    pygame.image.load("assets/background5.png").convert()
]

# Redimensionar imágenes al tamaño de la pantalla
backgrounds = [pygame.transform.scale(bg, (WIDTH, HEIGHT)) for bg in backgrounds]
player_img = pygame.transform.scale(player_img, (60, 60))
enemy_img = pygame.transform.scale(enemy_img, (50, 50))

# === VARIABLES DEL JUEGO ===
player = pygame.Rect(WIDTH//2 - 25, HEIGHT - 80, 60, 60)
player_speed = 6
enemy_speed = 3
enemy_list = []

score = 0
lives = 3
level = 1
max_level = 5
game_over = False
menu_active = True
showing_instructions = False

# === FUNCIONES ===
def spawn_enemy():
    x = random.randint(0, WIDTH - 50)
    enemy = pygame.Rect(x, -50, 50, 50)
    enemy_list.append(enemy)

def move_enemies():
    global lives, game_over
    for enemy in enemy_list[:]:
        enemy.y += enemy_speed
        if enemy.y > HEIGHT:
            enemy_list.remove(enemy)
            lives -= 1
            hit_sound.play()
            if lives <= 0:
                game_over = True

def draw_text(text, x, y, color=(255, 255, 255)):
    render = font.render(text, True, color)
    screen.blit(render, (x, y))

def reset_level():
    global enemy_list, lives
    enemy_list = []
    lives = 3

def show_menu():
    screen.blit(backgrounds[0], (0, 0))
    draw_text("🧙‍♂️ THE WIZARD'S TOWER 🏰", 200, 200, (255, 255, 255))
    draw_text("Presiona [ESPACIO] para jugar", 240, 280, (255, 255, 255))
    draw_text("Presiona [I] para ver instrucciones", 220, 330, (255, 255, 0))
    draw_text("Presiona [ESC] para salir", 260, 380, (255, 100, 100))
    pygame.display.flip()

def show_instructions():
    screen.fill((0, 0, 0))
    draw_text("=== INSTRUCCIONES ===", 260, 150, (200, 200, 255))
    draw_text("⬅️ ➡️ Mueve al mago con las flechas", 220, 220)
    draw_text("🧨 Evita los enemigos que caen", 250, 270)
    draw_text("⭐ Supera los 5 niveles para ganar", 240, 320)
    draw_text("Presiona [ESC] para volver", 270, 400, (0, 255, 0))
    pygame.display.flip()

def show_game_over():
    screen.fill((0, 0, 0))
    draw_text("💀 GAME OVER 💀", 310, 250, (255, 0, 0))
    draw_text(f"Tu puntuación: {score}", 320, 300)
    draw_text("Presiona [R] para reiniciar o [ESC] para salir", 160, 350, (0, 255, 0))
    pygame.display.flip()

# === BUCLE PRINCIPAL ===
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if menu_active:
        keys = pygame.key.get_pressed()
        if showing_instructions:
            if keys[pygame.K_ESCAPE]:
                showing_instructions = False
            show_instructions()
        else:
            show_menu()
            if keys[pygame.K_i]:
                showing_instructions = True
            if keys[pygame.K_SPACE]:
                menu_active = False
                score = 0
                level = 1
                lives = 3
                enemy_speed = 3
                reset_level()
        continue

    if game_over:
        show_game_over()
        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            score = 0
            level = 1
            lives = 3
            enemy_speed = 3
            enemy_list = []
            game_over = False
            menu_active = False
        elif keys[pygame.K_ESCAPE]:
            menu_active = True
            game_over = False
        continue

    # === MOVIMIENTO DEL JUGADOR ===
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= player_speed
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += player_speed

    # === ENEMIGOS ===
    if random.randint(1, 30) == 1:
        spawn_enemy()
    move_enemies()

    # === COLISIONES ===
    for enemy in enemy_list[:]:
        if player.colliderect(enemy):
            enemy_list.remove(enemy)
            lives -= 1
            hit_sound.play()
            if lives <= 0:
                game_over = True

    # === SUBIR DE NIVEL ===
    score += 1
    if score % 300 == 0:
        level += 1
        enemy_speed += 1
        reset_level()
        if level > max_level:
            game_over = True

    # === DIBUJAR PANTALLA ===
    current_bg = backgrounds[min(level - 1, 4)]
    screen.blit(current_bg, (0, 0))
    screen.blit(player_img, player)
    for enemy in enemy_list:
        screen.blit(enemy_img, enemy)

    draw_text(f"Puntaje: {score}", 20, 20)
    draw_text(f"Vidas: {lives}", 20, 60)
    draw_text(f"Nivel: {level}", 20, 100)
    pygame.display.flip()

    clock.tick(60)
