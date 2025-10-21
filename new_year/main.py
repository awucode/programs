import threading
import time
import pgzrun
from random import randint,choice
#import win32gui
#import win32api
#import win32con

HEIGHT = 500
WIDTH = 800
is_run = True
is_over = False
redbags = [] #100*120
glods = [] #80*60
glodbowl = Actor("glodbowl",[400,430]) #200*100
over_view = Actor("over",[400,250])
stop_view = Actor("stop",[400,250])
rmin = 1
rmax = 2
gmin = 2
gmax = 3
score = 0
gmoney = [2,5,10,2,5,10,2,5,10,100]
rmoney = [1.11,1.88,2.88,2.22,3.33,3.88,4.44,4.88,5.55,5.88,6.66,6.88,7.77,7.88,8.88,9.99,11.11]
combo = []
DEFAULT_COLOR = (255,255,255)
SCORE_COLOR = (255,0,0)
ASCORE_SIZE = 30
SCORE_SIZE = 40
TIME_COLOR = (0,0,0)
TIME_SIZE = 40
OVER_TIME = 60
SLEEP_COLOR = (255,20,0)
SLEEP_FONTSIZE = 100
STOP_SCORE_COLOR = (255,100,0)
STOP_SCORE_SIZE = 70
DEFAULT_FONTNAME = "comicbd"

#hwnd = win32gui.GetForegroundWindow()

ascores = []


def countdown(tm):
    global is_run,is_over
    global t
    t = tm
    while t > 0:
        if is_run:
            time.sleep(1)
            t -= 1
        if is_over:
            exit()
    is_run = False
    is_over = True



class ascore_text:
    ASCORE_TEXT_COLOR = (255,200,0)
    PER_ASCORE_TEXT_COLOR = (255,0,0)
    PER_ASCORES = [8.88,9.99,11.11,1.88,2.88,10]
    def __init__(self,score,pos):
        self.score = score
        self.pos = pos
        self.prepos = pos
        self.alpha = 1
        if score in self.PER_ASCORES:
            self.color = self.PER_ASCORE_TEXT_COLOR
        else:
            self.color = self.ASCORE_TEXT_COLOR
        ascores.append(self)
    
    def draw(self):
        self.alpha -= 0.01
        self.pos[1] -= 1
        screen.draw.text("+"+str(self.score),self.pos,color = self.color,alpha=self.alpha,fontsize=ASCORE_SIZE)
        

def draw():
    global is_run
    screen.clear()
    if is_run:
        screen.fill(DEFAULT_COLOR)
        glodbowl.draw()
        for sqr in redbags:
            sqr.draw()
        for sqr in glods:
            sqr.draw()
        for sqr in ascores:
            sqr.draw()
            #print(sqr.alpha)
        if t <= 3:
            screen.draw.text(str(t),(400,250),color = SLEEP_COLOR,fontsize = SLEEP_FONTSIZE)
            #print("t")

        screen.draw.text("time:"+str(t),(30,5),color = TIME_COLOR,fontsize = TIME_SIZE,fontname = DEFAULT_FONTNAME)
        screen.draw.text("score:"+str(round(score,1)),(670-len(str(round(score,1)))*20,10),color = SCORE_COLOR,fontsize=SCORE_SIZE,fontname = DEFAULT_FONTNAME) 
        #print(str(round(score,1)))
    elif is_over:
        over_view.draw()
        screen.draw.text("score:"+str(round(score,1)),(175-len(str(round(score,1)))*5.5,105),color = STOP_SCORE_COLOR,fontsize=STOP_SCORE_SIZE,fontname = DEFAULT_FONTNAME)
        
    else:
        stop_view.draw()
        screen.draw.text("score:"+str(round(score,1)),(175-len(str(round(score,1)))*5.5,105),color = STOP_SCORE_COLOR,fontsize=STOP_SCORE_SIZE,fontname = DEFAULT_FONTNAME)

def update():
    global score,is_run,is_over
    if is_run:
        if keyboard.left: 
            glodbowl.x -= 5
        if keyboard.right:
            glodbowl.x += 5
        if glodbowl.x < 100:
            glodbowl.x = 100
        if glodbowl.x > 700:
            glodbowl.x = 700
        rt = randint(1,250)
        if rt == 1:
            redbags.append(Actor("redbag",[randint(50,750),60]))
        gt = randint(1,800)
        if gt == 1:
            glods.append(Actor("glod",[randint(40,760),30]))
        
        #print(len(redbags),len(glods))

    
    
        i = 0
        while i < len(redbags):
            #print(len(redbags))
            global combo
            sqr = redbags[i]
            sqr.y += randint(rmin,rmax)
            if sqr.y >= 560:
                del redbags[i]
                i -= 1
            if glodbowl.colliderect(sqr):
                s = choice(rmoney)
                a = ascore_text(s,[sqr.x,sqr.y+5])
                score += s
                combo.append(s)
                del redbags[i]
                i -= 1
                combo_count = 0
                combo_score = 0
                for c in combo:
                    if combo_score == c:
                        combo_count += 1
                    else:
                        combo_score = c
                        combo_count = 1
                
                if combo_count >= 2:
                    score += 100
                    combo = []

                    

            i += 1

        i = 0
        while i < len(glods):
            global cmobo
            #print(len(glods))
            sqr = glods[i]
            sqr.y += randint(gmin,gmax)
            if sqr.y >= 560:
                del glods[i]
                i -= 1
            if glodbowl.colliderect(sqr):
                s = choice(gmoney)
                a = ascore_text(s,[sqr.x,sqr.y+5])
                score += s
                combo.append(s)
                del glods[i]
                i -= 1
            combo_count = 0
            combo_score = 0
            for c in combo:
                if combo_score == c:
                    combo_count += 1
                else:
                    combo_score = c
                    combo_count = 1
            
            if combo_count >= 2:
                score += 100
                #cmobo = []
            i += 1
    
        i = 0
        while i < len(ascores):
            #print(len(redbags))
            sqr = ascores[i]
            if sqr.alpha < 0:
                del ascores[i]
                i -= 1
            i += 1
    

        #for sqr in ascores:
        #    print(sqr.color)
        #print(len(ascores))
    
    if keyboard.Q:
        is_over = True
        exit()
    #result = win32api.SendMessage(hwnd,win32con.WM_INPUTLANGCHANGEREQUEST,0,0x0409)
    
def on_mouse_down(pos):
    pass
    
def on_key_up(key):
    global is_run
    if key == keys.S and not is_over:
        is_run = not is_run

#colliderect
count_thread = threading.Thread(target=countdown,args=(OVER_TIME,))
count_thread.start()

pgzrun.go()