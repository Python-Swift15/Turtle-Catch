import turtle, time, random   # Challenge 1 (random added)

# =========================
# STEP 1 - Screen setup
# =========================
screen = turtle.Screen()
screen.setup(400, 300)
screen.tracer(0, 0)

# =========================
# STEP 1 - Player turtle
# =========================
t = turtle.Turtle()
t.shape("turtle")
t.pu()

# =========================
# EXERCISE 1 - Draw ground
# =========================
t.goto(-200, -50)
t.pd()
t.forward(400)
t.pu()
t.goto(0, 0)

# =========================
# STEP 4 - Fruit
# =========================
f = turtle.Turtle()
f.pu()
f.shape("circle")
f.color("red")
f.goto(0, 150)
f.seth(-90)

# =========================
# CHALLENGE 3 - Score
# =========================
score = 0
scoreturt = turtle.Turtle()
scoreturt.hideturtle()
scoreturt.pu()
scoreturt.goto(0, 130)

def update_score():
    scoreturt.clear()
    scoreturt.write(f"Score: {score}",
                    align="center",
                    font=('Arial', 11, 'normal'))

update_score()

# =========================
# CHALLENGE 2 - Lives
# =========================
lives = 3
lifeturt = turtle.Turtle()
lifeturt.hideturtle()
lifeturt.pu()

def draw_lives():
    lifeturt.clear()
    lifeturt.goto(-180, 120)
    for i in range(lives):
        lifeturt.write("❤️ ", move=True, font=("Arial", 12, "normal"))

draw_lives()

# =========================
# FINAL STEP - Movement system
# =========================
speed = 0

def go_left():
    global speed
    t.seth(180)
    speed = 3

def go_right():
    global speed
    t.seth(0)
    speed = 3

def stop():
    global speed
    speed = 0

# Keyboard controls (fixed lag)
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")
screen.onkeyrelease(stop, "Left")
screen.onkeyrelease(stop, "Right")
screen.listen()

# =========================
# MAIN LOOP
# =========================
while True:

    # =========================
    # EXERCISE 3 - Screen bounds
    # =========================
    if t.xcor() < -200:
        speed = 0
        t.setx(-200)
    elif t.xcor() > 200:
        speed = 0
        t.setx(200)
    else:
        t.forward(speed)

    # =========================
    # EXERCISE 4 - Fruit falling
    # =========================
    f.forward(2)

    # =========================
    # STEP 5 - Catch fruit
    # =========================
    if f.distance(t) < 20:
        f.sety(150)

        # Challenge 1 - random position
        f.setx(random.randint(-200, 200))

        # Challenge 3 - score increase
        score += 1
        update_score()

    # =========================
    # CHALLENGE 2 - Missed fruit
    # =========================
    if f.ycor() < -150:
        lives -= 1
        draw_lives()

        if lives > 0:
            f.sety(150)
            f.setx(random.randint(-200, 200))
        else:
            # Game over
            f.hideturtle()
            scoreturt.goto(0, 0)
            scoreturt.write("GAME OVER",
                            align="center",
                            font=('Arial', 16, 'bold'))
            break

    screen.update()
    time.sleep(0.0166)

turtle.mainloop()
