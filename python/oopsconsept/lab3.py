class bankAccount:
    def __init__(self, name, balance):
        self.name = name            #its a public attribute
        self._balance = balance        #its a protected attribute due to this '_before attribut' /also __for private attribute

acc1 = bankAccount("Rahul Yadav",10000)
print(acc1.name,acc1.balance)