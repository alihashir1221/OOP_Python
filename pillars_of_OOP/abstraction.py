class Car:
    def __init__(self):
        self.clutch = False
        self.brk = False
        self.acc = False
    def start(self):
        self.clutch = True
        self.acc = True
        print("Engine has started...")
car1 = Car()        #methods inside def start is not included here as it is hidden inside.
car1.start()        #methods inside def start is not included here as it is hidden inside.