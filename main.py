# Declare custom sprite kind at the very top
heal_kind = SpriteKind.create()

# Declare variables with type annotations
enemy: Sprite = None
heal_sprite: Sprite = None
mySprite: Sprite = None
healthbar: StatusBarSprite = None

# Create player sprite
mySprite = sprites.create(assets.image("myImage"), SpriteKind.player)
mySprite.set_position(40, 60)
controller.move_sprite(mySprite)
mySprite.set_flag(SpriteFlag.STAY_IN_SCREEN, True)

# Create enemy sprite
enemy = sprites.create(assets.image("myImage1"), SpriteKind.enemy)
enemy.set_position(100, 60)

# Add health bar
healthbar = statusbars.create(20, 4, StatusBarKind.health)
healthbar.max = 5
healthbar.value = 5
healthbar.attach_to_sprite(mySprite)

# Initialize other variables
invincible = False
enemy_can_move = True

# Define damage function
def damage_player():
    global invincible, enemy_can_move
    if not invincible:
        healthbar.value -= 1
        if healthbar.value <= 0:
            game.over(False)
        else:
            invincible = True
            mySprite.start_effect(effects.confetti, 500)
            enemy_can_move = False
            pause(500)
            enemy_can_move = True
            pause(1000)
            invincible = False

# Overlap with enemy
def on_on_overlap(sprite, other_sprite):
    damage_player()

sprites.on_overlap(SpriteKind.enemy, SpriteKind.player, on_on_overlap)

# Overlap with heal sprite
def on_on_overlap2(sprite2, heal):
    if healthbar.value < healthbar.max:
        healthbar.value += 1
        sprite2.start_effect(effects.hearts, 500)
        heal.destroy()

sprites.on_overlap(SpriteKind.player, heal_kind, on_on_overlap2)

# Enemy movement update
def on_on_update():
    if enemy_can_move:
        dx = mySprite.x - enemy.x
        dy = mySprite.y - enemy.y
        distance = (dx * dx + dy * dy) ** 0.5
        if distance != 0:
            velocity_x = dx / distance * 40
            velocity_y = dy / distance * 40
            enemy.set_velocity(velocity_x, velocity_y)
        else:
            enemy.set_velocity(0, 0)
    else:
        enemy.set_velocity(0, 0)

game.on_update(on_on_update)

# Spawn heal every 5 seconds
def on_update_interval():
    global heal_sprite
    if heal_sprite:
        heal_sprite.destroy()
    rand_x = randint(10, 150)
    rand_y = randint(10, 110)
    heal_sprite = sprites.create(assets.image("healImage"), heal_kind)
    heal_sprite.set_position(rand_x, rand_y)

game.on_update_interval(5000, on_update_interval)