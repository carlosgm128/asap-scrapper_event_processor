def get_all_child_class(cls):
    children = set()
    sub_classes = cls.__subclasses__()
    for child in sub_classes:
        children.add(child)
        children.update(get_all_child_class(child))

    return children