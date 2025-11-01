from turtle import Turtle

class Snake:
    def __init__(self):
        self.segments=[]
        self.create_snake()
        self.head=self.segments[0]
        self.move_distance=20
        self.up_angle=90
        self.down_angle=270
        self.left_angle=180
        self.right_angle=0
    def create_snake(self):
        start_positions=[(0,0),(-20,0),(-40,0)]
        for i in start_positions:
            self.add_segment(i)
    def add_segment(self,positions):
        segment=Turtle('square')
        segment.color('white')
        segment.penup()
        segment.goto(positions)
        self.segments.append(segment)
    def extend(self):
        self.add_segment(self.segments[-1].position())
    def move(self):
        for index in range(len(self.segments) -1,0,-1):
            new_x=self.segments[index -1].xcor()
            new_y=self.segments[index -1].ycor()
            self.segments[index].goto(new_x,new_y)
        self.head.forward(self.move_distance)
    def up(self):
        if self.head.heading()!=self.down_angle:
            self.head.setheading(self.up_angle)
    def down(self):
        if self.head.heading()!=self.up_angle:
            self.head.setheading(self.down_angle)
    def left(self):
        if self.head.heading()!=self.right_angle:
            self.head.setheading(self.left_angle)
    def right(self):
        if self.head.heading()!=self.left_angle:
            self.head.setheading(self.right_angle)


        