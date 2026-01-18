from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random
import math 

app = Ursina()

# --- 1. SETTINGS ---
window.title = "Kanak's Royal Guard"
window.color = color.black
scene.fog_density = 0.04
scene.fog_color = color.black 

# --- 2. ASSET LOADER ---
def load_asset(name, fallback_shape):
    try:
        if load_model(name + '.glb'): return name + '.glb'
        if load_model(name + '.obj'): return name + '.obj'
    except:
        pass
    return fallback_shape

# --- 3. THE CASTLE ---
ground = Entity(model='plane', scale=(50,1,50), color=color.dark_gray, texture='white_cube', texture_scale=(20,20), collider='box')

# Walls
Entity(model='cube', scale=(50,10,1), position=(0,0,25), color=color.gray, texture='brick')
Entity(model='cube', scale=(50,10,1), position=(0,0,-25), color=color.gray, texture='brick')
Entity(model='cube', scale=(1,10,50), position=(25,0,0), color=color.gray, texture='brick')
Entity(model='cube', scale=(1,10,50), position=(-25,0,0), color=color.gray, texture='brick')

# --- 4. QUEEN PARINITA ---
queen_file = load_asset('queen', 'cube')
parinita = Entity(
    model=queen_file,
    scale=0.5 if queen_file != 'cube' else (1,2,1),
    color=color.white if queen_file != 'cube' else color.pink,
    position=(0,0,0),
    collider='box'
)
# Health Bar
health_bar = Entity(parent=parinita, model='quad', color=color.red, scale=(2,0.2), y=2.5, billboard=True)
parinita_health = 100

Text(parent=parinita, text="Protect Parinita!", color=color.gold, y=3, scale=2, billboard=True)

# --- 5. KING KANAK ---
player = FirstPersonController(speed=15, position=(0,0,-5))
player.cursor.visible = False
player.gravity = 0

# Your Sword (FIXED COLOR HERE)
sword = Entity(
    parent=camera.ui, 
    model='cube', 
    color=color.cyan, # <--- Changed 'teal' to 'cyan' to fix the crash
    scale=(0.2,0.8), 
    position=(0.5,-0.4), 
    rotation=(30,-20,0)
)

# --- 6. ENEMIES ---
enemies = []

def spawn_enemy():
    angle = random.randint(0, 360)
    radius = 20
    x = radius * math.cos(angle)
    z = radius * math.sin(angle)
    
    enemy = Entity(
        model='cube', 
        color=color.red,
        scale=(1,2,1),
        position=(x, 1, z),
        collider='box'
    )
    enemy.speed = random.uniform(2, 4)
    enemies.append(enemy)

# --- 7. GAME LOOP ---
score = 0
score_text = Text(text='Kills: 0', position=(-0.85, 0.45), scale=2, color=color.gold)
game_over = False

def update():
    global parinita_health, score, game_over
    
    if game_over: return

    # Spawn Enemies (roughly every 100 frames)
    if frame_index % 100 == 0:
        spawn_enemy()

    # Move Enemies
    for e in enemies:
        e.look_at(parinita)
        e.position += e.forward * time.dt * e.speed
        
        # Enemy hits Parinita
        if distance(e.position, parinita.position) < 1.5:
            parinita_health -= 1
            e.position -= e.forward * 2 # Knockback
            health_bar.scale_x = (parinita_health / 100) * 2
            
            if parinita_health <= 0:
                Text(text="GAME OVER\nYou Failed Her!", scale=3, origin=(0,0), color=color.red)
                game_over = True
                
    # Sword Attack
    if held_keys['left mouse']:
        sword.rotation = (80, -40, 0) # Swing
        sword.position = (0.4, -0.3)
        
        for e in enemies:
            if distance(player.position, e.position) < 4:
                if abs(player.rotation_y - e.rotation_y) > 100: 
                    enemies.remove(e)
                    destroy(e)
                    score += 1
                    score_text.text = f'Kills: {score}'
    else:
        sword.rotation = (30, -20, 0) # Reset
        sword.position = (0.5, -0.4)

app.run()