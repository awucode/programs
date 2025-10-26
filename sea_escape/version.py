from helper_libary import singleton

@singleton
class VersionConfig:
    def __init__(self):
        self.version = "1.0.0"