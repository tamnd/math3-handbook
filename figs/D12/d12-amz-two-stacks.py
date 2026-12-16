"""D12, Chapter 1, fig:amz-two-stacks. A queue made of two stacks, and the transfer of the in-stack.

The items 1, 2, 3, 4 were enqueued in this order. Enqueue pushes onto the in-stack. A dequeue that finds the out-stack
empty first pops each item of the in-stack and pushes it onto the out-stack, which reverses the order, and then pops
the out-stack. The three panels show the stacks before the dequeue, after the transfer, and after the pop, which
returns 1. The program runs the queue and checks the three states and the 4 + 4 + 1 = 9 steps of this dequeue.
"""

from mhb.figlib import FULL, figure, tint

inn, out, steps = [1, 2, 3, 4], [], 0
STATES = [(inn[:], out[:])]
while inn:
    out.append(inn.pop())
    steps += 2
STATES.append((inn[:], out[:]))
x = out.pop()
steps += 1
STATES.append((inn[:], out[:]))
assert x == 1 and steps == 9 and STATES[1] == ([], [4, 3, 2, 1]) and STATES[2] == ([], [4, 3, 2])

W, H = 0.8, 0.45
TITLES = ["before", "after the transfer", "after the pop"]
ALT = ("Three panels, each with two vertical stacks named in and out. In the first panel the in-stack holds 1, 2, 3, "
       "4 from the bottom up and the out-stack is empty. In the second panel, after the transfer, the in-stack is "
       "empty and the out-stack holds 4, 3, 2, 1 from the bottom up, so 1 is on top. In the third panel the pop has "
       "removed 1, and the out-stack holds 4, 3, 2.")


def stack(c, x0, items, name):
    c.polyline([(x0, 4 * H + 0.15), (x0, 0), (x0 + W, 0), (x0 + W, 4 * H + 0.15)], width=0.6)
    for k, v in enumerate(items):
        c.polygon([(x0 + 0.06, k * H + 0.03), (x0 + W - 0.06, k * H + 0.03), (x0 + W - 0.06, (k + 1) * H - 0.03),
                   (x0 + 0.06, (k + 1) * H - 0.03)], fill=tint("accent", 0.85), width=0.4)
        c.text((x0 + W / 2, (k + 0.5) * H), str(v), pos="center")
    c.text((x0 + W / 2, 0), name, pos="below", size="scriptsize", color="muted")


@figure("d12-amz-two-stacks", size=(FULL, 1.75), alt=ALT, aspect="auto")
def two_stacks(c):
    for p, (a, b) in enumerate(STATES):
        x0 = p * 3.6
        stack(c, x0, a, "in")
        stack(c, x0 + 1.3, b, "out")
        c.text((x0 + 1.05, 4 * H + 0.3), TITLES[p], pos="above", size="scriptsize", color="accent")
    for p in (0, 1):
        x0 = p * 3.6 + 2.35
        c.arrow((x0, 2 * H), (x0 + 1.0, 2 * H), width=0.6, color="ink")
    c.text((2.85, 2 * H), "transfer", pos="below", size="scriptsize")
    c.text((6.45, 2 * H), "pop 1", pos="below", size="scriptsize")
