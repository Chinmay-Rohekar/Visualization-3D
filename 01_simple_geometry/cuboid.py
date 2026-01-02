import pygame
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import numpy as np
import os
import struct


# Function to load STL (handles both ASCII and Binary formats)
def load_stl(filename, scale_factor=0.1):
    vertices = []
    faces = []

    with open(filename, 'rb') as file:
        # Check for binary STL by reading the first 5 bytes
        header = file.read(5)
        if header == b'solid':
            # ASCII STL file
            file.seek(0)
            lines = file.readlines()
            for i in range(len(lines)):
                line = lines[i].strip().decode('utf-8')
                if line.startswith('facet normal'):
                    # Skip normal values as we're only interested in the vertices
                    continue
                elif line.startswith('outer loop'):
                    # Start reading vertices
                    vertex1 = list(map(float, lines[i + 1].split()[1:]))
                    vertex2 = list(map(float, lines[i + 2].split()[1:]))
                    vertex3 = list(map(float, lines[i + 3].split()[1:]))

                    # Scale the vertices down by the scale factor
                    vertex1 = [v * scale_factor for v in vertex1]
                    vertex2 = [v * scale_factor for v in vertex2]
                    vertex3 = [v * scale_factor for v in vertex3]

                    vertices.append(vertex1)
                    vertices.append(vertex2)
                    vertices.append(vertex3)
                    faces.append([len(vertices) - 3, len(vertices) - 2, len(vertices) - 1])
                elif line.startswith('endloop'):
                    continue
        else:
            # Binary STL file
            file.seek(0)  # Move to the beginning of the file
            file.read(80)  # Skip the 80-byte header
            num_triangles = struct.unpack('I', file.read(4))[0]  # Read the number of triangles

            for _ in range(num_triangles):
                normal = struct.unpack('3f', file.read(12))  # Skip normal vector
                vertex1 = struct.unpack('3f', file.read(12))
                vertex2 = struct.unpack('3f', file.read(12))
                vertex3 = struct.unpack('3f', file.read(12))
                file.read(2)  # Skip the attribute byte count (2 bytes)

                # Scale the vertices down by the scale factor
                vertex1 = [v * scale_factor for v in vertex1]
                vertex2 = [v * scale_factor for v in vertex2]
                vertex3 = [v * scale_factor for v in vertex3]

                vertices.append(vertex1)
                vertices.append(vertex2)
                vertices.append(vertex3)
                faces.append([len(vertices) - 3, len(vertices) - 2, len(vertices) - 1])

    return np.array(vertices), faces


# Function to set up basic lighting
def setup_lighting():
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)

    # Set light properties
    glLightfv(GL_LIGHT0, GL_POSITION, (1.0, 1.0, 1.0, 0.0))
    glLightfv(GL_LIGHT0, GL_DIFFUSE, (1.0, 1.0, 1.0, 1.0))  # Increase brightness
    glLightfv(GL_LIGHT0, GL_SPECULAR, (1.0, 1.0, 1.0, 1.0))

    glEnable(GL_DEPTH_TEST)


# Function to draw the STL model
def draw_stl(vertices, faces):
    glBegin(GL_TRIANGLES)
    for face in faces:
        for vertex_idx in face:
            glVertex3fv(vertices[vertex_idx])
    glEnd()


def main():
    # Path to your STL file
    stl_file = 'resources//Link1.stl'  # Replace with your STL file path

    # Load the STL file and scale it down by 10%
    vertices, faces = load_stl(stl_file, scale_factor=0.01)

    # Set up the window and OpenGL
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, pygame.DOUBLEBUF | pygame.OPENGL)

    # Set background color to a light gray to contrast the model
    glClearColor(0.8, 0.8, 0.8, 1.0)  # RGB values for light gray background

    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
    glTranslatef(0.0, 0.0, -5)  # Move the object away from the camera

    setup_lighting()  # Set up lighting

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # Draw the STL model
        draw_stl(vertices, faces)

        glRotatef(1, 3, 1, 1)  # Rotate the object to view it from different angles

        pygame.display.flip()
        pygame.time.wait(10)


if __name__ == "__main__":
    main()
