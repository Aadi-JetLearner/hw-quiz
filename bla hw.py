import pgzrun
import random
import os
import time
os.environ["SDL_VIDEO_CENTERED"] = "1"

WIDTH = 750
HEIGHT = 750
Score = 0
Time = 12
def Change_Timer():
    global Time
    if Time>0:
      Time = Time-1
    else:
        end_game()

filer = "Questions2.txt"
Q = ["Which gas do plants absorb from the atmosphere?,Oxygen,Nitrogen,Carbon Dioxide,Hydrogen,3",
"What is the hardest natural substance on Earth?,Gold,Iron,Diamond,Silver,3",
"Who was the first person to walk on the Moon?,Yuri Gagarin,Buzz Aldrin,Neil Armstrong,Michael Collins,3",
"Which ocean is the largest?,Atlantic Ocean,Indian Ocean,Arctic Ocean,Pacific Ocean,4",
"How many continents are there on Earth?,Five,Six,Seven,Eight,3",
"What is the chemical symbol for gold?,Go,Gd,Au,Ag,3",
"Which country hosted the 2016 Summer Olympics?,China,Brazil,UK,Russia,2",
"What planet is known as the Red Planet?,Venus,Jupiter,Mars,Saturn,3",
"Who painted the Mona Lisa?,Vincent van Gogh,Pablo Picasso,Leonardo da Vinci,Michelangelo,3",
"What is the boiling point of water at sea level (°C)?,90,95,100,110,3"]


def Split():
    random.shuffle(Q)
    return(Q.pop(0).split(","))

List = Split()

print(List)

     
                                                         
print(Q)

       


clock.schedule_interval(Change_Timer,1)




moving_rectangle = Rect(15,25,700,55)
Question_Display = Rect(55,100,600,140)
Answer_Box1 = Rect(15,350,250,135)
Answer_Box2 = Rect(290,350,250,135)
Answer_Box3 = Rect(290,500,250,135)
Answer_Box4 = Rect(15,500,250,135)
Answer_Boxes = [Answer_Box1,Answer_Box2,Answer_Box3,Answer_Box4]
Timer = Rect(570,250,160,160)
Skip_Button = Rect(570,445,160,300)


def draw():
    screen.fill(color = "blue")
    screen.draw.filled_rect(moving_rectangle,"red")
    screen.draw.filled_rect(Question_Display,"red")
    screen.draw.filled_rect(Answer_Box1,"green")
    screen.draw.filled_rect(Answer_Box2,"green")
    screen.draw.filled_rect(Answer_Box3,"green")
    screen.draw.filled_rect(Answer_Box4,"green")
    screen.draw.filled_rect(Timer,"orange")
    screen.draw.filled_rect(Skip_Button,"red")
    screen.draw.textbox("Welcome To Quiz Master!!!",moving_rectangle,color = "black")
    screen.draw.textbox("SKIP ):",Skip_Button,color = "green", angle = 90, shadow = (0.5,0.5),scolor = "black")
    screen.draw.textbox(str(Time),Timer,color = "green", shadow = (0.6,0.6),scolor = "red")
    screen.draw.textbox(List[0],Question_Display,color = "orange")
    screen.draw.textbox(List[1],Answer_Box1,color = "green")
    screen.draw.textbox(List[2],Answer_Box2,color = "orange")
    screen.draw.textbox(List[3],Answer_Box3,color = "red")
    screen.draw.textbox(List[4],Answer_Box4,color = "black")
def update():
    moving_rectangle.x = moving_rectangle.x - 8
    if moving_rectangle.right < 0:
        moving_rectangle.left = WIDTH


def end_game():
    global List,Time
    List = ["Game over! You got {} questions correct!!".format(Score),"-","-","-","-",5]
    Time = 0



def correct_answer():
    global Score,List,Time
    Score = Score + 1
    if Q:
       List = Split()
       Time = 15
    else:
        end_game()




    


def on_mouse_down(pos):
    global Time,List
    if Skip_Button.collidepoint(pos):
        if Q:
            List = Split()
            Time = 15
    Index = 1
    for i in Answer_Boxes:
        if i.collidepoint(pos):
            if Index is int(List[5]):
                correct_answer()
                print("correct")
            else:
                end_game()
        Index = Index + 1


    

pgzrun.go()