
from platform import node

from direct.showbase.ShowBase import ShowBase
from panda3d.core import loadPrcFileData

from panda3d.core import TextureStage, SamplerState, TransparencyAttrib, CollisionNode, CollisionBox, NodePath
from panda3d.physics import LinearVectorForce, ForceNode, ActorNode
from panda3d.core import CollisionNode, CollisionBox,CollisionCapsule
import os


configVars = """
win-size 1280 720
show-frame-rate-meter 1
textures-power-2 0
"""

loadPrcFileData("", configVars)



class Player:
    def __init__(self, showbase):
        self.base = showbase

        self.NodePlayer = NodePath('playerNode')
        self.NodePlayer.reparentTo(self.base.render)

        self.PlayerPhysics = ActorNode('playerActorPhysics')
        self.gravityFN=ForceNode('world-forces')
        self.base.render.attachNewNode(self.gravityFN)
        '''
        self.gravityNP = gravityForce=LinearVectorForce(0,0,-9.81) #gravity acceleration
        self.gravityFN.addForce(gravityForce)
    
        self.base.physicsMgr.addLinearForce(gravityForce)
        '''
        self.physics = self.NodePlayer.attachNewNode(self.PlayerPhysics)
        self.base.physicsMgr.attachPhysicalNode(self.PlayerPhysics)

        

        # modelo 3d--------------------------------------------------------------------------------
        
        self.model = self.base.loader.loadModel("Assets/player/TestPlayer.egg")
        self.texture = self.base.loader.loadTexture("Assets/player/playerTest.png")
        self.model.setTexture(self.texture, 1)
        self.model.setScale((0.30, 0.5, 0.5))
        self.texture.setMagfilter(SamplerState.FT_nearest)
        self.model.setTransparency(TransparencyAttrib.MAlpha)
        #------------------------------------------------------------------------------------------

        self.model.reparentTo(self.physics)

        self.speedPlayer = 2
        self.dirPlayer = []

        self.base.accept("arrow_left-up", self.dirPlayer.remove, [-1])
        self.base.accept("arrow_right-up", self.dirPlayer.remove, [1])
        self.base.accept("arrow_left", self.dirPlayer.append, [-1])
        self.base.accept("arrow_right", self.dirPlayer.append, [1])

        self.base.taskMgr.add(self.Update, "Update")
        
        



    def Update(self, task):
        self.move_player()
        if self.dirPlayer != []:
            self.model.setTexScale(TextureStage.getDefault(), self.dirPlayer[-1], 1)
        print(self.physics.getPos())
        return task.cont
    def move_player(self):
        dt = globalClock.getDt()
        if self.dirPlayer:
            self.PlayerPhysics.setPos(self.dirPlayer[-1] * self.speedPlayer * dt,0,0)
            

class Game(ShowBase):
    def __init__(self):
        super().__init__()
        self.set_background_color(0.1, 0.1, 0.1, 1)
        self.enableParticles() 

        self.groundNode = NodePath('groundNode')
        self.groundNode.reparentTo(self.render)

        self.cube = self.loader.loadModel("models/misc/rgbCube.egg.pz")
        self.cube.reparentTo(self.groundNode)
        self.cube.setScale(5, 1, 0.25)
        self.cube.setPos(0, 0, -1)

        self.disableMouse()
        
        self.player = Player(self)
        self.cam.setPos(0, -5, 0)

        self.taskMgr.add(self.changeCamPos, "changeCamPos")


    def changeCamPos(self, task):
        player_pos = self.player.physics.getPos()

        self.cam.setPos(player_pos.getX(), player_pos.getY() - 5, player_pos.getZ())
        self.cam.lookAt(self.player.physics)

        return task.cont

if __name__ == "__main__":
    game = Game()
    game.run()