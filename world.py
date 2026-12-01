from config import *
from obstacle import Obstacle
from powerup import PowerUp
from explosion import Explosion
from collisions import collides


class World:
    """One game being played: its objects, its clock, its score and the collisions between them"""

    def __init__(self, players, sounds):
        self.players = players  # Players taking part in this game
        self.sounds = sounds  # SoundManager that plays the effects
        for player in players:
            player.reset()  # Every game starts from the initial state

        self.obstacles = []  # Meteors falling on screen
        self.powerups = []  # Power-ups falling on screen
        self.lasers = []  # Bolts fired by the players
        self.explosions = []

        # Game clock: milliseconds of real play. It only advances when update() is called,
        # so pauses, menus and the game over screen never count towards any timer.
        self.time = 0
        self.last_obstacle_spawn_time = 0
        self.last_powerup_spawn_time = 0
        self.score = 0

    def alive_players(self):
        """Players that still have lives left"""
        return [player for player in self.players if player.is_alive()]

    def is_lost(self):
        """Return True when every player has run out of lives"""
        return not self.alive_players()

    def survival_seconds(self):
        """Whole seconds the players have survived"""
        return self.time // 1000

    def update(self, dt):
        """Advance the game by dt milliseconds (one frame)"""
        self.time += dt
        self.spawn_objects()
        self.update_players()
        self.update_powerups()
        for obstacle in self.obstacles:
            obstacle.move()
        self.update_lasers()
        self.check_player_hits()
        self.remove_dodged_obstacles()
        self.update_explosions()

    def spawn_objects(self):
        """Create new meteors and power-ups when their delay has passed"""
        # Increasing difficulty: every POINTS_PER_DIFFICULTY_LEVEL points the delay drops, down to a minimum
        difficulty_level = self.score // POINTS_PER_DIFFICULTY_LEVEL
        spawn_delay = max(MIN_SPAWN_OBSTACLE_DELAY, SPAWN_OBSTACLE_DELAY - difficulty_level * SPAWN_DELAY_DECREASE)

        if self.time - self.last_obstacle_spawn_time > spawn_delay:
            self.obstacles.append(Obstacle())
            self.last_obstacle_spawn_time = self.time

        if self.time - self.last_powerup_spawn_time > POWERUP_SPAWN_DELAY:
            self.powerups.append(PowerUp())
            self.last_powerup_spawn_time = self.time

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

    def update_lasers(self):
        """Move the bolts and destroy the meteors they hit"""
        remaining_lasers = []
        for laser in self.lasers:
            laser.move()
            target = None
            for obstacle in self.obstacles:
                if collides(laser, obstacle):
                    target = obstacle
                    break
            if target:
                self.destroy_obstacle(target)  # The bolt disappears together with the meteor
            elif not laser.is_off_screen():
                remaining_lasers.append(laser)
        self.lasers = remaining_lasers

    def destroy_obstacle(self, obstacle):
        """Remove a meteor that was shot, leave its fragments, show the explosion and award the points"""
        self.obstacles.remove(obstacle)
        self.obstacles.extend(obstacle.split())
        self.explosions.append(Explosion(obstacle.rect.center, obstacle.rect.width, self.time))
        self.score += obstacle.points()
        self.sounds.play("explosion")

    def check_player_hits(self):
        """A meteor touching a player costs one life (invulnerability prevents losing several at once)"""
        for obstacle in self.obstacles:
            for player in self.alive_players():
                if collides(player, obstacle):
                    self.damage_player(player)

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
        for laser in self.lasers:
            laser.draw(surface)
        for player in self.alive_players():
            player.draw(surface, self.time)
        for obstacle in self.obstacles:
            obstacle.draw(surface)
        for powerup in self.powerups:
            powerup.draw(surface)
        for explosion in self.explosions:
            explosion.draw(surface, self.time)
