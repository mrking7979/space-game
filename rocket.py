import arcade
import math
import random

SCREEN_WIDTH = 1200 
SCREEN_HEIGHT = 700
SCREEN_TITLE = "ROCKET SHOOTER"

PLAYER_SCALING = 0.5
PLAYER_SPEED = 5
PLAYER_SHOOT_COOLDOWN = 0.2 
PLAYER_START_HEALTH = 3 

BULLET_SPEED = 10
BULLET_SCALING = 0.8

ENEMY_SPAWN_INTERVAL = 2.0
ENEMY_SPEED_MIN = 1
ENEMY_SPEED_MAX = 4
ENEMY_SCALING = 0.6
ENEMY_SHOOT_COOLDOWN = 1.5

ENEMY_TYPES = ["chaser", "shooter"]
ENEMY_BULLET_SPEED = 5
ENEMY_BULLET_COLOUR = arcade.color.ORANGE_RED

class EnemyBullet:    
    def __init__(self, x, y, angle):
        self.x = x
        self.y = y
        self.angle = angle
        self.speed = ENEMY_BULLET_SPEED
        self.radius = 5 
        self.colour = ENEMY_BULLET_COLOUR
        
    def update(self):
        self.x += math.cos(math.radians(self.angle)) * self.speed
        self.y += math.sin(math.radians(self.angle)) * self.speed
        
    def draw(self):
        arcade.draw_circle_filled(self.x, self.y, self.radius, self.colour)

    def is_off_screen(self):
        return (self.x < -20 or self.x > SCREEN_WIDTH + 20 or
                self.y < -20 or self.y > SCREEN_HEIGHT + 20)

class Enemy:
    def __init__(self):
        # Pick spawn location
        side = random.choice(['top', 'bottom', 'left', 'right'])
        if side == 'top':
            self.x, self.y = random.uniform(0, SCREEN_WIDTH), SCREEN_HEIGHT + 20
        elif side == 'bottom':
            self.x, self.y = random.uniform(0, SCREEN_WIDTH), -20
        elif side == 'right':
            self.x, self.y = SCREEN_WIDTH + 20, random.uniform(0, SCREEN_HEIGHT)
        else:
            self.x, self.y = -20, random.uniform(0, SCREEN_HEIGHT)
            
        self.enemy_type = random.choice(ENEMY_TYPES)
        self.speed = random.uniform(ENEMY_SPEED_MIN, ENEMY_SPEED_MAX)
        self.angle = 0
        self.radius = 20 * ENEMY_SCALING
        self.shoot_cooldown = random.uniform(0, ENEMY_SHOOT_COOLDOWN)

    def update(self, player_x, player_y, delta_time):
     
        dx = player_x - self.x
        dy = player_y - self.y
        self.angle = math.degrees(math.atan2(dy, dx))
      
        self.x += math.cos(math.radians(self.angle)) * self.speed
        self.y += math.sin(math.radians(self.angle)) * self.speed
        
        if self.enemy_type == "shooter":
            self.shoot_cooldown -= delta_time

    def shoot(self):
        if self.enemy_type == "shooter" and self.shoot_cooldown <= 0:
            self.shoot_cooldown = ENEMY_SHOOT_COOLDOWN
            return EnemyBullet(self.x, self.y, self.angle)
        return None

    def draw(self):
        color = arcade.color.RED if self.enemy_type == "shooter" else arcade.color.GREEN
        
        arcade.draw_triangle_filled(
            self.x + math.cos(math.radians(self.angle)) * self.radius * 2,
            self.y + math.sin(math.radians(self.angle)) * self.radius * 2,
            self.x + math.cos(math.radians(self.angle + 135)) * self.radius,
            self.y + math.sin(math.radians(self.angle + 135)) * self.radius,
            self.x + math.cos(math.radians(self.angle - 135)) * self.radius,
            self.y + math.sin(math.radians(self.angle - 135)) * self.radius,
            color
        )

class Bullet:
    def __init__(self, x, y, angle):
        self.x = x
        self.y = y
        self.angle = angle
        self.speed = BULLET_SPEED
        self.radius = 5 * BULLET_SCALING

    def update(self):
        self.x += math.cos(math.radians(self.angle)) * self.speed
        self.y += math.sin(math.radians(self.angle)) * self.speed
    
    def draw(self):
        arcade.draw_circle_filled(self.x, self.y, self.radius, arcade.color.PLATINUM)
        
    def is_off_screen(self):
        return (self.x < -50 or self.x > SCREEN_WIDTH + 50 or
                self.y < -50 or self.y > SCREEN_HEIGHT + 50)

class GameWindow(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.BLACK)
        
        self.player_x = SCREEN_WIDTH // 2
        self.player_y = SCREEN_HEIGHT // 2
        self.player_angle = 0
        self.player_radius = 30 * PLAYER_SCALING
        self.player_health = PLAYER_START_HEALTH
        
        self.score = 0
        self.game_over = False
        self.bullets = []       
        self.enemy_bullets = []  
        self.enemies = []
        self.shoot_cooldown = 0
        self.enemy_spawn_timer = ENEMY_SPAWN_INTERVAL
        self.keys_pressed = set()

    def on_draw(self):
        self.clear()
        
        if self.game_over:
            arcade.draw_text("GAME OVER", SCREEN_WIDTH/2, SCREEN_HEIGHT/2, 
                             arcade.color.RED_VIOLET, 50, anchor_x="center")
            arcade.draw_text(f"Final Score: {self.score}", SCREEN_WIDTH/2, SCREEN_HEIGHT/2 - 60, 
                             arcade.color.WHITE, 20, anchor_x="center")
            return

        arcade.draw_triangle_filled(
            self.player_x + math.cos(math.radians(self.player_angle)) * self.player_radius * 2,
            self.player_y + math.sin(math.radians(self.player_angle)) * self.player_radius * 2,
            self.player_x + math.cos(math.radians(self.player_angle + 150)) * self.player_radius,
            self.player_y + math.sin(math.radians(self.player_angle + 150)) * self.player_radius,
            self.player_x + math.cos(math.radians(self.player_angle - 150)) * self.player_radius,
            self.player_y + math.sin(math.radians(self.player_angle - 150)) * self.player_radius,
            arcade.color.PALE_BROWN,
        ) 

        for bullet in self.bullets: bullet.draw()
        for bullet in self.enemy_bullets: bullet.draw()
        for enemy in self.enemies: enemy.draw()
        
        arcade.draw_text(f"Score: {self.score}", 25, SCREEN_HEIGHT - 30, arcade.color.BLANCHED_ALMOND, 16)
        arcade.draw_text(f"Health: {round(self.player_health, 1)}", 25, SCREEN_HEIGHT - 60, arcade.color.GHOST_WHITE, 16)

    def on_update(self, delta_time):
        if self.game_over:
            return

        self.shoot_cooldown -= delta_time
        self.enemy_spawn_timer -= delta_time

        if arcade.key.W in self.keys_pressed: self.player_y += PLAYER_SPEED
        if arcade.key.S in self.keys_pressed: self.player_y -= PLAYER_SPEED
        if arcade.key.A in self.keys_pressed: self.player_x -= PLAYER_SPEED
        if arcade.key.D in self.keys_pressed: self.player_x += PLAYER_SPEED
        if arcade.key.SPACE in self.keys_pressed: self.player_shoot()

        self.player_x = max(self.player_radius, min(SCREEN_WIDTH - self.player_radius, self.player_x))
        self.player_y = max(self.player_radius, min(SCREEN_HEIGHT - self.player_radius, self.player_y))

        if self.enemy_spawn_timer <= 0:
            self.enemies.append(Enemy())
            self.enemy_spawn_timer = ENEMY_SPAWN_INTERVAL
      
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.is_off_screen():
                self.bullets.remove(bullet)
 
        for e_bullet in self.enemy_bullets[:]:
            e_bullet.update()
            if e_bullet.is_off_screen():
                self.enemy_bullets.remove(e_bullet)

       
        for enemy in self.enemies:
            enemy.update(self.player_x, self.player_y, delta_time)
            new_bullet = enemy.shoot()
            if new_bullet:
                self.enemy_bullets.append(new_bullet)

        self.check_collisions()

    def check_collisions(self):

        for p_bullet in self.bullets[:]:
            for e_bullet in self.enemy_bullets[:]:
                dist = math.sqrt((p_bullet.x - e_bullet.x)**2 + (p_bullet.y - e_bullet.y)**2)
                

                if dist < p_bullet.radius + e_bullet.radius:
                    if p_bullet in self.bullets: self.bullets.remove(p_bullet)
                    if e_bullet in self.enemy_bullets: self.enemy_bullets.remove(e_bullet)
                    
                    break


        for bullet in self.bullets[:]:
            for enemy in self.enemies[:]:
                dist = math.sqrt((bullet.x - enemy.x)**2 + (bullet.y - enemy.y)**2)
                if dist < bullet.radius + enemy.radius:
                    if bullet in self.bullets: self.bullets.remove(bullet)
                    if enemy in self.enemies: self.enemies.remove(enemy)
                    self.score += 1
                    break

        for enemy in self.enemies[:]:
            dist = math.sqrt((enemy.x - self.player_x)**2 + (enemy.y - self.player_y)**2)
            if dist < enemy.radius + self.player_radius:
                self.enemies.remove(enemy)
                self.player_health -= 1
                if self.player_health <= 0:
                    self.game_over = True


        for bullet in self.enemy_bullets[:]:
            dist = math.sqrt((bullet.x - self.player_x)**2 + (bullet.y - self.player_y)**2)
            if dist < bullet.radius + self.player_radius:
                self.enemy_bullets.remove(bullet)
                self.player_health -= 0.33
                if self.player_health <= 0:
                    self.game_over = True
    def player_shoot(self):
        if self.shoot_cooldown <= 0:
            bullet_x = self.player_x + math.cos(math.radians(self.player_angle)) * self.player_radius
            bullet_y = self.player_y + math.sin(math.radians(self.player_angle)) * self.player_radius
            self.bullets.append(Bullet(bullet_x, bullet_y, self.player_angle))
            self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN

    def on_key_press(self, key, modifiers):
        self.keys_pressed.add(key)

    def on_key_release(self, key, modifiers):
        self.keys_pressed.discard(key)

    def on_mouse_motion(self, x, y, dx, dy):
        dx_rel = x - self.player_x
        dy_rel = y - self.player_y
        self.player_angle = math.degrees(math.atan2(dy_rel, dx_rel))

def main():
    GameWindow()
    arcade.run()

if __name__ == "__main__":
    main()