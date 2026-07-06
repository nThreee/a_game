from settings import *
from random import choice
from sprites import Player, Tile, Vehicle, Sprite

class Game:
    def __init__(self):
        init_window(WINDOW_WIDTH, WINDOW_HEIGHT, 'A Game')
        init_audio_device()

        self.win = False
        self.loss = False
        self.tap = True
        self.win_text = Sprite(Vector2(0, 400), 'you_won', 2, 2)
        self.loss_text = Sprite(Vector2(0, 400), 'you_lost', 2, 2)
        self.tap_text = Sprite(Vector2(0, 400), 'tap_to_play', 2, 2)
        self.player = Player(START_POS, 'player', 9, 3)

        self.map = [
            'grass',
            'grass2',
            'grass2',
            'road',
            'grass1',
            'road',
            'grass2',
            'grass',
            'road',
            'grass2', # 10
            'river',
            'grass2',
            'road',
            'road',
            'grass', # 15
            'river',
            'grass2',
            'grass1',
            'road',
            'road', #20
            'road',
            'grass2',
            'river',
            'grass1',
            'road', # 25
            'road',
            'grass',
            'grass2',
            'river',
            'river',
            'river', # 30
            'grass1',
            'road',
            'grass2',
            'grass',
            'end_line' # 35
        ]
        
        self.start_index = 0
        self.tiles = []
        for tile in enumerate(self.map):
            if 900-100*tile[0] > -100:
                self.tiles.append(Tile(Vector2(0, 900-100*tile[0]), tile[1]))
                self.start_index += 1

        self.audio = {
            'forward': load_sound(join('audio','forward.mp3')),
            'vehicle_crashing_the_player': load_sound(join('audio','vehicle_crashing_the_player.mp3')),
            'yay': load_sound(join('audio', 'yay.mp3')),
            'death': load_sound(join('audio', 'death.mp3')),
            'win': load_sound(join('audio', 'win.mp3'))
        }
        self.vehicle_type = {
            'road': {'car_r': [Vector2(1, 0), Vector2(100, 100), -100],
                     'car_l': [Vector2(-1, 0), Vector2(100, 100), 700],
                     'truck_r': [Vector2(1, 0), Vector2(200, 100), -200],
                     'truck_l': [Vector2(-1, 0), Vector2(200, 100), 700]
                     },
            'river': {
                'ship_r': [Vector2(1, 0), Vector2(200, 100), -200],
                'ship_l': [Vector2(-1, 0), Vector2(200, 100), 700]
            }
        }
        self.vehicles = []
        # self.vehicle_timer = Timer(0.5, True, True, self.generate_vehicle)
        # self.vehicles.append(self.generate_vehicle())


    def generate_vehicle(self):
        tile = choice([tile for tile in self.tiles if ((not tile.folder_name.startswith('grass')) and (not tile.folder_name.startswith('end_line')))]) #road or river
        if tile.taken == False:
            tile.taken = True
            vehicle = choice(list(self.vehicle_type[tile.folder_name])) # gives the key of a vehicle
            return Vehicle(Vector2(self.vehicle_type[tile.folder_name][vehicle][2], tile.pos.y), self.vehicle_type[tile.folder_name][vehicle][0], self.vehicle_type[tile.folder_name][vehicle][1], vehicle)
    

    def discard_sprites(self):
        self.tiles = [tile for tile in self.tiles if (not tile.discard)]
        # free the road / river idk how to do better
        for vehicle in self.vehicles:
            if vehicle.discard:
                for tile in self.tiles:
                    if tile.pos.y == vehicle.pos.y: tile.taken = False
        self.vehicles = [vehicle for vehicle in self.vehicles if (not vehicle.discard)]

    def check_input(self, dt):
        if is_mouse_button_pressed(0):
            if self.tap: self.tap = False

            if (not self.win) and (not self.loss):

                play_sound(self.audio['forward'])
                # self.player.move_up(dt)

                if self.tiles[-1].folder_name == 'end_line':
                    self.player.pos.y -= 100
                else:
                    self.tiles.append(Tile(Vector2(0, -100), self.map[self.start_index]))
                    self.start_index += 1
                    
                    for tile in self.tiles:
                        tile.move(dt)
                    for vehicle in self.vehicles:
                        vehicle.move(dt)
            if self.win: play_sound(self.audio['yay'])
                
    def check_win(self):
        if self.player.pos.y <= 0:
            self.win = True
            play_sound(self.audio['win'])
            

    def check_collisions(self):
        for vehicle in self.vehicles:
            if check_collision_circle_rec(self.player.get_center(), self.player.collision_radius, vehicle.get_rectangle()):
                self.loss = True
                vehicle.stop = True
                if self.player.folder_name == 'dying' and self.player.animation_index >= 7: self.player = Player(self.player.pos, 'dead', 2, 2)
                elif self.player.folder_name == 'player': self.player = Player(self.player.pos, 'dying', 7, 5)


    def draw(self):
        begin_drawing()
        clear_background(BG_COLOR)

        for tile in self.tiles:
            tile.draw()
        for vehicle in self.vehicles:
            vehicle.draw()

        self.player.draw()

        if self.win: self.win_text.draw()
        elif self.loss: self.loss_text.draw()
        elif self.tap: self.tap_text.draw()

        draw_fps(0,0)
        end_drawing()

    def update(self):
        dt = get_frame_time()
        self.check_win()
        self.check_collisions()
        self.check_input(dt)
        self.player.update(dt)
        self.discard_sprites()

        # self.vehicle_timer.update()
        new_vehicle = self.generate_vehicle()
        if new_vehicle:
            self.vehicles.append(new_vehicle)

        for tile in self.tiles:
            tile.update(dt)

        for vehicle in self.vehicles:
            vehicle.update(dt)

        if self.win: self.win_text.update(dt)
        elif self.loss: 
            self.loss_text.update(dt)
            play_sound(self.audio['death'])
        elif self.tap: self.tap_text.update(dt)

    def run(self):
        while not window_should_close():
            self.update()
            self.draw()
        close_window()
        close_audio_device()

if __name__ == '__main__':
    game = Game()
    game.run()
