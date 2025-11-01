from turtle import Turtle
import random 
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape('circle')
        self.speed(0)
        self.penup()
        self.color('blue')
    def refresh(self):
        self.goto(random.randint(-210,210),random.randint(-210,210))