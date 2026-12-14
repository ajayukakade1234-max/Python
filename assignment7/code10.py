def triangle_type(a , b , c):
    if a + b + c != 180:
        return "Invalid Triangle"
    elif a < 90 and b < 90 and c < 90:
        return "Triangle is Acute"
    else:
        return "Triangle is Obtuse"

print(triangle_type(60,60,60))
