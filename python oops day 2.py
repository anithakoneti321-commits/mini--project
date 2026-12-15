
class Rambabu:
    surname = 'koneti'

    def __init__(self, inc_v1, inc_v2):
        print(inc_v1, inc_v2)

    def color(self):
        c = 'white'
        print(c)

    def iq(self):
        iq = 170
        print(iq)


class Anitha(Rambabu):

    def __init__(self, x, y):
        super().__init__(x, y)
        print(super().surname)
        super().color()
        super().iq()


obj = Anitha(10, 20)



