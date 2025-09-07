/**
 * Declare variables with type annotations
 */
/**
 * Initialize other variables
 */
// Define damage function
function damage_player () {
    if (!(invincible)) {
        healthbar.value -= 1
if (healthbar.value <= 0) {
            game.over(false)
        } else {
            invincible = true
            mySprite.startEffect(effects.confetti, 500)
            enemy_can_move = false
            pause(500)
            enemy_can_move = true
            pause(1000)
            invincible = false
        }
    }
}
// Overlap with enemy
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, other_sprite) {
    damage_player()
})
let rand_y = 0
let rand_x = 0
let heal_sprite: Sprite = null
let invincible = false
let enemy_can_move = false
let mySprite: Sprite = null
let healthbar : StatusBarSprite = null
let heal_kind = SpriteKind.create()
// Create player sprite
mySprite = sprites.create(assets.image`myImage`, SpriteKind.Player)
mySprite.setPosition(40, 60)
controller.moveSprite(mySprite)
mySprite.setFlag(SpriteFlag.StayInScreen, true)
// Create enemy sprite
let enemy = sprites.create(assets.image`myImage1`, SpriteKind.Enemy)
enemy.setPosition(100, 60)
// Add health bar
healthbar = statusbars.create(20, 4, StatusBarKind.Health)
healthbar.max = 5
healthbar.value = 5
healthbar.attachToSprite(mySprite)
enemy_can_move = true
// Enemy movement update
game.onUpdate(function () {
    let dx: number;
let dy: number;
let distance: number;
let velocity_x: number;
let velocity_y: number;
if (enemy_can_move) {
        dx = mySprite.x - enemy.x
        dy = mySprite.y - null.y
        distance = (dx * dx + dy * dy) ** 0.5
        if (distance != 0) {
            velocity_x = dx / distance * 40
            velocity_y = dy / distance * 40
            enemy.setVelocity(velocity_x, velocity_y)
        } else {
            enemy.setVelocity(0, 0)
        }
    } else {
        enemy.setVelocity(0, 0)
    }
})
// Spawn heal every 5 seconds
game.onUpdateInterval(5000, function () {
    if (heal_sprite) {
        heal_sprite.destroy()
    }
    rand_x = randint(10, 150)
    rand_y = randint(10, 110)
    heal_sprite = sprites.create(assets.image`healImage`, heal_kind)
    heal_sprite.setPosition(rand_x, rand_y)
})
