def table(args):
    return [f"{args}x{i} = {args*i}" for i in range(1,11)]


class Add():
    def __init__(self,a,b):
        self.x=a
        self.y=b
    def __add__(self,other):
        return {self.x*other.x,self.y*other.y}


