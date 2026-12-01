from hashlib import md5

def part1(id:str) -> str:
    password = []
    index = 0
    while len(password) < 8:
        digest = md5((id + str(index)).encode())
        if digest.hexdigest()[0:5] == '00000':
            password.append(digest.hexdigest()[5])
        index += 1
    return ''.join(password)

def part2(id:str) -> str:
    password = [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']
    index = 0
    while ' ' in password:
        digest = md5((id + str(index)).encode())
        if digest.hexdigest()[0:5] == '00000' and digest.hexdigest()[5] in '01234567':
            pos = int(digest.hexdigest()[5])
            if password[pos] == ' ':
                password[pos] = digest.hexdigest()[6]
        index += 1
    return ''.join(password)

def main():
    door_id = 'wtnhxymk'

    print(f'Part 1: {part1(door_id)}')
    print(f'Part 2: {part2(door_id)}')

if __name__ == '__main__':
    main()