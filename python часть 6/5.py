board = [input() for _ in range(8)]

def count(color, dr):
    total = 0
    for r in range(8):
        for c in range(8):
            if board[r][c] != color:
                continue
            r1 = r + dr
            if 0 <= r1 < 8:
                if board[r1][c] == '.':
                    total += 1
                    r2 = r + 2 * dr
                    start = (r == 6 and color == 'w') or (r == 1 and color == 'b')
                    if start and board[r2][c] == '.':
                        total += 1
                for dc in (-1, 1):
                    if 0 <= c + dc < 8 and board[r1][c + dc] not in '. ' + color:
                        total += 1
    return total

print(count('w', -1), count('b', 1))
