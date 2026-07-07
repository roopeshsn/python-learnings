with open('vlans.txt', 'r') as file:
    content = file.read()
    print(content)

with open('vlans.txt', 'r') as file:
    lines = file.readlines()
    print(lines)


with open('vlans.txt', 'r') as file:
    for line in file:
        print(line.strip())