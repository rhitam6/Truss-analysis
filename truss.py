import numpy as np
import matplotlib.pyplot as plt


span = float(input("Truss span (m): "))
height = float(input("Truss height (m): "))
p = float(input("Load at centre B (N): "))

# Truss ABC    AB -> horizontal part = 4        AC = AB -> slented part (dist of C from mid point of AB = 1.5)
#  so by pythagoras, AC = AB = SQRT((2)^2 + (1.5)^2) = 2.5  
# so p = 1.5 , h = 2.5, b = 2


theta = np.arctan(height / (span / 2))    # sin = p/h
s = np.sin(theta)
c = np.cos(theta)

# f = p/(2 * np.sin(theta))    #force @ slanted members AC n BC
# f_ab = f * np.cos(theta)     # Force @ horizontal member AB

A = np.array([
    [-s, -s, 0, 0, -1],  #Joint D (Vertical)
    [-c, c, 0, 0, 0],    #Joint D (Horizontal)
    [0, 0, 0, 0, 1],     #Joint B (Vertical) 
    [c, 0, 1, 0, 0],     #Joint A (Horizontal) 
    [0, -c, 0, -1, 0]    #Joint C (Horizontal)
])
b = np.array([0, 0, p, 0, 0])
F = np.linalg.solve(A, b)



joints = {
    "A" : (0, 0),
    "B" : (span/2, 0),
    "C" : (span, 0),
    "D" : (span/2, height)
}

members = [("A", "D"), ("D", "C"), ("A", "B"), ("B", "C"), ("B", "D")]

for (start, end), force in zip (members, F) :
    x1, y1 = joints[start]
    x2, y2 = joints[end]

    if force < 0 :
        colour = "red" 
    else :
        colour = "blue"

    plt.plot([x1, x2], [y1, y2], color = colour, linewidth = 4, marker = "o")
    plt.text((x1 + x2) / 2, (y1 + y2) / 2, f"{force: .0f} N", ha = "center", fontsize = 9)


for name, (x, y) in joints.items() :
    plt.text(x, y + 0.08, name, ha = "center", fontsize = 12, fontweight= "bold")

plt.annotate("", xy = (span/2, 0), xytext=(span/2, height * 0.45), arrowprops=dict(arrowstyle = "->", color = "black", linewidth = 2))

plt.text(span/2 + 0.1, height * 0.25, f"{p:.0f} N", fontsize = 10)


plt.axis("equal")
plt.grid(True)
plt.title("Truss member forces (red = compression, blue = tension)")
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.tight_layout()
plt.show()