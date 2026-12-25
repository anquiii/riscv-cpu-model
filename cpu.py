def decode(word):
    opcode = word & 0b1111111
    rd     = (word >> 7) & 0b11111
    funct3 = (word >> 12) & 0b111
    rs1    = (word >> 15) & 0b11111
    rs2    = (word >> 20) & 0b11111
    funct7 = (word >> 25) & 0b1111111
    return opcode, rd, funct3, rs1, rs2, funct7

class Cpu: 
    def __init__(self): 
        self.regs = [0] * 32
    def execute(self, word): 
        opcode, rd, funct3, rs1, rs2, funct7 = decode(word)

        if opcode == 0b0110011: #R-type 
            a = self.regs[rs1] 
            b = self.regs[rs2] 

            if funct3 == 0b000 and funct7 == 0b0000000: #add
                result = a + b 
                self.regs[rd] = result 
            elif funct3 == 0b000 and funct7 == 0b0100000: #sub 
                result = a - b 
                self.regs[rd] = result
            elif funct3 == 0b111 and funct7 == 0b0000000: #and
                result = a & b 
                self.regs[rd] = result 
            elif funct3 == 0b110 and funct7 == 0b0000000: #or
                result = a  | b 
                self.regs[rd] = result 
        


# Testing Region

cpu = Cpu()
cpu.regs[5] = 5
cpu.regs[6] = 7
cpu.execute(0x006283b3)      # add x7, x5, x6
print(cpu.regs[7])

cpu.execute(0x405303b3)      # sub x7, x6, x5
print(cpu.regs[7])
cpu.execute(0x0062f3b3)      # and x7, x5, x6
print(cpu.regs[7])
cpu.execute(0x0062e3b3)      # or x7, x5, x6
print(cpu.regs[7])
        





