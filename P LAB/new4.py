from graphics import rectangle, circle
from graphics.threedgraphics import cuboid, sphere

print("Rectangle Area:", rectangle.area(10, 5))
print("Rectangle Perimeter:", rectangle.perimeter(10, 5))
print("Circle Area:", circle.area(7))
print("Circle Perimeter:", circle.perimeter(7))
print("Cuboid Surface Area:", cuboid.surface_area(4, 5, 6))
print("Cuboid Perimeter:", cuboid.perimeter(4, 5, 6))
print("Sphere Surface Area:", sphere.surface_area(5))
print("Sphere Volume:", sphere.volume(5))
