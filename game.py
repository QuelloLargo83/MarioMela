#!/usr/bin/python3

from time import sleep

import pygame
import math
import os
import audioop
from OptionChooser import *
from ScoreMng import *
from cfg import *
from Bowser import *
from Mario import *
from Mela import *
from Cherry import *

# settaggio percorso e file database
cwd = os.path.dirname(__file__)
dbfile = cwd +  bars + DB_PATH_NAME + bars + SCORE_DB_FILE

pygame.init()

pygame.display.set_caption("MARIO MELA") #titolo finestra


sfondo = pygame.image.load(BG_IMAGE)
width = sfondo.get_width()
height = sfondo.get_height()
screensize = (width,height)
screen = pygame.display.set_mode(screensize)
counter_gioco = MAX_TIME             # secondi di gioco
marioXinit = MARIO_X_INIT            # posizione X iniziale di mario all'interno della finestra
marioYinit = MARIO_Y_INIT            # posizione Y iniziale di mario all'interno della finestra
mario_speed = MARIO_SPEED
mario_angle = MARIO_ANGLE
mela_dis = pygame.image.load(MELA_IMG)
gameover = pygame.image.load(GAME_OVER_IMG)
gameover = pygame.transform.scale2x(gameover) # raddoppio le dimensioni di gameover
mela_sound = pygame.mixer.Sound(MELA_HIT_SOUND)     
mela_sound.set_volume(0.8)
mariojump_sound = pygame.mixer.Sound(MARIO_JUMP_SOUND)
mariojump_sound.set_volume(0.2)
Punteggio = 0
player_name = "player"
# coordinate iniziali di bowser
bowserXinit = width/2
bowserYinit = height/2 +100
bowserMovinit = 10 # Bowser range spostamento iniziale
#timer frequenza mele
TIMER_mele = pygame.USEREVENT
pygame.time.set_timer(TIMER_mele,TIMER_meleSet) #il secondo parametro indica ogni quanto viene triggerato il timer

#timer frequenza ciliegie
TIMER_cherry = pygame.USEREVENT +2
pygame.time.set_timer(TIMER_cherry,TIMER_cherrySet) #il secondo parametro indica ogni quanto viene triggerato il timer

#timer di gioco
Timer_gioco = pygame.USEREVENT +1 
pygame.time.set_timer(Timer_gioco,TIMER_giocoSet)


#######################
## ISTANZE OGGETTI ####
#######################

# Init oggetto Salvataggio Punteggio
ScMng = ScoreMng(dbfile, screen) 

# Init Oggetto Bowser
bowserobj = Bowser(BOWSER_IMG, bowserXinit, bowserYinit, bowserMovinit, counter_gioco)

# Init Oggetto Protagonista
MainCharacter = Mario(P1_IMAGE, MARIO_X_INIT, MARIO_Y_INIT)

#####################

def SchermataIniziale():
    """Gestione Schermata iniziale

    Returns:
        pygame.image : immagine pygame del personaggio da usare
    """
    ### SCHERMATA INIZIALE ####
    winOption = OptionChooser(
                            screen, 
                            bg=BG_IMAGE_MENU,
                            choiceimg=CHOICE_IMAGE,
                            p1image=P1_IMAGE,
                            p2image=P2_IMAGE,
                            p3image=P3_IMAGE,
                            font=FONTNAME,
                            fontcolor=FONTCOLOR
                            )
    

    while winOption.running == 1:
        winOption.disegnaschermo()
        winOption.aggiorna()
    
    global player_name
    player_name = winOption.playerName

    # aggiorno l'immagine del protagonista in base alla scelta effettuata
    match int(winOption.ret_scelta):
        case 1:
            MainCharacter.Image = P1_IMAGE #test
            MainCharacter.gameImage = pygame.image.load(P1_IMAGE) #test
        case 2:
            MainCharacter.Image = P2_IMAGE #test
            MainCharacter.gameImage = pygame.image.load(P2_IMAGE) #test
        case 3:
            MainCharacter.Image = P3_IMAGE #test
            MainCharacter.gameImage = pygame.image.load(P3_IMAGE) #test
    
    return MainCharacter.gameImage
    ###############################





############      
# GAMEOVER #
############
def stop():
    """Definisce cosa avviene in caso di gameover
    """
    # spegni ogni altra musica assicurandoti che non ci siano conflitti con il suono di game over
    pygame.mixer.music.stop()
    StopFastMusic()     # musica velocizzata (ciliegia), che gira su un canale a parte
    pygame.mixer.stop() # eventuali effetti sonori ancora in riproduzione
    # carica e riproduci il suono di game over
    pygame.mixer.music.load(GAME_OVER_SOUND)
    pygame.mixer.music.play(0)
    pausa = True

    #avviso che si puo ricominciare
    myFont = pygame.font.SysFont(FONTNAME, 14)
    Label = myFont.render("PRESS SPACE TO RESTART", 1, FONTCOLOR)
    screen.blit(Label, (width/2-60,height/2+100))
    screen.blit(gameover,(width/2 - 130,height/2)) #disegno gameover
    bowserobj.reinitMovDisplacement()
    aggiorna()

    while pausa:
        for event in pygame.event.get():
            if (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
              del mele[0:-1]                #cancello tutte le mele
            
              InitMusic()
              MainCharacter.rePositionInit #TEST
              global Punteggio
              
              # inserisco il punteggio attuale nel database
              global player_name
              ScMng.InsertScore(score=Punteggio,timer=MAX_TIME,playerN= player_name)
              
              # mostro i top scorer
              fontScore = pygame.font.SysFont(FONTNAME, 16)
              ScMng.showboard = 1
              while ScMng.showboard == 1:
                ScMng.showleader_board(fontScore, FONTCOLOR)
                ScMng.aggiorna()
                

              Punteggio = 0
              pausa = False
              

            if event.type == pygame.QUIT:   # do comunque la possibilita di uscire
              pygame.quit() 
    

def pausa():
    """gestione pausa gioco
    """
    pausa = True
    pygame.mixer.music.pause()

    #avviso che si puo ricominciare
    myFont = pygame.font.SysFont(FONTNAME, 25)
    Label = myFont.render("PREMI SPAZIO PER RICOMINCIARE", 1, FONTCOLOR)
    screen.blit(Label, (width/2-60,height/2+100))
    aggiorna()

    while pausa:
        for event in pygame.event.get():
            if (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
                pygame.mixer.music.unpause()
                pausa = False



    
_fast_music_cache = {}   # velocità -> pygame.mixer.Sound già ricampionato
_fast_music_channel = None

def StopFastMusic():
    """Ferma l'eventuale musica velocizzata
    """
    if _fast_music_channel is not None:
        _fast_music_channel.stop()

def SetMusicSpeed(speed=1.0):
    """Cambia la velocità di riproduzione della musica principale.
    pygame.mixer.music non supporta la velocità, quindi il brano viene
    ricampionato: aumentando la velocità aumenta anche l'intonazione.

    Args:
        speed (float): fattore di velocità (1.0 = normale, 1.5 = 50% più veloce)
    """
    global _fast_music_channel
    if speed <= 0:
        raise ValueError("speed deve essere maggiore di 0")

    if speed == 1.0:
        StopFastMusic()
        pygame.mixer.music.load(MAIN_THEME)
        pygame.mixer.music.play(-1)
        return

    if speed not in _fast_music_cache:
        freq, fmt, channels = pygame.mixer.get_init()
        raw = pygame.mixer.Sound(MAIN_THEME).get_raw()
        # interpreto i campioni come se fossero a freq*speed Hz e li riporto a freq Hz
        fast, _ = audioop.ratecv(raw, abs(fmt) // 8, channels, int(freq * speed), freq, None)
        _fast_music_cache[speed] = pygame.mixer.Sound(buffer=fast)

    pygame.mixer.music.stop()
    StopFastMusic()
    _fast_music_channel = _fast_music_cache[speed].play(loops=-1)

def InitMusic():
    """Inizializzazione musica di sistema
    """
    StopFastMusic()
    pygame.mixer.pre_init(22050, 16, 2, 8192)
    pygame.mixer.music.load(MAIN_THEME)
    pygame.mixer.music.play(-1)

def inizializza():
    """gestisce inizializzazione del gioco
    """
    global mele
    mele = []
    mele.append(mela_c(mela_dis, width, height-PIXEL_BASE_BACKGROUND))           #inizio a popolare la la lista di istanze della classe mele_c

    global cherry
    cherry = []
    cherry.append(Cherry(CHERRY_IMG, random.randint(0, width), random.randint(0, height -PIXEL_BASE_BACKGROUND)))
    
    InitMusic()
    mario = SchermataIniziale()
    mario_rect, mario_flip = MainCharacter.reInit(mario) #TEST

    return mario_rect, mario, mario_flip
    
def disegna():
    """gestisce il disegno dinamico dello sfondo e degli oggetti
    """
    global left
    screen.blit(sfondo,(0,0))
    if left == False:
        MainCharacter.disegna(screen) #TEST
    if left == True:
        MainCharacter.disegna_flip(screen) # TEST
    for m in mele:
        m.disegna(screen)
    for c in cherry:
        c.disegna(screen)
    

    #disegno il punteggio
    myFont = pygame.font.SysFont(FONTNAME, 36)
    Label_Punteggio = myFont.render('SCORE: ' + str(Punteggio), 1, FONTCOLOR)
    screen.blit(Label_Punteggio, (10, 10))   

    #disegno tempo di gioco
    Label_CounterGioco = myFont.render('TIME: ' + str(counter_gioco), 1, FONTCOLOR)
    screen.blit(Label_CounterGioco, (10, 40))   

    
    # disegno il nemico
    bowserobj.disegna(screen)



def collisione():
    """gestione collisione tra i vari oggetti dello schermo
    """
    for m in mele:
        # m.check_collision()
        if MainCharacter.rect.colliderect(m.rect):
            # m.attrib = (str(m.__getattribute__))          # ricavo un id della mela che ha generato la collisione
            mela_sound.play()
            mele.remove(m)
            global Punteggio
            Punteggio += 1
            
        if bowserobj.rect.colliderect(m.rect):
            mela_sound.play()
            mele.remove(m)  
            bowserobj.update_power_bar(10)
            # aumento la velocità delle fireball già presenti e di Bowser stesso
            for fb in bowserobj.Fireballs:
                fb.increase_speed(2)
            bowserobj.InitMov +=2

    for c in cherry:
        if MainCharacter.rect.colliderect(c.rect):
            cherry.remove(c)
            MainCharacter.IncreaseSpeed(MARIO_SPEED_INCREASE) # aumento velocità di Mario
            SetMusicSpeed(1.25)              # aumento la velocità della musica
            # reimposto la velocità dopo alcuni secondi
            pygame.time.set_timer(pygame.USEREVENT + 2, 10000)

        

def aggiorna():
    """gestione aggiornamento schermo
    """
    pygame.display.update()
    pygame.time.Clock().tick(FPS) #regola la velocità del ciclo principale


# def ResetGame():
#     global counter_gioco
#     counter_gioco = MAX_TIME
#     stop()
#     mario_rect, mario, mario_flip = inizializza() # ad ogni game over rifaccio scegliere il personaggio
#     bowserobj.update_power_bar(0)


# inizializzo il personaggio
mario_rect, mario, mario_flip = inizializza()


##############
## GAMELOOP ##
##############
while 1:
    
    MainCharacter.rect.centery += VEL_grav #TEST
    
    # EVENTI GESTITI DURANTE IL GIOCO #
    for event in pygame.event.get():
        # chiudo la finestra, chiudo il gioco
        # if event.type == pygame.QUIT:
        #    pygame.quit()     
        if event.type == pygame.USEREVENT + 2:
            MainCharacter.ResetSpeed()
            SetMusicSpeed(1.0)
            pygame.time.set_timer(pygame.USEREVENT + 2, 0) # stop the timer
        
        if (event.type == pygame.KEYDOWN and event.key ==  pygame.K_ESCAPE):
                pygame.quit()
        
        # aggiungo le mele a tempo
        if event.type == TIMER_mele:
            mele.append(mela_c(mela_dis, width, height))

        # aggiornamento timer di gioco per bowser
        if event.type == Timer_gioco:
            #global counter_gioco
            counter_gioco -= 1    

        #aggiungo le ciliegie a tempo
        if event.type == TIMER_cherry:
            cherry.append(Cherry(CHERRY_IMG, random.randint(0, width), random.randint(0, height -PIXEL_BASE_BACKGROUND)))


        # muovo mario con le frecce
        if (event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT):
            MainCharacter.moveCharacter(10, 0)
            left = False
        
        if (event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT):
            MainCharacter.moveCharacter(-10, 0)
            left = True
        
        if (event.type == pygame.KEYDOWN and event.key == pygame.K_UP):
            mariojump_sound.play()
            MainCharacter.moveCharacter(0, -70)
            
        if (event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN):
            MainCharacter.moveCharacter(0, 10)

        if (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
            pausa()

        # aggiornamento timer di gioco per bowser
        bowserobj.actualtimer = counter_gioco

 
    #############################
    ## LIMITI MOVIMENTI MARIO ###
    #############################
    MainCharacter.movement_limits(width) #TEST
  

    #se scade tempo di gioco
    if  counter_gioco ==0:
        counter_gioco = MAX_TIME
        stop()        
        mario_rect, mario, mario_flip = inizializza() # ad ogni game over rifaccio scegliere il personaggio
        bowserobj.reset_power_bar()
    
    # gestione movimento casuale di bowser
    
    if (pygame.time.get_ticks() % 2):
        bowserobj.direzione = random.randint(1,4)
        bowserobj.random_move(bowserobj.direzione)
    

    # limito i movimenti di bowser
    bowserobj.movement_limits(width)

    disegna()
    aggiorna()
    collisione() # controllo collisione con le mele
    bowser_collision = bowserobj.check_collision(mario_rect) # controllo collisione con bowser
    
    # controllo collisione di Mario con le fireballs di bowser
    for fb in bowserobj.Fireballs:
        fb.check_collision(mario_rect)
        if fb.collision:
            print("Mario hit by fireball!")
            counter_gioco = MAX_TIME
            stop()        
            mario_rect, mario, mario_flip = inizializza() # ad ogni game over rifaccio scegliere il personaggio
            bowserobj.reset_power_bar()
            for fb in bowserobj.Fireballs:
                fb.kill()
    

    # se il personaggio colpisce il cattivo
    if bowser_collision:
        bowserobj.collision = 0
        counter_gioco = MAX_TIME
        stop()        
        mario_rect, mario, mario_flip = inizializza() # ad ogni game over rifaccio scegliere il personaggio
        bowserobj.reset_power_bar()
        for fb in bowserobj.Fireballs:
            fb.kill()

