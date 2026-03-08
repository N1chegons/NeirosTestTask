shapes = []

def add_shape(shape):
    shapes.append(shape)

def delete_shape(index):
    if 0 <= index < len(shapes):
        shapes.pop(index)
        return True
    return False

def get_all():
    return shapes