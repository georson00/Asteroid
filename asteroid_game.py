import arcade
import random
import math 
from abc import ABC, abstractmethod
from arcade.types import Rect
from arcade.types import XYWH


# These are Global constants to use throughout the game
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

BULLET_RADIUS = 6
BULLET_SPEED = 30
BULLET_LIFE = 60

SHIP_TURN_SPEED =   240.0
SHIP_THRUST_AMOUNT = 200 / 60.0 # 200 pixels per second
SHIP_RADIUS = 15

SHIP_ACCEL = 20.0
SHIP_MAX_SPEED = 240

INITIAL_ROCK_COUNT = 5
INTERMEDIATE_LEVEL_ROCK_COUNT = 10
HARD_LEVEL_ROCK_COUNT = 15

BIG_ROCK_SPIN = 1
BIG_ROCK_SPEED = 1.5
BIG_ROCK_RADIUS = 45

MEDIUM_ROCK_SPIN = -2
MEDIUM_ROCK_RADIUS = 25
MEDIUM_ROCK_SPEED = 1.5

SMALL_ROCK_SPIN = 3
SMALL_ROCK_RADIUS = 14
SMALL_ROCK_SPEED = 1.5

SCORE_HIT = 2

class Point:
    def __init__(self):
        self.x = 0.0
        self.y = 0.0
        
class Velocity:
    def __init__(self):
        self.dx = 0
        self.dy = 0

class FlyingObject(ABC):
    
    def __init__(self, img):
        self.center = Point()
        self.velocity = Velocity()
        self.alive = True
        self.img = img
        self.texture = arcade.load_texture(self.img)
        self.width = self.texture.width
        self.height = self.texture.height
        self.radius = 0
        self.angle = 0
        self.speed = 0
        self.direction = 0
        
        
    def advance(self):
        
        self.center.x += self.velocity.dx
        self.center.y += self.velocity.dy
       
        # This is for screen wrapping on edges
        if self.center.x > SCREEN_WIDTH:
            self.center.x -= SCREEN_WIDTH
        if self.center.x < 0:
            self.center.x += SCREEN_WIDTH
            
        # This is for screen wrapping on top and bottom
        if self.center.y > SCREEN_HEIGHT:
            self.center.y -= SCREEN_HEIGHT
        if self.center.y < 0:
            self.center.y  += SCREEN_HEIGHT    
            
    def is_alive(self):
        return self.alive
    
    def draw(self):
        arcade.draw_texture_rect(
        self.texture,
        XYWH(self.center.x, self.center.y, self.width, self.height),
        angle=self.angle,
        alpha=255,
    )

        

                
            
        
    
        
class Asteroid(FlyingObject):
    def __init__(self, img):
        super().__init__(img)
        self.explode_texture = arcade.load_texture("images/explode.jpg")

 
    def Spin(self, spin):
        # Make the asteroid spin
        self.spin = spin
        self.angle += self.spin
        
    def draw(self):
        
        arcade.draw_texture_rect(
        self.texture,
        XYWH(self.center.x, self.center.y, self.width, self.height),
        angle=self.angle,
        alpha=255,
    )

        if not self.alive:
            # Draw the explosion texture
            arcade.draw_texture_rect(self.explode_texture, XYWH(self.center.x, self.center.y, self.width, self.height), angle=self.angle, alpha=255)

        
class SmallAsteroid(Asteroid):
    def __init__(self):
        super().__init__("images/meteorGrey_small1.png")
        self.radius = SMALL_ROCK_RADIUS
        self.spin = SMALL_ROCK_SPIN
        self.speed = SMALL_ROCK_SPEED
        self.center.x = random.randint(1, 50)
        self.center.y = random.randint(1, 150)
        self.direction = random.randint(1, 50)
        rad = math.radians(self.direction)
        self.velocity.dx = math.cos(rad) * self.speed
        self.velocity.dy = math.sin(rad) * self.speed
        
    def break_apart(self, asteroids):
        self.alive = False
        
class MediumAsteroid(Asteroid):
    def __init__(self):
        super().__init__("images/meteorGrey_med1.png")
        self.radius = MEDIUM_ROCK_RADIUS
        self.speed = MEDIUM_ROCK_SPEED
        self.center.x = random.randint(1, 50)
        self.center.y = random.randint(1, 150)
        self.direction = random.randint(1, 50)
        rad = math.radians(self.direction)
        self.velocity.dx = math.cos(rad) * self.speed
        self.velocity.dy = math.sin(rad) * self.speed
        self.spin = MEDIUM_ROCK_SPIN
    
    def break_apart(self, asteroids):           
         
        # Create a small asteroid
        sma_ast1 = SmallAsteroid()
        sma_ast1.center.x = self.center.x
        sma_ast1.center.y = self.center.y
        sma_ast1.velocity.dy =  self.velocity.dy + 1.5
        sma_ast1.velocity.dx =  self.velocity.dx + 1.5
        
        # Create a second small asteroid
        sma_ast2 = SmallAsteroid()
        sma_ast2.center.x = self.center.x
        sma_ast2.center.y = self.center.y
        sma_ast2.velocity.dy =  self.velocity.dy - 1.5
        sma_ast2.velocity.dx =  self.velocity.dx - 1.5
         
        # Add the small asteroids to the ist of Asteroids
        asteroids.append(sma_ast1)
        asteroids.append(sma_ast2)
        self.alive = False        
        
class LargeAsteroid(Asteroid):
    def __init__(self):
        super().__init__("images/meteorGrey_big1.png")
        
        self.radius = BIG_ROCK_RADIUS
        self.center.x = random.randint(1, 50)
        self.center.y = random.randint(1, 150)
        self.direction = random.randint(1, 50)
        self.speed = BIG_ROCK_SPEED
        rad = math.radians(self.direction)
        self.velocity.dx = math.cos(rad) * self.speed
        self.velocity.dy = math.sin(rad) * self.speed
        self.spin = BIG_ROCK_SPIN
    
        
    def break_apart(self, asteroids):
        
        #create a medium asteroid
        med_ast1 = MediumAsteroid()
        med_ast1.center.x = self.center.x
        med_ast1.center.y = self.center.y
        med_ast1.velocity.dy = self.velocity.dy + 2
         
        # Create a second medium asteroid
        med_ast2 = MediumAsteroid()
        med_ast2.center.x = self.center.x
        med_ast2.center.y = self.center.y
        med_ast2.velocity.dy = self.velocity.dy - 2
         
        # Create a small asteroid
        sma_ast = SmallAsteroid()
        sma_ast.center.x = self.center.x
        sma_ast.center.y = self.center.y
        sma_ast.velocity.dx = self.velocity.dx + 5
         
        # Add the asteroids being created to the list of asteroids
        asteroids.append(med_ast1)
        asteroids.append(med_ast2)
        asteroids.append(sma_ast)
        self.alive = False

class Bullet(FlyingObject):
    def __init__(self, ship_ang, ship_x, ship_y):
        super().__init__("images/laserBlue01.png")
        self.angle = ship_ang
        self.center.x = ship_x
        self.center.y = ship_y
        self.radius = BULLET_RADIUS
        self.life = BULLET_LIFE
        self.alive = True
        self.speed =  BULLET_SPEED
       
        
    def fire(self, ship_dx, ship_dy):
        # Set the bullet's velocity based on the ship's velocity and angle
        rad = math.radians(self.angle)


        self.velocity.dx = ship_dx + math.sin(rad) * BULLET_SPEED
        self.velocity.dy = ship_dy + math.cos(rad) * BULLET_SPEED
         
    def advance(self):
        super().advance()
        self.life -= 1
        if self.life <= 0:
            self.alive = False
            
class Ship(FlyingObject):
    def __init__(self):
       
        

        super().__init__("images/playerShip1_orange.png")
        self.angle = 1
        self.center.x =(SCREEN_WIDTH/2)
        self.center.y = (SCREEN_HEIGHT/2)
        self.radius = SHIP_RADIUS
        
    def draw(self):
        if (self.alive):
              
            arcade.draw_texture_rect(
            self.texture,
            XYWH(self.center.x, self.center.y, self.width, self.height),
            angle=self.angle,
            alpha=255,
        )
        if not self.alive:
            
            # Draw the damaged ship texture
            arcade.draw_texture_rect(
            self.texture,
            XYWH(self.center.x, self.center.y, self.width, self.height),
            angle=self.angle,
            alpha=255,
        )


            self.center.x =(SCREEN_WIDTH/2)
            self.center.y = (SCREEN_HEIGHT/2)
            self.velocity.dx = 0
            self.velocity.dy = 0
            self.img = "images/ship_explode.jpeg"
            self.texture = arcade.load_texture(self.img)
            self.width = self.texture.width
            self.height = self.texture.height
            
            # Draw Game over at the top of the screen
            texture = arcade.load_texture("images/gameover.jpeg")
            arcade.draw_texture_rect(texture, XYWH(SCREEN_WIDTH - 400, SCREEN_HEIGHT - 70, 400, 200), angle=0, alpha=255)


            #draw a message on the screen
            texture2 = arcade.load_texture("images/broken_ship_message.png")
            arcade.draw_texture_rect(texture2, XYWH(SCREEN_WIDTH - 400, SCREEN_HEIGHT - 200, 400, 100), angle=0, alpha=255)
            
            

            
                        
    
    def advance(self):
        super().advance()
        # Light damping so drift decays slowly (1 = no damping)
        self.velocity.dx *= 0.995
        self.velocity.dy *= 0.995

        # Clamp the speed of the ship
        self.clamp_speed(SHIP_MAX_SPEED)

    def rotate_right(self, dt):
        # Make the Ship rotate to the right direction 
        self.angle += SHIP_TURN_SPEED * dt
        self.angle %= 360  # Keep the angle within 0-360 degrees

    def rotate_left(self, dt):
        # Make the Ship rotate to the left direction 
        self.angle -= SHIP_TURN_SPEED *dt 
        self.angle %= 360  # Keep the angle within 0-360 degrees
           
    def thrust_forward(self,dt):
        # Thrust the ship forward
        rad = math.radians(self.angle)
        self.velocity.dx -= math.sin(rad) * SHIP_ACCEL * dt
        self.velocity.dy += math.cos(rad) * SHIP_ACCEL * dt

    def thrust_backward(self, dt):
        # Thrust the ship backward
        rad = math.radians(self.angle)
        self.velocity.dx += math.sin(rad) * SHIP_ACCEL * dt
        self.velocity.dy -= math.cos(rad) * SHIP_ACCEL * dt

    def clamp_speed(self, max_speed):
        s = math.hypot(self.velocity.dx, self.velocity.dy)
        if s > max_speed:
            k = max_speed / s
            self.velocity.dx *= k
            self.velocity.dy *= k



  
         
class Game(arcade.Window):
    """
    This class handles all the game callbacks and interaction
    This class will then call the appropriate functions of
    each of the above classes.
    You are welcome to modify anything in this class.
    """

    def __init__(self, width, height):
        """
        Sets up the initial conditions of the game
        :param width: Screen width
        :param height: Screen height
        """
        super().__init__(width, height)
        arcade.set_background_color(arcade.color.SMOKY_BLACK)

        self.score = 0
        self.score_text = arcade.Text("Score: 0", 10, SCREEN_HEIGHT - 20, arcade.color.WHITE, 15)
        

        self.held_keys = set()

        # Set up the game state
        self.bullets = []

        # Create the ship
        self.ship = Ship()

        
        self.asteroids = []
        
        # Begin the Game with a number of Asteroids
        #INITIAL_ROCK_COUNT: for easy mode
        #INTERMEDIATE_LEVEL_ROCK_COUNT: for Intermediate mode
        #HARD_LEVEL_ROCK_COUNT: for HARD mode
        for i in range(INITIAL_ROCK_COUNT):
            # Create a large asteroid
            self.asteroids.append(LargeAsteroid())
   
        # Game sound effect
        self.bullet_sound = arcade.load_sound("sound/bullet.wav")
        self.asteroid_sound = arcade.load_sound("sound/asteroid.wav")
        self.ship_sound = arcade.load_sound("sound/ship.wav")
        self.game_over_sound = arcade.load_sound("sound/game_over.wav")
        self.congrats_sound = arcade.load_sound("sound/congratulations.wav")
        self.ship_rotation_sound = arcade.load_sound("sound/rotation.wav")
       
        
        
        

            
        
    def on_draw(self):
        """
        Called automatically by the arcade framework.
        Handles the responsibility of drawing all elements.
        """

        # clear the screen to begin drawing
        self.clear()
        

        #draw each object
        self.ship.draw()
        for asteroid in self.asteroids:
            asteroid.draw()
            

        if self.asteroids == []:
            # Draw Congratulations at the top of the screen
            img = "images/congratulations.png"
            texture = arcade.load_texture(img)
            arcade.draw_texture_rect(texture, XYWH(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH - 150, SCREEN_WIDTH - 150), angle=0, alpha=255)
            
        for bullet in self.bullets:
            bullet.draw()
            
        self.check_collisions()
        self.draw_score()
        
    def draw_score(self):
        """
        Puts the current score on the screen
        """
        self.score_text.text = f"Score: {self.score}"
        self.score_text.draw()
       
                   
    def remove_dead_bullets(self):
        
        """ Revemove all bullet that is dead"""
        self.bullets = [bullet for bullet in self.bullets if bullet.alive]
        
    
    def remove_dead_asteroids(self):
        """ Remove all asteroids that are dead"""
        before = len(self.asteroids)
        self.asteroids = [asteroid for asteroid in self.asteroids if asteroid.alive]
        if before > 0 and len(self.asteroids) == 0:
            # If all asteroids are dead, play the congratulations sound
            arcade.play_sound(self.congrats_sound)
            arcade.play_sound(self.congrats_sound)
        
                
    def check_collisions(self):
        """
        Checks to see if there is an asteroid and bullet colision,
        and asteroid and ship colison
        :return:
        """
        
        for asteroid in self.asteroids:
            for bullet in self.bullets:
                if ((bullet.alive) and (asteroid.alive)):
                    dx = asteroid.center.x - bullet.center.x
                    dy = asteroid.center.y - bullet.center.y
                    
                    if math.hypot(dx, dy) < (asteroid.radius + bullet.radius):

                        
                        """We have a hit!!!"""
                        
                        bullet.alive = False
                        asteroid.break_apart(self.asteroids)
                        self.score += SCORE_HIT
                        #Play an asteroid explosion sound
                        arcade.play_sound(self.asteroid_sound)
                        asteroid.draw()
                            
                       
                        
            if ((asteroid.alive) and (self.ship.alive)):
                dx = asteroid.center.x - self.ship.center.x
                dy = asteroid.center.y - self.ship.center.y
                
                if math.hypot(dx, dy) < (asteroid.radius + self.ship.radius):

                    
                    """We have an asteroid and the ship collision!!"""
                    

                    self.ship.alive = False
                    self.score = 0
                    # Play the Ship explosion sound
                    arcade.play_sound(self.ship_sound)
                    # Play a game-over sound
                    arcade.play_sound(self.game_over_sound)
                    
                    # Set the ship to the center of the screen
                    self.ship.center.x = SCREEN_WIDTH / 2
                    self.ship.center.y = SCREEN_HEIGHT / 2

                    # Set the ship's velocity to zero
                    self.ship.velocity.dx = 0       
                    self.ship.velocity.dy = 0

                    # Set the ship's angle to zero
                    self.ship.angle = 0

                    # Set the ship's alive status to false
                    self.ship.alive = False
        
                    
    
        
    def on_update(self, delta_time):
        """
        Update each object in the game.
        :param delta_time: tells us how much time has actually elapsed
        """
        self.check_keys(delta_time)

        # Advance the ship
        for asteroid in self.asteroids:
            asteroid.advance()
            asteroid.Spin(asteroid.spin)

        # Advance the ship    
        for bullet in self.bullets:
            bullet.advance()
            
            
        self.remove_dead_bullets()
        self.remove_dead_asteroids()
        self.ship.advance()
        
        
        #Check for collisions
        self.check_collisions()
        
                    
                    
    def check_keys(self, dt):
        """
        This function checks for keys that are being held down.
        You will need to put your own method calls in here.
        """
        if arcade.key.LEFT in self.held_keys:
            self.ship.rotate_left(dt)

        if arcade.key.RIGHT in self.held_keys:
            self.ship.rotate_right(dt)

        if arcade.key.UP in self.held_keys:
            self.ship.thrust_forward(dt)

        if arcade.key.DOWN in self.held_keys:
            self.ship.thrust_backward(dt)

        # Machine gun mode...
        #if arcade.key.SPACE in self.held_keys:
        #    pass


    def on_key_press(self, key: int, modifiers: int):
        """
        Puts the current key in the set of keys that are being held.
        You will need to add things here to handle firing the bullet.
        """
        if self.ship.alive:
            self.held_keys.add(key)

            if key == arcade.key.SPACE:
                # TODO: Fire the bullet here!
                bullet = Bullet(self.ship.angle, self.ship.center.x, self.ship.center.y)
                self.bullets.append(bullet)
                bullet.fire(self.ship.velocity.dx, self.ship.velocity.dy)
                #Make a bullet sound
                arcade.play_sound(self.bullet_sound)
              
                    
                

    def on_key_release(self, key: int, modifiers: int):
        """
        Removes the current key from the set of held keys.
        """
        if key in self.held_keys:
            self.held_keys.remove(key)


# Creates the game and starts it going
window = Game(SCREEN_WIDTH, SCREEN_HEIGHT)
arcade.run()     













