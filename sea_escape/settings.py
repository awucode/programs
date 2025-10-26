from helper_libary import singleton

@singleton
class Settings:
    def __init__(self):
        self.image_path = "images\\"
        self.map_path = "maps\\"