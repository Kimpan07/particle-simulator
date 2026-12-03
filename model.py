import math

# Task (2/12): Define a class Vec

class Vec:
    def __init__(self, x, y):
        self.x=x
        self.y=y

    def __repr__(self):
        vector = f"({self.x},{self.y})"
        return (vector)

    def __rmul__(self,factor):
       result=Vec(self.x*factor,self.y*factor)
       return result

    def __add__(self, other):
        result=Vec(self.x+other.x,self.y+other.y)
        return result

    def __sub__(self, other):
        result=Vec(self.x-other.x,self.y-other.y)
        return result

    def norm(self):
        result=math.sqrt(self.x**2+self.y**2)
        return result

    def get_coords(self):
        return (self.x, self.y)



# Task (3/12): Additionally define a function dot(u, v)

def dot(u, v):
    result=u.x*v.x+u.y*v.y
    return result

# Task (4/12): Create a class Particle

class Particle:
    def __init__(self, mass, position, velocity, radius):
        self.mass=mass
        self.position=position
        self.velocity=velocity
        self.radius=radius
        # print(mass)
        # print (position)
        # print(velocity)
        # print(radius)
        #print (self.position)
        #print (self.velocity)
 
# Task (5/12): In the Particle class, implement a method inertial_move(self, dt).

    def inertial_move(self, dt):
        movement=Vec.__rmul__(self.velocity, dt)
        self.position=Vec.__add__(movement,self.position)
        return self.position


        
# Task (6/12): In the Particle class, implement a method apply_force(self, dt, f)


    def apply_force(self, dt, f):
        # print("vektor=", self)
        # print("Tidsskillnad=", dt)
        # print("Kraft=", f)
        # print("Massa=", mass)
        a=Vec.__rmul__(f, 1/self.mass)
        da=Vec.__rmul__(a,dt)
        self.velocity=Vec.__add__(da,self.velocity)
        return self.velocity

##########################################
### NB. Tasks 7–8 are done in view.py. ###
##########################################


# Task (9/12): In the Particle class, add a method bounding_box(self)


    def bounding_box(self):
        radius=self.radius
        Vector1=Vec(-(radius),radius)
        Vector2=Vec(radius, -(radius))
        vector_1=Vec.__add__(self.position, Vector1)
        vector_2=Vec.__add__(self.position, Vector2)

        return (vector_1, vector_2)



###########################################
### When you're done with all 12 tasks: ###
### forces/other features in this file! ###
###########################################
