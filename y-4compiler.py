OPPCODES = {
    "LDA": 0x01,
    "LDB": 0x02,
    "StrAdr": 0x03,
    "Jump": 0x04,
    "IfJump": 0x05,
    "Halt": 0x06,
    "Add": 0x07,
    "Sub": 0x08,
    "NotA" : 0x09,
    "NotB" : 0x0A,
    "XOR" : 0x0B,
    "AND" : 0x0C,
    "OR" : 0x0D,
    "Out" : 0x0E,
    "LDN" : 0x0F,
}

clean_lines = []
raw_bytes = []
current_comand = []
current_instruction = ""
current_argument = ""
full_name = str(input("Please enter the name of your program: "))
name = full_name.split(".")[0]

with open(full_name, "r") as f:
    lines = f.readlines()

for line in lines:
    clean_lines.append(line.strip())

for i in range (len(clean_lines)):
    current_comand = clean_lines[i].split()

    current_instruction = OPPCODES.get(current_comand[0])
    current_argument = int(current_comand[1])

    raw_bytes.append(format(((current_instruction << 8) | current_argument), "012b"))

print (raw_bytes)

with open(f"{name}.bin", "w") as f:
    for command in raw_bytes:
        f.write(f"{command}\n")    