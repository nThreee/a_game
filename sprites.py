from settings import *
  
class Sprite:
    def __init__(self, pos, folder_name, frames, anim_speed):
        self.discard = False
        self.animation_frames = [load_texture(join('textures', folder_name, f'{i}.png')) for i in range(1, frames+1)]
        self.animation_index = 0
        self.animation_speed = anim_speed
        self.pos = pos
        self.discard = False

    def update(self, dt):
        self.animation_index += self.animation_speed * dt
        self.check_discard()

    def draw(self):
        draw_texture_v(self.animation_frames[int(self.animation_index) % len(self.animation_frames)], self.pos, WHITE)

    def check_discard(self):
        self.discard = self.pos.y > 900 or (self.pos.x < -200 or self.pos.x > 900)

    def move(self, dt):
        # animation of going down by 100 px over 0.5 seconds
        self.pos.y += 100

class Player(Sprite):
    def __init__(self, pos, folder_name, frames, anim_speed):
        self.folder_name = folder_name
        super().__init__(pos, self.folder_name, frames, anim_speed)
        self.collision_radius = 40

    def move_up(self, dt):
        self.pos.y -= 100

    def get_center(self):
        return Vector2(350, self.pos.y + 50)

class Tile(Sprite):
    def __init__(self, pos, folder_name):
        anim_speed = 2
        frames = 2
        self.folder_name = folder_name
        super().__init__(pos, folder_name, frames, anim_speed)
        self.taken = False

class Vehicle(Sprite):
    def __init__(self, pos, direction, size, folder_name):
        frames = 2
        anim_speed = 2
        super().__init__(pos, folder_name, frames, anim_speed)
        self.speed = randint(*VEHICLE_SPEED_RANGE)
        self.direction = direction
        self.size = size
        self.stop = False

    def update(self, dt):
            super().update(dt)
            if not self.stop:
                self.pos.x += self.direction.x * self.speed * dt

    def get_rectangle(self):
        return Rectangle(self.pos.x, self.pos.y, self.size.x, self.size.y)
    