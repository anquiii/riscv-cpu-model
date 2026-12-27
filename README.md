# RISCV-CPU-Model
RISC-V CPU modeled using Python. 

## Supported instructions

| Instruction | Type | Example  | What it does |
|-------------|------|--------- |--------------|
| `add`  | R | `add x7, x5, x6` | x7 = x5 + x6 |
| `sub`  | R | `sub x7, x5, x6` | x7 = x5 - x6 |
| `and`  | R | `and x7, x5, x6` | x7 = x5 AND x6 |
| `or`   | R | `or x7, x5, x6`  | x7 = x5 OR x6 |
| `addi` | I | `addi x5, x5, 1` | x5 = x5 + 1  |
| `ld`   | I | `ld x9, 64(x22)` | x9 = mem[x22 + 64] |
| `sd`   | S | `sd x9, 96(x22)` |mem[x22 + 96] = x9 |
| `beq`  | B |`beq x5, x7, done`|if x5 = x7, jump to done|

## How it works 

- `decode`: cuts a 32-bit instruction into six fields: opcode, rd, funct3, rs1, rs2 and funct7
- `execute`: decodes the instruction, uses opcode, funct3 and funct7 to choose the operation, then moves the program counter forward 4 bytes, or to the branch target if a `beq` is taken
- `run`: runs a list of instructions, using the program counter to pick the next one

## Tests

The tests use pytest. Each one creates a new CPU, runs one instruction or a short program, and checks the resulting register or memory value.

| Test | What it runs | What it checks |
|------|--------------|----------------|
| `test_add` | `add x7, x5, x6` | 5 + 7 = 12 |
| `test_sub` | `sub x7, x6, x5` | 7 - 5 = 2 |
| `test_and` | `and x7, x5, x6` | 5 AND 7 = 5 |
| `test_or` | `or x7, x5, x6` | 5 OR 7 = 7 |
| `test_addi_negative` | `addi x28, x7, -2` | Negative immediates are sign-extended: 12 - 2 = 10 |
| `test_ld` | `ld x9, 64(x22)` | The value at address x22 + 64 is copied into x9 |
| `test_sd` | `sd x9, 96(x22)` | x9 is copied to memory at address x22 + 96 |
| `test_x0_stays_zero` | `addi x0, x0, 5` | x0 is still 0 after an instruction tries to write to it |
| `test_loop_program` | A loop that adds 1 to 5 using `beq` | x10 = 15 |
| `test_array_program` | `A[12] = h + A[8]` using `ld`, `add` and `sd` | x10 = 180 |

The expected results for the loop and array programs were checked in the [Ripes](https://ripes.dk/) simulator.

## How to run 
1. **Access virtual environment (venv) in wsl**

    ```python3 -m venv .venv```


    ```source .venv/bin/activate``` 

    *If pytest is not installed yet:*

    ```python -m pip install pytest``` 

2. **Run tests**

    *Shows PASS/FAIL:*

    ```python -m pytest``` 

    *Shows each case:* 
    ```python -m pytest -v``` 
