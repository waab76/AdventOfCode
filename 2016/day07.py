from common import get_input_lines

def has_abba(txt:str) -> bool:
    for idx in range(len(txt) - 3):
        if txt[idx] != txt[idx + 1] and txt[idx] == txt[idx + 3] and txt[idx + 1] == txt[idx + 2]:
            return True
    return False

def supports_tls(ip:str)->bool:
    while '[' in ip:
        hs_start = ip.find('[')
        hs_end = ip.find(']')
        hs = ip[hs_start + 1:hs_end]
        if has_abba(hs):
            return False
        ip = ip[:hs_start] + '-' + ip[hs_end + 1:]
    return has_abba(ip)

def part1(ips:list[str]) -> int:
    count = 0
    for ip in ips:
        count += 1 if supports_tls(ip) else 0
    return count

def find_abas(txt:str)->list[str]:
    abas = []
    for idx in range(len(txt) - 2):
        if txt[idx] != txt[idx + 1] and txt[idx] == txt[idx + 2]:
            abas.append(txt[idx:idx + 3])
    return abas

def supports_ssl(ip:str)->bool:
    babs = []
    abas = []
    while '[' in ip:
        hs_start = ip.find('[')
        hs_end = ip.find(']')
        hs = ip[hs_start + 1:hs_end]
        babs.extend(find_abas(hs))
        ip = ip[:hs_start] + '-' + ip[hs_end + 1:]
    for ss in ip.split('-'):
        abas.extend(find_abas(ss))
    for aba in abas:
        for bab in babs:
            if aba[0] == bab[1] and aba[1] == bab[0]:
                return True
    return False

def part2(ips:list) -> int:
    count = 0
    for ip in ips:
        count += 1 if supports_ssl(ip) else 0
    return count

def main():
    ips = get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2016/day07.txt')

    print(f'Part 1: {part1(ips)}')
    print(f'Part 2: {part2(ips)}')

if __name__ == '__main__':
    main()