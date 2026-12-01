# Task (7/12): Draw on canvas
from tkinter import *
from model import *



root = Tk()
canvas = Canvas(root, bg="white", width=800, height=600)
canvas.pack()

o = canvas.create_oval(80, 30, 140, 150, fill="blue")

#canvas.update_idletasks() # <-- add this line if you see a blank window!

# input()


# Task (8/12): Define a new function to_canvas_coords(canvas, u)


def to_canvas_coords(canvas, u):
    print (canvas)
    print (u)

#######################################
### NB. Task 9 is done in model.py. ###
#######################################

# Task (10/12): Define a new function move_oval_to(o, u1, u2)

# Task (11/12): Define a new function create_oval(canvas, particle)

# Task (12/12): Define a function simulation_loop(f, timestep, particles)
