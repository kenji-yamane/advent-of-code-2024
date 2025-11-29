import re

def combo(literal):
  if literal < 4:
    return literal
  registers = [a, b, c]
  return registers[literal - 4]

registers = [input().strip() for _ in range(3)]
a, b, c = map(int, re.findall(r"[-]?\d+", ''.join(registers)))

_ = input()
program = list(map(int, re.findall(r"\d+", input().strip())))

output = []
instruction = 0
while instruction < len(program):
  opcode = program[instruction]
  operand = program[instruction + 1]
  if opcode == 0:
    a //= 2**combo(operand)
  elif opcode == 1:
    b ^= operand
  elif opcode == 2:
    b = combo(operand)%8
  elif opcode == 3 and a != 0:
    instruction = operand
    continue
  elif opcode == 4:
    b ^= c
  elif opcode == 5:
    output.append(combo(operand)%8)
  elif opcode == 6:
    b = a//2**combo(operand)
  elif opcode == 7:
    c = a//2**combo(operand)
  instruction += 2
print(','.join([str(el) for el in output]))

