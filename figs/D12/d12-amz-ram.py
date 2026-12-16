"""D12, Chapter 1, fig:amz-ram. The word RAM: a processor with registers and a memory of numbered words.

The processor holds a few registers and the program counter. The memory is a row of words with the addresses 0, 1,
2, ..., each of w bits. One step reads or writes one word, or does one operation on words in registers. The values
are an example: the memory holds an array of 5 items from address 100 on, and register r1 holds its start, so a[3] is
at address 100 + 2. The program checks that the address of a[i] in the drawing is 100 + i - 1.
"""

from mhb.figlib import FULL, figure, tint

BASE = 100
ITEMS = [7, 3, 9, 4, 6]
CELLS = [(98, "0"), (99, "12")] + [(BASE + i, str(v)) for i, v in enumerate(ITEMS)] + [(105, "0")]
for i in range(1, len(ITEMS) + 1):
    assert CELLS[2 + i - 1] == (BASE + i - 1, str(ITEMS[i - 1]))
REGS = [("r_1", "100"), ("r_2", "3"), ("r_3", "9")]

W, H = 1.1, 0.7      # the size of a word in the drawing
ALT = ("A box labelled processor at the top holds three registers, r1 = 100, r2 = 3 and r3 = 9, and the operations "
       "add, subtract, multiply, divide, compare and jump. Below it is a row of memory words with the addresses 98 to "
       "105 under them. The words at 100 to 104 hold the array a with the values 7, 3, 9, 4, 6. An arrow labelled "
       "read goes from the word at 102, which holds a[3] = 9, up to register r3. Each word has w bits.")


@figure("d12-amz-ram", size=(FULL, 2.4), alt=ALT, aspect="auto")
def ram(c):
    c.rounded_rect(1.2, 2.1, 8.6, 3.9, 0.12, color="ink", width=0.6, fill="white")
    c.text((1.4, 3.6), "processor", pos="right", color="accent")
    for j, (name, val) in enumerate(REGS):
        x = 1.5 + 1.4 * j
        c.polygon([(x, 2.35), (x + 1.1, 2.35), (x + 1.1, 2.95), (x, 2.95)], fill=tint("accent", 0.88), width=0.5)
        c.label((x + 0.55, 2.65), val, pos="center")
        c.label((x + 0.55, 2.95), name, pos="above", size="scriptsize")
    c.text((7.0, 3.0), "+  −  ×  ÷", pos="center")
    c.text((7.0, 2.55), "compare, jump", pos="center")
    for k, (addr, val) in enumerate(CELLS):
        x = k * W
        fill = tint("accent", 0.88) if BASE <= addr < BASE + len(ITEMS) else "white"
        c.polygon([(x, 0), (x + W, 0), (x + W, H), (x, H)], fill=fill, width=0.5)
        c.label((x + W / 2, H / 2), val, pos="center")
        c.text((x + W / 2, 0), str(addr), pos="below", size="scriptsize", color="muted")
    c.text((-0.1, H / 2), "memory", pos="left", color="accent")
    c.text((8 * W + 0.1, H / 2), "…", pos="right")
    c.brace((7 * W, -0.38), (2 * W, -0.38), r"a[1..5]", size="scriptsize")
    k = 4      # the word at address 102
    c.arrow((k * W + W / 2, H + 0.5), (1.5 + 2 * 1.4 + 0.55, 2.3), label="", width=0.6, color="ink")
    c.text((k * W + W / 2 + 0.15, 1.6), "read a[3]", pos="right", color="ink")
    c.brace((7 * W, H + 0.08), (8 * W, H + 0.08), r"w \text{ bits}", size="scriptsize")
