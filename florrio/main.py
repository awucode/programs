import pygame
from flower import Flower
import math
from petal import Petal
from map import Map
from badflower import BadFlower,badflower_update,types
#from time import time

class Florrio:
    def __init__(self):
        pygame.init()
        self.WIDTH = 800
        self.HEIGHT = 600
        self.speed = 10
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.flower = Flower(self.WIDTH/2,self.HEIGHT/2,self)
        self.attack = False
        self.dead = False
        self.x = 2000
        self.y = 1346
        self.bg = pygame.image.load("images/bg.png")
        self.bg_rect = self.bg.get_rect()
        self.bg_rect.center = (self.x, self.y)
        self.move = False
        
        self.kposs = [(600,500),(2600,100),(400,1730),(2600,3192),(4800,1730),(2000,1346),(4032,500)] # y:100~3192 x:400~4800
        self.ksizes = [(400,400),(4400,400),(15,3342),(4400,400),(15,3342)]
        self.ks = [pygame.transform.scale(pygame.image.load(f"images/k{i+1}.png"),self.ksizes[i]) for i in range(5)] + [pygame.transform.scale(pygame.image.load("images/k1.png"),(400,400)) for _ in range(2)]
        self.k_rects = [k.get_rect() for k in self.ks]
        self.map = Map(self)
        self.a = 0
        self.badflowers = []


    def draw_arrow(self, screen, start, end, color, arrow_size):
        # 计算箭头方向向量
        dx = end[0] - start[0]
        dy = end[1] - start[1]
        length = math.sqrt(dx**2 + dy**2)
        if length == 0:
            return
        
        # 缩短 end 到箭头的两个端点之间的距离
        end_offset_x = dx * (length - arrow_size) / length
        end_offset_y = dy * (length - arrow_size) / length
        new_end = (start[0] + end_offset_x, start[1] + end_offset_y)
        
        # 绘制线段
        pygame.draw.line(screen, color, start, new_end, arrow_size)

        arrow_size *= 3
        
        # 计算箭头的两个端点
        angle = math.atan2(dy, dx)
        arrow_dx = arrow_size * math.cos(angle - math.pi / 6)
        arrow_dy = arrow_size * math.sin(angle - math.pi / 6)
        arrow_left = (new_end[0] - arrow_dx, new_end[1] - arrow_dy)
        
        arrow_dx = arrow_size * math.cos(angle + math.pi / 6)
        arrow_dy = arrow_size * math.sin(angle + math.pi / 6)
        arrow_right = (new_end[0] - arrow_dx, new_end[1] - arrow_dy)
        
        # 绘制箭头
        pygame.draw.polygon(screen, color, [end, arrow_left, arrow_right])

    def run(self):
        while self.running:
            self.clock.tick(60)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_x:
                        self.attack = True
                        self.dead = False
                    if event.key == pygame.K_b:
                        self.dead = True
                        self.attack = False
                    if event.key == pygame.K_w:
                        self.move = True
                    if event.key == pygame.K_c:
                        self.flower.appendpetal("basic")
                    if event.key == pygame.K_F3:
                        print(self.flower.nx, self.flower.ny,self.x, self.y)
                        
                
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_x:
                        self.attack = False
                    if event.key == pygame.K_b:
                        self.dead = False
                    if event.key == pygame.K_w:
                        self.move = False
                    #print("a")
            
            
            

            if self.attack:
                self.flower.update("attack")
            if self.dead:
                self.flower.update("dead")
            if not self.attack and not self.dead:
                self.flower.update("normal")
            if self.move:
                global mouse_pos
                mouse_pos = pygame.mouse.get_pos()

                # 计算矩形中心点与鼠标位置之间的x和y的变化量
                dx = mouse_pos[0] - self.flower.flowerpictures[self.flower.state]["rect"].center[0]
                dy = mouse_pos[1] - self.flower.flowerpictures[self.flower.state]["rect"].center[1]

                # 计算角度，atan2返回的角度是以弧度为单位的
                angle_radians = math.atan2(dy, dx)
                #print(angle_radians)
                self.x -= int(self.speed * math.cos(angle_radians))
                self.flower.nx += int(self.speed * math.cos(angle_radians))
                for badflower in self.badflowers:
                    badflower.update_position(-int(self.speed * math.cos(angle_radians)),0)
                for k,k_rect,k_pos in zip(self.ks,self.k_rects,self.kposs):
                    k_rect.center = (-self.flower.nx+k_pos[0]-2600,-self.flower.ny+k_pos[1]-1846)
                    self.screen.blit(k,k_rect)
                flag=False
                for k_rect in self.k_rects:
                    if k_rect.colliderect(self.flower.flowerpictures[self.flower.state]["rect"]):
                        flag=True
                        break
                if flag:
                    self.x += int(self.speed * math.cos(angle_radians))
                    self.flower.nx -= int(self.speed * math.cos(angle_radians))
                    for badflower in self.badflowers:
                        badflower.update_position(int(self.speed * math.cos(angle_radians)),0)
                    
                    for k,k_rect,k_pos in zip(self.ks,self.k_rects,self.kposs):
                        k_rect.center = (-self.flower.nx+k_pos[0]-2600,-self.flower.ny+k_pos[1]-1846)
                        self.screen.blit(k,k_rect)
                
                flag=False
                self.y -= int(self.speed * math.sin(angle_radians))
                self.flower.ny += int(self.speed * math.sin(angle_radians))
                for badflower in self.badflowers:
                    badflower.update_position(0,-int(self.speed * math.sin(angle_radians)))
                for k,k_rect,k_pos in zip(self.ks,self.k_rects,self.kposs):
                    k_rect.center = (-self.flower.nx+k_pos[0]-2600,-self.flower.ny+k_pos[1]-1846)
                    self.screen.blit(k,k_rect)

                for k_rect in self.k_rects:
                    if k_rect.colliderect(self.flower.flowerpictures[self.flower.state]["rect"]):
                        flag=True
                        break
                if flag:
                    self.y += int(self.speed * math.sin(angle_radians))
                    self.flower.ny -= int(self.speed * math.sin(angle_radians))
                    for badflower in self.badflowers:
                        badflower.update_position(0,int(self.speed * math.sin(angle_radians)))
                    
                    for k,k_rect,k_pos in zip(self.ks,self.k_rects,self.kposs):
                        k_rect.center = (-self.flower.nx+k_pos[0]-2600,-self.flower.ny+k_pos[1]-1846)
                        self.screen.blit(k,k_rect)
                
                #pygame.draw.line(self.screen, (128, 128, 128), (self.flower.flowerpictures[self.flower.state]["rect"].center[0], self.flower.flowerpictures[self.flower.state]["rect"].center[1]), (mouse_pos[0], mouse_pos[1]), 10)
            
            # self.flower.update("normal" if self.a % 3 == 0 else ("attack" if self.a % 3 == 1 else "dead"))
            for type_t in types:
                bad_t = badflower_update(type_t,(400,4800),(300,3192),self)
                if bad_t:
                    self.badflowers.append(bad_t)
                    print(type_t)
            self.a += 1
            self.bg_rect.center = (self.x, self.y)
            self.screen.fill((255, 255, 255))   
            self.screen.blit(self.bg, self.bg_rect)
            #print(self.x, self.y)
            if self.move:
                mouse_pos = pygame.mouse.get_pos()
                self.draw_arrow(self.screen,(self.flower.flowerpictures[self.flower.state]["rect"].center[0], self.flower.flowerpictures[self.flower.state]["rect"].center[1]), (mouse_pos[0], mouse_pos[1]), (150, 150, 150), 10)
            self.flower.draw()
            for badflower in self.badflowers:
                badflower.draw()
            
            for k,k_rect,k_pos in zip(self.ks,self.k_rects,self.kposs):
                k_rect.center = (-self.flower.nx+k_pos[0]-2600,-self.flower.ny+k_pos[1]-1846)
                self.screen.blit(k,k_rect)
            #if int(time() * 1000) % 10 == 0:
            self.flower.petalrotate()
            pygame.draw.rect(self.screen, (0, 0, 0), (718, 0, 800, 82))
            self.map.draw()
            x = (self.flower.nx + 2600) / 4400
            y = (self.flower.ny + 1846) / 3092
            pygame.draw.circle(self.screen,(0,255,200),(int(x*80)+720,int(y*80)),1.5)
            #print(time())
            pygame.display.flip()

if __name__ == '__main__':
    florrio = Florrio()
    florrio.run()