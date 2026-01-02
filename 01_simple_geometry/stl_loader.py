import trimesh


def view_stl(file_path):
    # Load the STL file as a mesh
    mesh = trimesh.load_mesh(file_path)

    # Visualize the mesh
    mesh.show()


if __name__ == "__main__":
    stl_file = 'resources//Link1.stl'  # Replace with your STL file path
    view_stl(stl_file)
