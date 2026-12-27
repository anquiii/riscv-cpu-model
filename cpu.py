def decode(word):
    opcode = word & 0b1111111
    rd     = (word >> 7) & 0b11111
    funct3 = (word >> 12) & 0b111
    rs1    = (word >> 15) & 0b11111
    rs2    = (word >> 20) & 0b11111
    funct7 = (word >> 25) & 0b1111111
    return opcode, rd, funct3, rs1, rs2, funct7

def sign_extend(value, bits):
    if value >> (bits-1) == 1: # if leftmost bit is 1 
        value = value - (1 << bits) # 1 << 12 is 4096
    return value 

class Cpu: 
    def __init__(self): 
        self.regs = [0] * 32
        self.mem = {}
        self.pc = 0
                
    def execute(self, word): 
        opcode, rd, funct3, rs1, rs2, funct7 = decode(word)
        next_pc = self.pc + 4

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
            else: 
                raise ValueError(f"unknown R-type instruction: {word:010x}")

        elif opcode == 0b0010011: # addi 
            if funct3 == 0b000: 
                imm = sign_extend ((word >> 20) & 0b111111111111, 12)
                self.regs[rd] = self.regs[rs1] + imm 
            else: 
                raise ValueError(f"uknown I-type instruction: {word: #010x}")

        
        elif opcode == 0b0000011: #load
            if funct3 == 0b011: #ld
                imm = sign_extend ((word >> 20) & 0b111111111111, 12)
                address = (self.regs[rs1]) + imm 
                self.regs[rd] = self.mem.get(address, 0)
            else: 
                raise ValueError(f"unknown load instruction: {word:#010x}")

        elif opcode == 0b0100011:        # store
            if funct3 == 0b011:          # sd
                imm = sign_extend((funct7 << 5)| rd,  12)
                address = (self.regs[rs1]) + imm
                self.mem[address] = self.regs[rs2] 
            else:
                raise ValueError(f"unknown store instruction: {word:#010x}")

        elif opcode == 0b1100011: #beq 
            if funct3 == 0b000: 
                bit12 = (word >> 31) & 0b1 
                bits10_5 = (word >> 25) & 0b111111
                bits4_1 = (word >> 8) & 0b1111
                bit11 = (word >> 7) & 0b1 
                imm = sign_extend((bit12 << 12) | (bit11 << 11) | (bits10_5 << 5) | (bits4_1 << 1), 13)
            
                if self.regs[rs1] == self.regs[rs2]:
                    next_pc = self.pc + imm 
            else: 
                raise ValueError(f"unkown branch instruction: {word:#010x}")

        else:
            raise ValueError(f"unknown opcode: {word: #010x}")
        
        self.pc = next_pc
        self.regs[0] = 0 


    def run(self, program): 
        while self.pc // 4 < len(program): 
            word = program[self.pc // 4]
            self.execute(word)

# Testing Region

loop_program = [
    0x00100293,   # addi x5, x0, 1
    0x00000313,   # addi x6, x0, 0
    0x00600393,   # addi x7, x0, 6
    0x00728863,   # loop: beq x5, x7, done
    0x00530333,   # add x6, x6, x5
    0x00128293,   # addi x5, x5, 1
    0xfe630ae3,   # beq x6, x6, loop
    0x00030513,   # done: addi x10, x6, 0
]

cpu = Cpu()
cpu.run(loop_program)
print(cpu.regs[10])


