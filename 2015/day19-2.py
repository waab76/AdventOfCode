from common import get_input_lines
import random
import re

def _parse(lines:list) -> tuple:
    rules = [tuple(line.split(' => ')) for line in lines if ' => ' in line]
    return rules, lines[-1]

def _greedy_steps(rules:list, molecule:str) -> int:
    # Work backwards: keep turning a rule's output back into its input.
    # If we get stuck, shuffle the rule order and start over.
    while True:
        current = molecule
        steps = 0
        order = rules[:]
        random.shuffle(order)
        progress = True
        while current != 'e' and progress:
            progress = False
            for source, result in order:
                if source == 'e':
                    # e can only be the very last step, from the whole molecule
                    if current == result:
                        current = 'e'
                        steps += 1
                        progress = True
                        break
                elif result in current:
                    steps += current.count(result)
                    current = current.replace(result, source)
                    progress = True
                    break
        if current == 'e':
            return steps

def _counting_steps(molecule:str) -> int:
    # Rn, Ar and Y never get replaced, so the step count is fixed by counting elements
    elements = re.findall(r'[A-Z][a-z]?', molecule)
    return len(elements) - elements.count('Rn') - elements.count('Ar') - 2 * elements.count('Y') - 1

def main():
    rules, molecule = _parse(get_input_lines('day19.txt'))

    print(f'Greedy search: {_greedy_steps(rules, molecule)} steps')
    print(f'Counting trick: {_counting_steps(molecule)} steps')

if __name__ == '__main__':
    main()
