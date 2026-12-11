"""A animation of a plane landing, controlled by the user.

The plane begins in a flying state. The user presses the down arrow key to
start descending. When the plane is close to the ground, the user must
press the up arrow key to raise the nose, otherwise the plane will crash.
After the plane touches the ground, the user presses the down arrow key
to lower the nose. Then they must press the return key to start braking.
The plane will come to a stop. At this point, the user can press the right
arrow key to start the plane again. It will accelerate on the ground until
it is going fast enough, at which point the user presses the up arrow key
to take off. The plane will then rise to a cruising altitude and fly until
the user presses the down arrow key to start descending again.

ENHANCEMENTS:

(1) : Independently implemented automatic acceleration by 0.1
every frame while plane is in "rising" state, and when plane is
in "flying" state and has not reached maximum speed. Likewise,
implemented automatic deceleration by 0.1 every frame while plane is
in "descending" state.

(2) : Added code from copilot to continuously display exact speed and
create a speedometer.

(3) : Added code from copilot to continuously display exact altitude.

(4) : Added code from copilot to display appropriate altitude for
landing. Used code from copilot as a reference to create code to
display appropriate speed range for take off.

(5) : Added code from copilot to create three clouds, each comprised of
four overlapping circles of three colors.

(6) : Adjusted MAX_PLANE_SPEED variable to allow higher maximum speed,
and more variability.

(7) : Independently revised event handling loop to allow wider range of
controls in and among various states. Plane can now reaccelerate before
decelerating completely to 0, allowing plane to transition from "braking", "stopped",
"down" state to "starting" state. Plane can now decelerate before reaching maximum
speed, allowing plane to transition from "starting" state to "braking" state.
Plane can take off immediately after transitioning into "down" state when its
current speed is within acceptable range or when decelerating down to that speed range.

"""

import math
from dataclasses import dataclass
import pygame

WIDTH, HEIGHT = 1024, 600
SKY_COLOR = (135, 240, 255)
GRASS_COLOR = (128, 255, 100)
GRASS_HEIGHT = 100
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GRASS_RECTANGLE = (0, GRASS_TOP, WIDTH, GRASS_HEIGHT)
GROUND_LEVEL = HEIGHT - (GRASS_HEIGHT // 2)
TREE_SPACING = 173
MAX_PLANE_SPEED = 40
CRUISING_ALTITUDE = 50
TAKEOFF_MIN_SPEED = 18
TAKEOFF_MAX_SPEED = 25
LANDING_MIN_ALTITUDE = 300
LANDING_MAX_ALTITUDE = 400

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Plane Landing")
clock = pygame.time.Clock()
HUD_FONT = pygame.font.SysFont(None, 24)


def draw_hud(plane):
    # Background box for speedometer and altitude indicator.
    # Draws a filled in black rectangle at (x=10, y=10)
    # Draws the border of rectangle with exact width/height, at same (x,y) in white
    pygame.draw.rect(screen, (0, 0, 0), (10, 10, 180, 80))
    pygame.draw.rect(screen, (255, 255, 255), (10, 10, 180, 80), 2)

    # Speed text
    # Stores text image of resulting statement of f-string
    # f-string incorporates current speed (including one digit after decimal)
    # Exact speed is displayed at (x=20, y=25) on screen.
    speed_text = HUD_FONT.render(
        f"Speed: {plane.speed:.1f}", True, (255, 255, 255)
    )
    screen.blit(speed_text, (20, 25))

    # Speed bar
    # Defines parameters for speedometer to be used later
    bar_width = 100
    bar_height = 12
    bar_x = 30
    bar_y = 45
    # Draws background rectangle for speedometer with predefined parameters
    pygame.draw.rect(
            screen, (100, 100, 100),
            (bar_x, bar_y, bar_width, bar_height)
        )

    # Creates a fill_width variable to be used when creating speedometer indicator
    # Creates an indicator rectangle with same (x,y) and bar_height as background rectangle
    # Indicator rectangle's width changes continuously according to fluctuating plane.speed
    fill_width = (plane.speed / MAX_PLANE_SPEED) * bar_width
    pygame.draw.rect(
            screen, (0, 255, 0),
            (bar_x, bar_y, fill_width, bar_height)
        )

    # Altitude Indicator
    # Stores text image of resulting statement of f-string
    # F-string incorporates current altitude (plane.y)
    # Altitude is displayed at (x=20, y=60) on screen
    altitude_text = HUD_FONT.render(
    f"Altitude: {int(plane.y)}", True, (255, 255, 255)
    )
    screen.blit(altitude_text, (20, 60))

    # Landing instruction
    # Font.render() takes message and turns it into a drawable surface.
    # True enables anti-aliasing making the text smoother.
    # RGB tuple determines text color.
    # Then "landing_instruction" stores resulting text image.
    # screen.blit copies "landing_instruction" onto screen at (x=20,y=200)
    landing_instruction = HUD_FONT.render(
    f"Raise Nose For Touchdown ---> "
    f"{LANDING_MIN_ALTITUDE} <= altitude <= "
    f"{LANDING_MAX_ALTITUDE}.",
    True, (255, 52, 25)
    )
    screen.blit(landing_instruction, (20, 200))

    # Takeoff instruction
    # Font.render() takes message and turns it into a drawable surface.
    # True enables anti-aliasing making the text smoother.
    # RGB tuple determines text color.
    # Then "takeoff_instruction" stores resulting text image.
    # screen.blit copies "takeoff_instruction" onto screen at (x=20,y=230)
    takeoff_instruction = HUD_FONT.render(
    f"Takeoff ---> Both tail and nose are on ground "
    f" AND {TAKEOFF_MIN_SPEED} <= speed <= "
    f"{TAKEOFF_MAX_SPEED}.",
    True, (255, 52, 25)
    )
    screen.blit(takeoff_instruction, (20, 230))


@dataclass
class Plane:
    x: int
    y: int
    state: str = "flying"
    speed: int = MAX_PLANE_SPEED
    rotation: int = 0
    color: tuple = (100, 100, 100)

    def draw(self):
        base_coords = [
            (-16, 0), (-13, 2), (-15, 7), (-12, 7), (-8, 2), (-1, 2),
            (-6, 6), (-5, 6), (8, 2), (16, 2), (19, -2), (8, -2),
            (-5, -8), (-6, -8), (-1, -2), (-13, -2)]
        rotated = base_coords if self.rotation == 0 else [
            (x * math.cos(self.rotation) - y * math.sin(self.rotation),
             x * math.sin(self.rotation) + y * math.cos(self.rotation))
            for x, y in base_coords]
        coords = [(WIDTH//2 + 4*x, self.y - 4*y) for x, y in rotated]
        pygame.draw.polygon(screen, self.color, coords)

    # The states are:
    #
    # "flying"     : the plane is in the air at the cruising altitude,
    #                moving forward. If the plane has not reached the
    #                maximum speed, the plane's speed will automatically
    #                increase in speed by 0.1 until maximum speed is met.
    #                The user can press the down arrow
    #                key to start descending.
    # "descending" : the plane is descending towards the ground, facing
    #                downwards. The plane automatically decreases in speed
    #                0.1 every frame. The user can press the up arrow key to
    #                raise the nose and start landing. If they raise the
    #                nose outside the landing zone of 300 to 400 altitude,
    #                the plane will also enter "rising" state.
    # "landing"    : the plane has just brought the nose up, right above
    #                the ground, and is still going down. When it hits
    #                the ground, it will be in the "touching" state.
    # "touching"   : the plane has just touched the ground, and is
    #                still moving forward with the nose up. The user
    #                can press the down arrow key to lower the nose
    # "down"       : the user has just lowered the nose so all wheels
    #                are on the ground and the plane is moving
    #                forward. The user can press the return key
    #                here to start braking or right arrow key to accelerate.
    #                If plane is already within acceptable speed range,
    #                user may press return key to take off immediately.
    # "braking"    : the plane is on the ground, decelerating. The player
    #                can press the right arrow key to accelerate or the
    #                up arrow key to take off if within acceptable speed range.
    # "stopped"    : the plane has come to a stop on the ground.
    #                In the stopped state, the user can press the right
    #                arrow key to start the plane moving again.
    # "starting"   : the plane is moving forward on the ground, and
    #                the user can press the up arrow key to take off if
    #                within acceptable speed range. The user can press return key
    #                to decelerate to acceptable speed range, and then use up
    #                arrow key to take off.
    # "rising"     : the plane is rising after touching down. It automatically
    #                increases in speed by 0.1 every frame, while
    #                rising until it reaches the cruising altitude
    #                in which case it will automatically level off and
    #                return to the "flying" state.
    # "crashed"    : the plane has crashed and is no longer moving.
    #

    def move(self):
        if self.state != "stopped":
            self.x += self.speed % TREE_SPACING
        if self.state == "flying":
            self.speed += 0.1
            if self.speed >= MAX_PLANE_SPEED:
                self.speed = MAX_PLANE_SPEED
        elif self.state == "descending":
            self.y += self.speed * 0.1
            self.speed -= 0.1
            if self.y >= GROUND_LEVEL:
                self.state = "crashed"
                self.color = (255, 0, 0)  # red for crashed
                self.speed = 0
                self.y = GROUND_LEVEL
        elif self.state == "landing":
            self.y += self.speed * 0.1
            if self.y >= GROUND_LEVEL:
                self.state = "touching"
                self.y = GROUND_LEVEL
        elif self.state == "touching":
            pass
        elif self.state == "down":
            pass
        elif self.state == "braking":
            self.speed -= 0.1
            if self.speed <= 0:
                self.speed = 0
                self.state = "stopped"
        elif self.state == "starting":
            self.y = GROUND_LEVEL
            self.speed += 0.1
            if self.speed >= MAX_PLANE_SPEED:
                self.speed = MAX_PLANE_SPEED
        elif self.state == "rising":
            self.y -= self.speed * 0.1
            if self.y <= CRUISING_ALTITUDE:
                self.y = CRUISING_ALTITUDE
                self.state = "flying"
                self.rotation = 0
            self.speed += 0.1
            if self.speed >= MAX_PLANE_SPEED:
                self.speed = MAX_PLANE_SPEED

plane = Plane(0, y=CRUISING_ALTITUDE)


def draw_tree(x, y):
    pygame.draw.rect(screen, (139, 69, 19), (x-5, y-20, 10, 20))
    pygame.draw.polygon(screen, (0, 128, 0), [(x-30, y-20), (x+30, y-20), (x, y-100)])


# When the function draw_cloud is called, four circles are drawn using three defined
# RGB tuples with their respective centers at a given (x,y) coordinate with a given radius.
def draw_cloud(x, y):
    white = (255, 255, 255)
    soft_gray = (120, 120, 120)
    medium_gray = (92, 92, 92)

    pygame.draw.circle(screen, white, (x, y), 25)
    pygame.draw.circle(screen, soft_gray, (x + 25, y - 10), 30)
    pygame.draw.circle(screen, medium_gray, (x + 55, y), 25)
    pygame.draw.circle(screen, white, (x + 30, y + 5), 25)


def draw_scene():
    if plane.state != "stopped":
        screen.fill(SKY_COLOR)
        pygame.draw.rect(screen, GRASS_COLOR, GRASS_RECTANGLE)
        x = -plane.x
        draw_cloud(100, 100)
        draw_cloud(350, 150)
        draw_cloud(700, 80)
        draw_cloud(850, 180)
        while x < WIDTH:
            draw_tree(x, GRASS_TOP)
            x += TREE_SPACING
        draw_hud(plane)
        plane.draw()
        plane.move()
    clock.tick(60)
    pygame.display.flip()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN and plane.state in ("flying", "rising"):
              plane.rotation = -0.2
              plane.state = "descending"
            # Plane can only raise nose to prepare for landing when
            # LANDING_MIN_ALTITUDE <= plane.y <= LANDING_MAX_ALTITUDE .
            elif event.key == pygame.K_UP and plane.state == "descending":
                plane.rotation = 0.2
                if plane.y < LANDING_MIN_ALTITUDE or plane.y > LANDING_MAX_ALTITUDE:
                    plane.state = "rising"
                else:
                    plane.state = "landing"
            elif event.key == pygame.K_DOWN and plane.state == "touching":
                plane.rotation = 0
                plane.state = "down"
            elif event.key == pygame.K_RETURN and plane.state == "down":
                plane.state = "braking"
            # Allows plane to transition from "braking", "stopped", "down" state to "starting" state.
            elif event.key == pygame.K_RIGHT and plane.state in ("braking", "stopped", "down"):
                plane.state = "starting"
            # Allows plane to transition from "starting" state to "braking" state.
            elif event.key == pygame.K_RETURN and plane.state == "starting":
                plane.state = "braking"
            # Take off functionality available during "down" and "braking" state and changed speed constraints.
            # Plane can take off when TAKEOFF_MIN_SPEED <= plane.speed <= TAKEOFF_MAX_SPEED
            elif event.key == pygame.K_UP:
                  if plane.state in ("starting", "down", "braking"):
                      if TAKEOFF_MIN_SPEED <= plane.speed <= TAKEOFF_MAX_SPEED:
                          plane.rotation = 0.1
                          plane.state = "rising"
    draw_scene()
