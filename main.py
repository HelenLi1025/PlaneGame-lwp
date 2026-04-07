import pygame
from plane_spirit import *

class PlaneGame(object):
    def __create_spirit(self):
        #创建背景精灵组
        bg1=Background()
        bg2=Background(True)
        self.back_group=pygame.sprite.Group(bg1,bg2)

        #创建敌机精灵组
        self.enemy_group=pygame.sprite.Group()

        #创建飞机精灵组
        self.plane=Plane()
        self.plane_group=pygame.sprite.Group(self.plane)

    def __init__(self):
        print("游戏初始化")#游戏初始化：创建游戏窗口，时钟对象

        self.screen = pygame.display.set_mode(SCREEN_RECT.size)  # 创建游戏主窗口
        self.clock = pygame.time.Clock() # 创建时钟对象
        self.__create_spirit()#创建精灵，精灵组
        pygame.time.set_timer(CREATE_ENEMY_EVENT,1000)#设置定时器事件
        pygame.time.set_timer(PLANE_FIRE_EVENT,500)

    def start_game(self):
        print("游戏开始")

        while True:
            self.clock.tick(FRAME_PRE_SEC)#设置刷新帧率
            self.__event_handler()#事件监听
            self.__check_collide()#碰撞检测
            self.__updata_spirit()#更新绘制精灵组
            pygame.display.update()#更新显示

    #事件监听
    def __event_handler(self):
        for event in pygame.event.get():
            #判断是否退出游戏
            if event.type==pygame.QUIT:
                PlaneGame.__game_over()
            elif event.type==CREATE_ENEMY_EVENT:
                enemy=Enemy()#创建敌机精灵
                self.enemy_group.add(enemy)#创建敌机精灵组
            elif event.type==PLANE_FIRE_EVENT:
                self.plane.fire()

        keys_pressed=pygame.key.get_pressed()#使用键盘提供的方法获取键盘按键
        if keys_pressed[pygame.K_RIGHT]:#判断元组中对应的按键索引值
            self.plane.speed=2
        elif keys_pressed[pygame.K_LEFT]:
            self.plane.speed=-2
        else:
            self.plane.speed=0

    #碰撞检测
    def __check_collide(self):
        pygame.sprite.groupcollide(self.plane.bullets,self.enemy_group,True,True)#子弹摧毁敌机
        enemies=pygame.sprite.spritecollide(self.plane,self.enemy_group,True)#敌机摧毁飞机
        if len(enemies)>0:
            self.plane.kill()
            PlaneGame.__game_over()

    #更新绘制精灵组
    def __updata_spirit(self):
        #更新背景精灵
        self.back_group.update()
        self.back_group.draw(self.screen)

        #更新敌机精灵
        self.enemy_group.update()
        self.enemy_group.draw(self.screen)

        #更新飞机精灵
        self.plane_group.update()
        self.plane_group.draw(self.screen)

        #更新子弹精灵
        self.plane.bullets.update()
        self.plane.bullets.draw(self.screen)

    @staticmethod
    def __game_over(self):
        print("游戏结束")

        pygame.quit()
        exit()

if __name__=='__main__':
    game=PlaneGame()#游戏初始化
    game.start_game()#游戏开始