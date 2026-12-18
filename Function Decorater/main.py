def fence(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper    

@fence
def log():
    print("greeting")


log()