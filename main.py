from direct.showbase.ShowBase import ShowBase
from panda3d.core import loadPrcFileData

from panda3d.core import TextureStage, SamplerState, TransparencyAttrib


configVars = """
win-size 1280 720
show-frame-rate-meter 1
textures-power-2 0
"""

loadPrcFileData("", configVars)

dirPlayer = 0
def SetDir(direction:int):
    global dirPlayer
    dirPlayer = direction

class Game(ShowBase):
    def __init__(self):
        super().__init__()
        self.set_background_color(0.1, 0.1, 0.1, 1)

        base.disableMouse()
        print("test")
        self.player = self.loader.loadModel("Assets\player\TestPlayer")
        self.tex = self.loader.loadTexture("Assets\player\playerTest.png")
        self.player.setTexture(self.tex, 1)
        self.player.setScale((  0.25, 0.5, 0.5))
        self.tex.setMagfilter(SamplerState.FT_nearest)
        self.player.setTransparency(TransparencyAttrib.MAlpha)
        self.player.reparentTo(self.render)

        self.accept("arrow_left-up", SetDir, [0])
        self.accept("arrow_right-up", SetDir, [0])
        self.accept("arrow_left", SetDir, [-1])
        self.accept("arrow_right", SetDir, [1])

        self.taskMgr.add(self.move_player, "MovePlayerTask")

        self.cam.setPos(0, -5, 0)

        self.speedPlayer = 2

    def move_player(self,task):
        dt = globalClock.getDt()
        self.player.setPos(self.player.getX() + dirPlayer * self.speedPlayer * dt,0,0)
        return task.cont
if __name__ == "__main__":
    game = Game()
    game.run()