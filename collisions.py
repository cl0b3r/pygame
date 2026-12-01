def collides(first, second):
    """Return True only if visible pixels of both objects touch.

    Both objects need a rect (position and size) and a mask (which pixels are opaque).
    """
    # Cheap test first: if the rectangles do not even touch, there is nothing else to check
    if not first.rect.colliderect(second.rect):
        return False
    # Position of the second mask measured from the top left corner of the first one
    offset = (second.rect.x - first.rect.x, second.rect.y - first.rect.y)
    return first.mask.overlap(second.mask, offset) is not None
