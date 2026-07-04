import pgzrun 
import random
import time

HEIGHT = 600
WIDTH = 800 

score = 0

num_of_sat = 8

start_time = 0
end_time = 0
total_time = 0

next_satellite = 0

sat_army = []

gameover = False

TITLE = "Space"

def create_satellite():
    global start_time
    for i in range(num_of_sat):
        satellite = Actor("satellite")
        satellite.pos = random.randint(40,WIDTH-40),random.randint(40,HEIGHT-40)
        sat_army.append(satellite)
    start_time = time.time()



def draw():   
    screen.blit("background",(0,0))
    number = 1
    for i in sat_army:
        screen.draw.text(str(number),(i.pos[0],i.pos[1]+20))       
        i.draw()
        number = number + 1 

    if next_satellite < num_of_sat:
        total_time = time.time() - start_time
        screen.draw.text(str(round(total_time,1)),(10,10),fontsize = 30)
    else:
        screen.draw.text(str(round(total_time,1)),(10,10),fontsize = 30)





create_satellite()





pgzrun.go()