
# penalty_shootout.py
# Pygame AI Penalty Shootout

import pygame, random, sys

pygame.init()
WIDTH, HEIGHT = 1100, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Penalty Shootout Stadium Edition")
clock = pygame.time.Clock()

GREEN=(40,140,40); WHITE=(255,255,255); BLACK=(0,0,0)
BLUE=(50,120,255); YELLOW=(255,220,0); RED=(220,50,50)
GRAY=(180,180,180)

font=pygame.font.SysFont(None,36)
big=pygame.font.SysFont(None,72)

goal_pos={"LEFT":WIDTH//2-180,"CENTER":WIDTH//2,"RIGHT":WIDTH//2+180}
history={"LEFT":0,"CENTER":0,"RIGHT":0}

player_score=0
bot_score=0
rounds=5
current_round=1
state="MENU"
message=""

def text(t,f,c,x,y):
    img=f.render(t,True,c)
    screen.blit(img,img.get_rect(center=(x,y)))

def stadium():
    screen.fill((30,120,30))
    pygame.draw.rect(screen,(70,70,70),(0,0,WIDTH,180))
    for y in range(20,180,30):
        pygame.draw.line(screen,(120,120,120),(0,y),(WIDTH,y),1)
    pygame.draw.circle(screen,(255,255,180),(100,70),30)

def goal():
    pygame.draw.rect(screen,WHITE,(WIDTH//2-250,90,500,15),3)
    pygame.draw.line(screen,WHITE,(WIDTH//2-250,90),(WIDTH//2-250,260),3)
    pygame.draw.line(screen,WHITE,(WIDTH//2+250,90),(WIDTH//2+250,260),3)
    for x in range(WIDTH//2-250, WIDTH//2+251, 25):
        pygame.draw.line(screen,GRAY,(x,90),(x,260),1)
    for y in range(90,261,25):
        pygame.draw.line(screen,GRAY,(WIDTH//2-250,y),(WIDTH//2+250,y),1)

def keeper(offset=0):
    x=WIDTH//2+offset; y=180
    pygame.draw.circle(screen,BLUE,(x,y),18)
    pygame.draw.line(screen,BLUE,(x,y+18),(x,y+75),5)
    pygame.draw.line(screen,BLUE,(x,y+35),(x-35,y+15),5)
    pygame.draw.line(screen,BLUE,(x,y+35),(x+35,y+15),5)
    pygame.draw.line(screen,BLUE,(x,y+75),(x-18,y+105),5)
    pygame.draw.line(screen,BLUE,(x,y+75),(x+18,y+105),5)

def shooter(step=0):
    x=WIDTH//2-step; y=HEIGHT-170
    pygame.draw.circle(screen,BLACK,(x,y),18,3)
    pygame.draw.line(screen,BLACK,(x,y+18),(x,y+70),3)
    pygame.draw.line(screen,BLACK,(x,y+35),(x-25,y+55),3)
    pygame.draw.line(screen,BLACK,(x,y+35),(x+25,y+55),3)
    pygame.draw.line(screen,BLACK,(x,y+70),(x-18,y+100),3)
    pygame.draw.line(screen,BLACK,(x,y+70),(x+18,y+100),3)

def ai_predict():
    if sum(history.values()) == 0:
        return random.choice(list(history.keys()))
    return max(history,key=history.get)

def animate_shot(target_x, dive_dir=None, goal_scored=True):
    startx,starty=WIDTH//2,HEIGHT-210
    dive=0
    if dive_dir=="LEFT": dive=-120
    elif dive_dir=="RIGHT": dive=120

    for i in range(60):
        stadium(); goal()
        shooter(i//3)
        keeper(int(dive*(i/60)))
        bx=startx+(target_x-startx)*(i/60)
        by=starty+(120-starty)*(i/60)
        pygame.draw.circle(screen,WHITE,(int(bx),int(by)),12)

        if goal_scored and i > 50:
            for s in range(0,15,3):
                pygame.draw.line(screen,YELLOW,(target_x-s,110),(target_x+s,240),1)

        pygame.display.flip()
        clock.tick(120)

def game_over():
    if player_score>bot_score: return "PLAYER WINS!"
    if bot_score>player_score: return "BOT WINS!"
    return "DRAW!"

running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            running=False

        if e.type==pygame.KEYDOWN:

            if state=="MENU":
                if e.key==pygame.K_1: state="KICK"
                if e.key==pygame.K_2: state="SAVE"

            elif state=="KICK":
                mp={pygame.K_a:"LEFT",pygame.K_s:"CENTER",pygame.K_d:"RIGHT"}
                if e.key in mp:
                    d=mp[e.key]
                    history[d]+=1
                    ai=ai_predict()
                    scored=d!=ai
                    animate_shot(goal_pos[d], ai, scored)
                    if scored:
                        player_score+=1; message="GOAL!"
                    else:
                        message="SAVED!"
                    current_round+=1

            elif state=="SAVE":
                mp={pygame.K_a:"LEFT",pygame.K_s:"CENTER",pygame.K_d:"RIGHT"}
                if e.key in mp:
                    save=mp[e.key]
                    bot=random.choice(["LEFT","CENTER","RIGHT"])
                    scored=save!=bot
                    animate_shot(goal_pos[bot], save, scored)
                    if scored:
                        bot_score+=1; message="BOT SCORES!"
                    else:
                        message="GREAT SAVE!"
                    current_round+=1

            elif state=="GAMEOVER":
                if e.key==pygame.K_r:
                    player_score=bot_score=0
                    current_round=1
                    history={"LEFT":0,"CENTER":0,"RIGHT":0}
                    state="MENU"

    if current_round>rounds:
        if player_score==bot_score:
            rounds+=1   # sudden death
            current_round=rounds
            message="SUDDEN DEATH!"
        else:
            state="GAMEOVER"

    stadium()

    if state=="MENU":
        goal(); shooter(); keeper()
        text("AI PENALTY SHOOTOUT",big,WHITE,WIDTH//2,300)
        text("1 = Kick Mode",font,YELLOW,WIDTH//2,400)
        text("2 = Save Mode",font,YELLOW,WIDTH//2,440)

    elif state in ("KICK","SAVE"):
        goal(); shooter(); keeper()
        pygame.draw.circle(screen,WHITE,(WIDTH//2,HEIGHT-210),12)
        text(f"Round {current_round}/{rounds}",font,WHITE,120,40)
        text(f"Player {player_score} - {bot_score} Bot",font,YELLOW,WIDTH//2,40)
        text(message,font,RED,WIDTH//2,700)
        text("A=Left  S=Center  D=Right",font,WHITE,WIDTH//2,660)
        text("KICK MODE" if state=="KICK" else "SAVE MODE",font,WHITE,WIDTH//2,620)

    elif state=="GAMEOVER":
        text("GAME OVER",big,WHITE,WIDTH//2,250)
        text(game_over(),big,YELLOW,WIDTH//2,350)
        text(f"Player {player_score} - {bot_score} Bot",font,WHITE,WIDTH//2,430)
        text("Press R to Restart",font,WHITE,WIDTH//2,500)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
