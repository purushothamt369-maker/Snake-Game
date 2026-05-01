# These line import the turtle,time,random
import turtle
import time
import random
#This line creates the screen
paper=turtle.Screen()
#this line gives the title for the game
paper.title("Snake Game")
#this line gives colour to the background
paper.bgcolor("green")
paper.setup(width=600,height=600)

#This line creates a variable with a value 0.1
delay=0.1
#this line creates the score
score=0
#This lines creates the highest score
high_score=0

#these lines create  the things related to the snake
snake=turtle.Turtle()
snake.color("blue")
snake.shape("square")
snake.penup()
snake.goto(0,0)
snake.direction="stop"

#these lines create the things related to apple
apple=turtle.Turtle()
apple.shape("circle")
apple.color("red")
apple.penup()
apple.goto(0,100)

#This line creates a variable that adds the segments
segments=[]

#THESE lines are reated to the pen which draws the score
score_drawer=turtle.Turtle()
score_drawer.color("white")
score_drawer.penup()
score_drawer.hideturtle()
score_drawer.goto(0,250)
score_drawer.write("score:0    high_score:0",align="center",font=("Courier", 18,"normal"))
# these lines will make the snake move by the specific direction
def go_up():
    if snake.direction != "down":
        snake.direction="up"
def go_down():
  if snake.direction != "up":
    snake.direction= "down"
def go_right():
   if snake.direction != "left":
      snake.direction="right"
def go_left():
   if snake.direction != "right":
      snake.direction="left"

def move():
   if snake.direction=="up":
      y=snake.ycor()
      snake.sety(y+6)

   if snake.direction=="down":
      y=snake.ycor()
      snake.sety(y-6)

   if snake.direction=="right":
      x=snake.xcor()
      snake.setx(x+6)

   if snake.direction=="left":
      x=snake.xcor()
      snake.setx(x-6)
# These will make the snake move when a specific key is pressed 
paper.listen()
paper.onkey(go_up,"Up")
paper.onkey(go_down,"Down")
paper.onkey(go_right,"Right")
paper.onkey(go_left,"Left")


# these lines will check if the snake has coldided withe the screen borders if colidded the added segments will be lost and the snake will come bake to x=0,y=0 coordinates and the game will start from the begining
while True:
   paper.update()

   if snake.xcor() > 290 or snake.xcor() < -290 or snake.ycor() > 290 or snake.ycor() < -290:
      time.sleep(1)
      snake.goto(0,0)
      snake.direction="stop"
       # This line deletes a segment away from the snake
      for segment in segments:
         segment.goto(1000,1000)
      segments.clear()
   # these lines display the score It,s look size shape font it's alighnment And style
      score=0
      score_drawer.clear()
      score_drawer.write("score:{} high score:{}".format(score,high_score),align="center",font=("Courier",18,"classic"))
   # these lines change the apples position when eaten
   if snake.distance(apple)<20:
      x=random.randint(-290,290)
      y=random.randint(-290,290)
      apple.goto(x,y)
     # These lines will append a segment to the snake when it eats the apple and also gives the colour and shape to the new segment
      new_segment=turtle.Turtle()
      new_segment.shape("square")
      new_segment.color("lightgreen")
      new_segment.penup()
      segments.append(new_segment)
     #This line will increase the score by 10 when the apple is eaten by the snake 
      score+=10
     #This line will check if the user score is greater than the high score
      if score>high_score:
     # This line will clear the high score and make it same as the user's score    
         high_score=score
      #This line will clear every thing     
      score_drawer.clear()
      #This line draws the new sore and high score
      score_drawer.write("score:{} high score:{}".format(score,high_score),align="center",font=("Courier",18,"normal"))
   #These lines will take the segments to the the correct position of the snake   
   for index in range(len(segments)-1,0,-1):
      x=segments[index-1].xcor()
      y=segments[index-1].ycor()
      segments[index].goto(x,y)
   
   if len(segments) > 0:
      x=snake.xcor()
      y=snake.ycor()
      segments[0].goto(x,y)


  #This line will call the function move()
   move()
   #These lines will delete the segments from the snake and end the game when the snake toches it,s body.
   for segment in segments:
      if segment.distance(snake)<20:
         time.sleep(1)
         snake.goto(0,0)
         snake.direction="stop"
        # these lines will take the segments to x=1000,y=1000 and clear the list "segments".
         for segment in segments:
            segment.goto(1000,1000)
         segments.clear()
        # these line will make the score and high score 0
         score=0
         score_drawer.clear()
         score_drawer.write("score:{} high score:{}".format(score,high_score),align="center",font=("Courier",18,"normal"))
   time.sleep(delay)
         

#This line will hold the screen.