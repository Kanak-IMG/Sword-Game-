from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random

app = Ursina()

# --- 1. SETTINGS ---
window.title = "Kingdom Quest: Final"
window.color = color.rgb(135, 206, 235) 

# --- 2. ASSET LOADER (FIXED) ---
def load_asset(name):
    # Try loading .glb (Best format)
    try:
        # We use 'load_model' directly, not application.load_model
        if load_model(name + '.glb'):
            print(f"SUCCESS: Found {name}.glb")
            return name + '.glb'
    except:
        pass # If it crashes, just ignore it and try the next one

    # Try loading .obj (Backup format)
    try:
        if load_model(name + '.obj'):
            print(f"SUCCESS: Found {name}.obj")
            return name + '.obj'
    except:
        pass

    # If both fail, use a box
    print(f"FAIL: Could not load {name}. Using box.")
    return 'cube'

# --- 3. ENVIRONMENT ---
# Ground
ground = Entity(
    model='plane',
    scale=(100, 1, 100),
    color=color.green,
    texture='white_cube',
    texture_scale=(50, 50),
    collider='box'
)

print("--- LOADING TREES ---")
tree_model = load_asset('tree') 

for i in range(50):
    x = random.randint(-40, 40)
    z = random.randint(-40, 40)
    if -5 < x < 5: continue 

    t = Entity(
        t = Entity(
        model=tree_model,
        # CHANGE THIS NUMBER BELOW:
        scale=1 if tree_model != 'cube' else (1,5,1), 
        position=(x, 0, z),
        # FIXED: Changed 'dark_green' to 'green' so it never crashes
        color=color.white if tree_model != 'cube' else color.green
    )

# --- 4. PLAYERS ---
player = FirstPersonController(speed=10, jump_height=2)
player.gravity = 0.6
player.cursor.visible = False

print("--- LOADING KING ---")
king_file = load_asset('king')
  king_visual = Entity(
    parent=player,
    model=king_file, 
    # CHANGE THIS NUMBER:
    scale=0.5,
    color=color.white if king_file != 'cube' else color.blue
)

print("--- LOADING QUEEN ---")
queen_file = load_asset('queen')
queen = Entity(
    model=queen_file,
    # CHANGE THIS NUMBER:
    scale=0.5, 
    position=(0, 0, 30),
    color=color.white if queen_file != 'cube' else color.pink
)

# --- 5. GAME LOOP ---
msg = Text(text="Find Queen Parinita", origin=(0,0), y=0.4, scale=2)

def update():
    if distance(player.position, queen.position) < 3:
        msg.text = "LOVE WINS!"
        msg.color = color.gold
    if player.y < -10:
        player.position = (0, 2, 0)

app.run()