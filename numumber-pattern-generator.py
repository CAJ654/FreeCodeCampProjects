def number_pattern(n):
    string = ''
    if not isinstance(n, int): return 'Argument must be an integer value.'
    if n <= 0: return 'Argument must be an integer greater than 0.'
    for i in range(n):
        if(i<n-1): string += f'{i+1} '
        else: string += f'{n}'
    return string

print(number_pattern(4))
print(number_pattern(12))
print(number_pattern('hi'))
print(number_pattern(0))
