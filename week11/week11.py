# import turtle
# from zipfile import sizeEndCentDir
#
#
# def fizz_buzz(n):
#     for i in range(1, n + 1):
#         if i % 15 == 0:
#             print("FizzBuzz")
#
#             elif i % 3 == 0:
#             print("Fizz")
#
#             elif i % 5 == 0:
#             print("Buzz")
#
#         else:
#             print(i)
#
#
# fizz_buzz(16)
#
#
# def digit_sum(n):
#     sum = 0
#     while n > 0:
#         total=total+n%10
#         n=n//10
#         print(n)
#         return total
#
# def alternate_case(s):
#     result=""
#     for i in range(len(s)):
#         if i%2==0:
#             result=reult+s[i].upper()
#         else:
#             result=result+s[i].lower()
#     return result
#
#
# print(alternate_case("doganyaman"))
#
#
# def draw_polygon(t, sides , length):
#     for i in range(sides):
#         t.fd(length)
#         t.left(360/sides)
#
#
# wn=turtle.Screen()
# wn.bgcolor("lightgreen")
# t=turtle.Turtle()
# t.pensize(3)
# colors=["red", "yellow", "blue"]
#
# for i in range(3):
#     t.penup()
#     t.goto(-150 + i*200, -30)
#     t.pendown()
#     t.color(colors[i])
#     draw_polygon(t, i + 3, 60)
#
# wn.exitonclick()
# def filled_sqare(t :{fillcolor, begin_fill, forward, left}) ,size,color
# t.fillcolor(color)
# t.begin_fill()
# for i in range(4):
#     t.forward(size)
#     t.left(90)
#     t.forward(size)
#     t.left(90)
import turtle


def draw_square(t , size, filled):
    if( filled ):
        t.begin_fill()
        for i in range(4):
            t.forward(size)
            t.left(90)
        if( filled ):
            t.end_fill()


wn=turtle.Screen()
wn.bgcolor("white")
t=turtle.Turtle()
size=40
for i in range(6):
    


