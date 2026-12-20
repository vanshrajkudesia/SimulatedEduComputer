class ProgramCounter(Register):
    """
    The Program Counter (PC) is a register that holds the address of the next instruction to be executed in a CPU.
    It is automatically incremented after each instruction fetch, allowing the CPU to execute instructions sequentially.
    The PC can also be modified by control flow instructions such as jumps and branches.
    """
    
    def __init__(self, address_bits, value = 0): # number of bits used for addressing
        super().__init__("PC", address_bits, value)

    def increment(self):
        """
        Increment the program counter by the one byte.
        """
        self.value  = (self.value+1) % (1<< self.size)

    def jump(self, address):
        """
        Set the program counter to a specific address, allowing for jumps in the instruction flow.
        """
        if address < 0: 
            raise ValueError("Address must be non-negative")
        if address >= (1 << self.size):
            raise ValueError(f"Address {address} exceeds the maximum value for a {self.size}-bit program counter")
        self.value = address

    def reset(self):
        """
        Reset the program counter to zero, typically used at the start of program execution.
        """
        self.value = 0
    



