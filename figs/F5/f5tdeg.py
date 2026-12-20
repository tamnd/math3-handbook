"""Shared code of the F5 Chapter 11 figures: Python mirrors of examples/F5/priority (simple.go and priority.go).
Each figure program asserts the numbers that it draws, and priority_test.go asserts the same numbers in Go."""
from f5kit import parse, run
from f5ahier import NEXT_IN, run_oracle

# The plain programs of PostList in simple.go.
ALL = []
LOOP_PLAIN = parse("1 dec(0, 1)")
HALTS_IF_EVEN = parse("""
1 dec(1, 4)
2 dec(1, 5)
3 dec(2, 1)
4 halt
5 dec(2, 5)
""")
UP_TO_THREE = parse("""
1 dec(1, 6)
2 dec(1, 6)
3 dec(1, 6)
4 dec(1, 6)
5 dec(2, 5)
6 halt
""")
HALTS_IF_ODD = parse("""
1 dec(1, 5)
2 dec(1, 4)
3 dec(2, 1)
4 halt
5 dec(2, 5)
""")
POST_LIST = [ALL, LOOP_PLAIN, HALTS_IF_EVEN, UP_TO_THREE, HALTS_IF_ODD]
POST_NAMES = ["All", "Loop", "HaltsIfEven", "UpToThree", "HaltsIfOdd"]

# The oracle programs of Opponents in priority.go.
WAIT = [("ask", 1, 3), ("dec", 2, 5), ("inc", 1), ("dec", 2, 1)]
ZERO = []
LOOP = [("dec", 2, 1)]
OPPONENTS = [WAIT, ZERO, NEXT_IN, LOOP]
NAMES = ["Wait", "Zero", "NextIn", "Loop"]


def in_w(prog, x, s):
    """x is in W_{e,s}: x < s and prog halts on x within s steps (InW)."""
    return x < s and run(prog, x, limit=s)[0]


def simple(progs, stages):
    """Post's construction (Simple): the picks (e, x, stage) in the order found."""
    picks, done = [], [False] * len(progs)
    for s in range(1, stages + 1):
        for e in range(min(len(progs), s)):
            if done[e]:
                continue
            for x in range(2 * e + 1, s):
                if in_w(progs[e], x, s):
                    picks.append((e, x, s))
                    done[e] = True
                    break
    return picks


def back_forth(f, g, steps):
    """Myhill's back and forth (BackForth): the matches (x, y, back, chain)."""
    h, inv, out = {}, {}, []

    def least(m):
        n = 0
        while n in m:
            n += 1
        return n
    for k in range(steps):
        if k % 2 == 0:
            x = least(h)
            y = f(x)
            chain = [y]
            while y in inv:
                y = f(inv[y])
                chain.append(y)
            h[x], inv[y] = y, x
            out.append((x, y, False, chain))
        else:
            y = least(inv)
            x = g(y)
            chain = [x]
            while x in h:
                x = g(h[x])
                chain.append(x)
            h[x], inv[y] = y, x
            out.append((x, y, True, chain))
    return out


def use(qs):
    """One more than the largest number asked, 0 when nothing is asked (Use)."""
    return max([x + 1 for x, _ in qs], default=0)


def _search(prog, l, regs, t, limit, ans):
    while True:
        if not 1 <= l <= len(prog) or prog[l - 1][0] == "halt":
            return regs[0], ans
        if t == limit:
            return None
        op, r, *k = prog[l - 1]
        if op == "ask":
            y = regs[r]
            if y in ans:
                l = l + 1 if ans[y] else k[0]
                continue
            for b in (0, 1):
                a = dict(ans)
                a[y] = b
                res = _search(prog, l + 1 if b else k[0], list(regs), t + 1, limit, a)
                if res:
                    return res
            return None
        if op == "inc":
            regs[r] += 1
            l += 1
        elif regs[r] > 0:
            regs[r] -= 1
            l += 1
        else:
            l = k[0]
        t += 1


def extend(prog, known, x, limit):
    """A shortest halting run of prog on x that agrees with the string known (Extend): (out, ext) or None."""
    m = max([i[1] for i in prog if i[0] != "halt"] + [1])
    for t in range(limit + 1):
        regs = [0] * (m + 1)
        regs[1] = x
        res = _search(prog, 1, regs, 0, t, dict(enumerate(known)))
        if res:
            out, ans = res
            ext = list(known) + [ans.get(i, 0) for i in range(len(known), max(list(ans) + [-1]) + 1)]
            return out, ext
    return None


def kleene_post(progs, limit=200):
    """The finite extensions (KleenePostSteps): the strings and the steps (req, x, out or None, len, sigma, tau)."""
    st, steps = [[], []], []
    for i in range(2 * len(progs)):
        own, other = i % 2, 1 - i % 2
        x = len(st[own])
        res = extend(progs[i // 2], st[other], x, limit)
        bit, out = 0, None
        if res:
            out, st[other] = res
            bit = 1 if out == 0 else 0
        st[own] = st[own] + [bit]
        steps.append((i, x, out, len(st[other]), list(st[0]), list(st[1])))
    return st, steps


def friedberg_muchnik(progs, stages):
    """The finite-injury construction (FriedbergMuchnik): A, B, the events (stage, req, x, use, injured), the
    witnesses of each requirement, the numbers of actions and injuries, and the spans [got, lost] of the
    witnesses (lost is None for a witness held to the end)."""
    n = 2 * len(progs)
    sets = [set(), set()]
    wit, acted = [0] * n, [False] * n
    witnesses, acts, inj = [[] for _ in range(n)], [0] * n, [0] * n
    events, fresh = [], 0
    spans = [[] for _ in range(n)]
    for s in range(1, stages + 1):
        for i in range(min(s, n)):
            if wit[i] == 0:
                fresh += 1
                wit[i] = fresh
                witnesses[i].append(fresh)
                spans[i].append([s, None])
        for i in range(min(s, n)):
            if acted[i]:
                continue
            own, oracle = sets[i % 2], sets[1 - i % 2]
            h, _, out, qs = run_oracle(progs[i // 2], lambda y: y in oracle, wit[i], limit=s)
            if not h or out != 0:
                continue
            own.add(wit[i])
            acted[i] = True
            acts[i] += 1
            u = use(qs)
            fresh = max(fresh, u)
            injured = []
            for j in range(i + 1, n):
                if acted[j]:
                    injured.append(j)
                    inj[j] += 1
                if wit[j]:
                    spans[j][-1][1] = s
                wit[j], acted[j] = 0, False
            events.append((s, i, wit[i], u, injured))
            break
    return sorted(sets[0]), sorted(sets[1]), events, witnesses, acts, inj, spans
