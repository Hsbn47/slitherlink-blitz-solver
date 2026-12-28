# main.py compiles each part between double blank lines on its own.
# Bit p: cell p is inside. Bit p + N: cell p is outside. Clues sit in both.
grid = text.split()[2:]
W = len(grid[0]) + 1
rows = ("x" * W + "x".join(grid))[::-1]
N = len(rows) + W + 2
both, zero, one, two, three = [
    int(rows.translate(str.maketrans(".0123x", digits)), 2) * (1 << N | 1)
    for digits in ("111110", "010000", "001000", "000100", "000010")]
cells = both >> N
odd = one | three


def corners(X, S, q):
    # No 2x2 checkerboard: a diagonal and one opposite corner fix the last.
    p = X & X >> W + 1
    return both & ((p & S >> 1) << W | (p & S >> W) << 1 | (q & S) << W + 1 | q & S >> W + 1)


def settle(X):
    # Known colours grown by the clue rules, then by the checkerboard rule.
    # Returns them, their swap S, and the cells with one and two known
    # neighbours of a colour. X & S is not empty when the colours clash.
    while True:
        S = X >> N | X << N & both
        u = X << W
        d = X >> W
        l = X << 1
        r = X >> 1
        a = u & d
        b = l & r
        c = u | d
        e = l | r
        some = c | e
        pair = a | b | c & e
        if X & S:
            break
        # Clues whose other neighbours must all take the other colour.
        most = a & e | b & c
        full = two & pair | odd & most | (one & S | three & X) & some | zero & S
        flip = full << W | full >> W | full << 1 | full >> 1
        flip = flip ^ flip & X | three & pair
        Y = X | both & (zero & some | one & pair | flip >> N | flip << N)
        if Y == X:
            Y |= corners(X, S, r & d)
            if Y == X:
                if two & most or odd & a & b:       # a clue out of reach
                    S = X
                break
        X = Y
    return X, S, some, pair


def connect(X, S, joined, proven):
    # Each colour must stay connected through its own and unknown cells.
    # Reaching the rim of what was lost since the last proof is enough.
    # joined: known cells linked to the seed of their colour. cut: unreachable.
    if not joined & cells:
        inside = X & cells
        joined |= inside & -inside
    room = both ^ both & S | X
    joined |= (joined << W | joined >> W | joined << 1 | joined >> 1) & X
    joined |= (X + joined ^ X) & X
    gone = proven ^ room
    rim = (gone | gone << W | gone >> W | gone << 1 | gone >> 1) & room
    F = joined
    cut = 0
    while F & rim != rim:
        H = (F | F << W | F >> W | F << 1 | F >> 1) & room
        H |= (room + H ^ room) & room
        if H == F:
            cut = room ^ F
            break
        F = H
    return joined, room ^ cut, cut


def search():
    # Rules first, then a guess; a clash takes back the latest guess.
    X = joined = ((1 << N - 1) - 1 ^ cells) << N    # the border is outside
    proven = 0          # cells last shown to be connected
    stack = []
    blamed = []         # cells whose guess failed, latest last
    while True:
        X, S, some, pair = settle(X)
        if X & S:
            X, cell, joined, proven = stack.pop()
            blamed.append(cell)
            continue
        if X & cells:
            joined, proven, cut = connect(X, S, joined, proven)
            if cut:
                X |= cut >> N | cut << N & both     # the other colour
                continue
        free = cells ^ cells & (X | S)
        if not free:
            return X & cells
        # Guess a cell that failed before, else one beside the most settled clue.
        for cell in reversed(blamed):
            if free & cell:
                break
        else:
            clue = (odd | two) & (pair | pair >> N | some & some >> N)
            cell = free & (clue << W | clue >> W | clue << 1 | clue >> 1) or free & (some | some >> N)
            cell &= -cell
        stack.append((X | cell << N, cell, joined, proven))
        X |= cell


X = search()
across, down = [
    f"{side | 1 << N:b}"[:0:-1].replace("0", ".").replace("1", mark)
    for side, mark in ((X ^ X >> W, "-"), (X ^ X << 1, "|"))]
lines = [across[:W - 1]]
for i in range(W, N - 2 * W, W):
    lines += down[i: i + W], across[i: i + W - 1]
answer = "\n".join(lines) + "\n"
