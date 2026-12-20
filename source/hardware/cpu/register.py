class Register:
    def __init__(self, name, size, value=0):
        self.name = name
        if size <= 0:
            raise ValueError("Size of register must be greater than 0")
        else:
            self.size = size 
        if value < 0:
            value = (1 << size) + value
        self.value = value  % (1 << size)

    def write(self, value):
        if value < 0:
            value = (1 << self.size) + value
        self.value = value % (1 << self.size)
    
    def read(self):
        return self.value
    
    def read_signed(self):  
        """
        # as number is represented using two's complement so 50% are +ve and 50% are -ve so 
        # if number is greater than 2^(size-1) then it means that it is negative number
        # else its a postive number because first half of the numbers are positive and second half are negative
        """
        if self.value >= (1<< (self.size-1)):
            return self.value - (1 << self.size)
        else:
            return self.value

    def clear(self):
        self.value = 0

