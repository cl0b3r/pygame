import pygame

from config import *
from obstacle import Obstacle
from powerup import PowerUp
from explosion import Explosion
from enemy import Enemy
from collisions import collides


class World:
    """One game being played: its objects, its clock, its score and the collisions between them"""

    def __init__(self, players, level, sounds):
        self.players = players  # Players taking part in this game
        self.level = level  # Level being played: it sets the difficulty
        self.sounds = sounds  # SoundManager that plays the effects
        for player in players:
            player.reset()  # Every game starts from the initial state

        self.obstacles = []  # Meteors falling on screen
        self.powerups = []  # Power-ups falling on screen
        self.lasers = []  # Bolts fired by the players
        self.enemies = []  # Enemy ships
        self.enemy_lasers = []  # Bolts fired by the enemy ships
        self.explosions = []

        # Game clock: milliseconds of real play. It only advances when update() is called,
        # so pauses, menus and the game over screen never count towards any timer.
        self.time = 0
        self.last_obstacle_spawn_time = 0
        self.last_powerup_spawn_time = 0
        self.last_enemy_spawn_time = 0
        self.score = 0

    def alive_players(self):
        """Players that still have lives left"""
        return [player for player in self.players if player.is_alive()]

    def is_lost(self):
        """Return True when every player has run out of lives"""
        return not self.alive_players()

    def is_completed(self):
        """Return True when the players have survived the whole duration of the level"""
        return self.time >= LEVEL_DURATION and not self.is_lost()

    def progress(self):
        """Fraction of the level already survived, from 0 to 1"""
        return min(1, self.time / LEVEL_DURATION)

    def update(self, dt):
        """Advance the game by dt milliseconds (one frame)"""
        self.time += dt
        self.spawn_objects()
        self.update_players()
        self.update_powerups()
        for obstacle in self.obstacles:
            obstacle.move()
        self.update_enemies()
        self.update_lasers()
        self.update_enemy_lasers()
        self.check_player_hits()
        self.remove_dodged_obstacles()
        self.update_explosions()

    def spawn_objects(self):
        """Create new meteors, power-ups and enemy ships when their delay has passed"""
        # Increasing difficulty: every POINTS_PER_DIFFICULTY_LEVEL points the delay drops, down to a minimum
        difficulty_level = self.score // POINTS_PER_DIFFICULTY_LEVEL
        spawn_delay = max(self.level.min_meteor_delay,
                          self.level.meteor_delay - difficulty_level * SPAWN_DELAY_DECREASE)

        if self.time - self.last_obstacle_spawn_time > spawn_delay:
            self.obstacles.append(Obstacle(speed_range=self.level.meteor_speed))
            self.last_obstacle_spawn_time = self.time

        if self.time - self.last_powerup_spawn_time > POWERUP_SPAWN_DELAY:
            self.powerups.append(PowerUp())
            self.last_powerup_spawn_time = self.time

        enemy_ready = self.time - self.last_enemy_spawn_time > self.level.enemy_delay
        if enemy_ready and len(self.enemies) < self.level.max_enemies:
            self.enemies.append(Enemy(self.level, self.time))
            self.last_enemy_spawn_time = self.time

    def update_players(self):
        """Expire effects, move each living player and let them shoot"""
        for index, player in enumerate(self.players):
            if not player.is_alive():
                continue
            player.update_effects(self.time)
            if index == 0:
                player.moveArrows()
            else:
                player.moveWASD()
            laser = player.try_shoot(self.time)
            if laser:
                self.lasers.append(laser)
                self.sounds.play("shot")

    def update_powerups(self):
        """Move the power-ups and give their effect to the first player that touches them"""
        remaining_powerups = []
        for powerup in self.powerups:
            powerup.move()
            collector = None
            for player in self.alive_players():
                if collides(player, powerup):
                    collector = player
                    break
            if collector:
                powerup.apply(collector, self.time)
            elif not powerup.is_off_screen():
                remaining_powerups.append(powerup)
        self.powerups = remaining_powerups

    def update_enemies(self):
        """Move the enemy ships and let them shoot"""
        for enemy in self.enemies:
            enemy.move()
            laser = enemy.try_shoot(self.time, self.nearest_player_rect(enemy))
            if laser:
                self.enemy_lasers.append(laser)
                self.sounds.play("enemy_shot")

    def nearest_player_rect(self, enemy):
        """Rect of the living player closest to the enemy (its target), or None"""
        rects = [player.rect for player in self.alive_players()]
        if not rects:
            return None
        return min(rects, key=lambda rect: pygame.math.Vector2(rect.center).distance_to(enemy.rect.center))

    def update_lasers(self):
        """Move the players' bolts and damage the meteors or enemy ships they hit"""
        remaining_lasers = []
        for laser in self.lasers:
            laser.move()
            meteor = self.find_collision(laser, self.obstacles)
            enemy = self.find_collision(laser, self.enemies)
            if meteor:
                self.destroy_obstacle(meteor)  # The bolt disappears together with the meteor
            elif enemy:
                self.hit_enemy(enemy, laser)
            elif not laser.is_off_screen():
                remaining_lasers.append(laser)
        self.lasers = remaining_lasers

    def update_enemy_lasers(self):
        """Move the enemy bolts and damage the players they hit"""
        remaining_lasers = []
        for laser in self.enemy_lasers:
            laser.move()
            player = self.find_collision(laser, self.alive_players())
            if player:
                self.damage_player(player)  # The bolt disappears even if a shield blocks it
            elif not laser.is_off_screen():
                remaining_lasers.append(laser)
        self.enemy_lasers = remaining_lasers

    def find_collision(self, item, others):
        """Return the first object of others that collides with item, or None"""
        for other in others:
            if collides(item, other):
                return other
        return None

    def hit_enemy(self, enemy, laser):
        """A bolt reaches an enemy ship, which is destroyed when it has no health left"""
        if enemy.take_hit():
            self.destroy_enemy(enemy)
            self.score += ENEMY_POINTS
        else:
            self.explosions.append(Explosion(laser.rect.midtop, LASER_WIDTH, self.time))  # Small spark

    def destroy_enemy(self, enemy):
        """Remove an enemy ship with its explosion"""
        self.enemies.remove(enemy)
        self.explosions.append(Explosion(enemy.rect.center, enemy.rect.width, self.time))
        self.sounds.play("explosion")
        self.last_enemy_spawn_time = self.time  # Give the player a break before the next ship

    def destroy_obstacle(self, obstacle):
        """Remove a meteor that was shot, leave its fragments, show the explosion and award the points"""
        self.obstacles.remove(obstacle)
        self.obstacles.extend(obstacle.split())
        self.explosions.append(Explosion(obstacle.rect.center, obstacle.rect.width, self.time))
        self.score += obstacle.points()
        self.sounds.play("explosion")

    def check_player_hits(self):
        """Meteors and enemy ships touching a player cost one life (invulnerability prevents losing several)"""
        for obstacle in self.obstacles:
            for player in self.alive_players():
                if collides(player, obstacle):
                    self.damage_player(player)
        for enemy in list(self.enemies):  # A copy, because crashed ships are removed from the list
            player = self.find_collision(enemy, self.alive_players())
            if player:
                self.damage_player(player)
                self.destroy_enemy(enemy)  # The ship is destroyed in the crash (no points)

    def damage_player(self, player):
        """Hurt a player; the damage sound only plays if a life was really lost"""
        if player.take_hit(self.time):
            self.sounds.play("damage")

    def remove_dodged_obstacles(self):
        """Remove the meteors that left the screen and award one point for each"""
        visible_obstacles = []
        for obstacle in self.obstacles:
            if obstacle.is_off_screen():
                self.score += METEOR_DODGE_POINTS
            else:
                visible_obstacles.append(obstacle)
        self.obstacles = visible_obstacles

    def update_explosions(self):
        """Animate the explosions and forget the finished ones"""
        for explosion in self.explosions:
            explosion.update()
        self.explosions = [e for e in self.explosions if not e.is_finished(self.time)]

    def draw(self, surface):
        """Draw every object of the game"""
        for laser in self.lasers + self.enemy_lasers:
            laser.draw(surface)
        for player in self.alive_players():
            player.draw(surface, self.time)
        for obstacle in self.obstacles:
            obstacle.draw(surface)
        for enemy in self.enemies:
            enemy.draw(surface)
        for powerup in self.powerups:
            powerup.draw(surface)
        for explosion in self.explosions:
            explosion.draw(surface, self.time)
