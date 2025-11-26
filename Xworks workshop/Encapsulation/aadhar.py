class Aadhar:
    def __init__(self,name, number,dob,finger_print,retina):
        self.name = name
        self.number = number
        self.dob = dob
        self._finger_print =finger_print
        self.__retina = retina

    def display(self):
        print(self.name)
        print(self.number)
        print(self.dob)
        print(self._finger_print)
        print(self.__retina)

aadar=Aadhar("asd",91083436,"1-jan-2002",True,True)
aadar.display()
