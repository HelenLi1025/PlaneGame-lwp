import random
import pygame

SCREEN_RECT=pygame.Rect(0,0,480,700)#定义屏幕常量
FRAME_PRE_SEC=60#刷新帧率
CREATE_ENEMY_EVENT=pygame.USEREVENT#创建敌机定时器常量
PLANE_FIRE_EVENT=pygame.USEREVENT+1

#游戏精灵类
class GameSpirit(pygame.sprite.Sprite):
    def __init__(self,image_name,speed=1):
        super().__init__()#主动调用父类初始化方法

        #定义对象属性
        self.image=pygame.image.load(image_name)#图像
        self.rect=self.image.get_rect()#位置
        self.speed=speed#速度

    #更新移动
    def update(self):
        self.rect.y+=self.speed

#游戏背景精灵类
class Background(GameSpirit):
    def __init__(self,is_alt=False):
        super().__init__("./images/background.png")#指定背景图像
        #判断是否是交替图像，交替图像需要指定初始位置
        if is_alt:
            self.rect.y=-self.rect.height

    def update(self):
        super().update()

        #图像是否移出屏幕,移出立即移到屏幕上方
        if self.rect.y>=SCREEN_RECT.height:
            self.rect.y=-self.rect.height

#敌机精灵类
class Enemy(GameSpirit):
    def __init__(self):
        super().__init__("./images/enemy1.png")
        self.speed=random.randint(1,3)#随机设置敌机速度
        #随机设置敌机位置
        self.rect.bottom=0#竖直位置
        max_x=SCREEN_RECT.width-self.rect.width
        self.rect.x=random.randint(0,max_x)#水平位置

    def update(self):
        super().update()
        if self.rect.y>=SCREEN_RECT.height:
           #self.kill()#敌机精灵从精灵组里移出，并销毁
           print("游戏结束")

           pygame.quit()
           exit()

#飞机精灵类
class Plane(GameSpirit):
    def __init__(self):
        super().__init__("./images/me1.png",0)
        self.rect.centerx=SCREEN_RECT.centerx
        self.rect.bottom=SCREEN_RECT.bottom-120

        self.bullets=pygame.sprite.Group()

    def update(self):
        super().update()
        self.rect.x+=self.speed
        if self.rect.x<0:
            self.rect.x=0
        elif self.rect.right>SCREEN_RECT.right:
            self.rect.right=SCREEN_RECT.right
        elif self.rect.y < 0:
            self.rect.y = 0
        elif self.rect.height > SCREEN_RECT.height:
            self.rect.height = SCREEN_RECT.height

    def fire(self):
        bullet=Bullet()#创建子弹精灵
        #设置子弹精灵位置
        bullet.rect.bottom=self.rect.y-20
        bullet.rect.centerx=self.rect.centerx
        self.bullets.add(bullet)#添加子弹精灵到子弹精灵组

#子弹精灵类
class Bullet(GameSpirit):
    def __init__(self):
        super().__init__("./images/bullet1.png",-1)

    def update(self):
        super().update()
        if self.rect.bottom<0:
            self.kill()
