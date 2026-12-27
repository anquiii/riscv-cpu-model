from cpu import Cpu 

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

array_program = [
    0x040b3483,   # ld x9, 64(x22)
    0x015484b3,   # add x9, x9, x21
    0x069b3023,   # sd x9, 96(x22)
    0x060b3503,   # ld x10, 96(x22)
]

def test_add(): 
    cpu = Cpu() 
    cpu.regs[5] = 5 
    cpu.regs[6] = 7 
    cpu.execute(0x006283b3) # add x7, x5, x6 
    assert cpu.regs[7] == 12 

def test_sub(): 
    cpu = Cpu() 
    cpu.regs[5] = 5 
    cpu.regs[6] = 7 
    cpu.execute(0x405303b3) # sub x7, x6, x5 
    assert cpu.regs[7] == 2 

def test_and(): 
    cpu = Cpu() 
    cpu.regs[5] = 5 
    cpu.regs[6] = 7 
    cpu.execute(0x0062f3b3) # and x7, x5, x6 
    assert cpu.regs[7] == 5

def test_or(): 
    cpu = Cpu() 
    cpu.regs[5] = 5 
    cpu.regs[6] = 7 
    cpu.execute(0x0062e3b3	) # or x7, x5, x6 
    assert cpu.regs[7] == 7

def test_addi_negative(): 
    cpu = Cpu() 
    cpu.regs[7] = 12 
    cpu.execute(0xffe38e13)
    assert cpu.regs[28] == 10 


def test_loop_program(): 
    cpu = Cpu() 
    cpu.run(loop_program)
    assert cpu.regs[10] == 15 


def test_x0_stays_zero(): 
    cpu = Cpu()
    cpu.execute(0x00500013) 
    assert cpu.regs[0] == 0

def test_sd(): 
    cpu = Cpu() 
    cpu.regs[9] = 180 # value to save
    cpu.regs[22] = 1000 # address where array starts
    cpu.execute(0x069b3023) #sd x9, 96(x22) 
    assert cpu.mem[1096] == 180 # 1000 + 96

def test_ld(): 
    cpu = Cpu() 
    cpu.mem[1064] = 80 # value to load 
    cpu.regs[22] = 1000 # address where array starts
    cpu.execute(0x040b3483) #ld x9, 64(x22) 
    assert cpu.regs[9] == 80 # 1000 + 64



def test_array_program():
    cpu = Cpu()
    cpu.regs[21] = 100           # h
    cpu.regs[22] = 1000          # where the array starts
    cpu.mem[1064] = 80           # A[8] is at 1000 + 64
    cpu.run(array_program)
    assert cpu.regs[10] == 180   # 80 + 100, saved and loaded back
    






