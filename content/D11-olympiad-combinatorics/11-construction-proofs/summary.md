---
title: Summary
---

- A problem that asks for a greatest or least value needs a bound and an example that reaches it. For $n$ peaceful rooks the largest empty square that always exists has side $\lfloor \sqrt{n - 1} \rfloor$ (@prop:cons-rooks). Blocks of columns give the bound, and the swap of the two digits of a row number in base $m$ gives the example.
- Induction builds an object from a smaller one. Reflection turns $G_d$ into $G_{d+1}$, a list of all binary words in which neighbours differ in one place (@prop:cons-gray). An Eulerian circuit of the de Bruijn graph $D_k$ gives a cyclic sequence of length $2^k$ that shows each word of length $k$ once (@lem:cons-directed-euler, @thm:cons-de-bruijn).
- A greedy rule takes the best piece at each step. For unit fractions it always ends with different denominators (@prop:cons-egyptian), for coins it can fail, and for graphs it gives an independent set with $n/(\Delta + 1)$ vertices (@ex:cons-independent).
- An algorithm is a proof that its output exists. Loops of moves on three and four boxes double the coins and build towers of 2s, and this reaches $2010^{2010^{2010}}$ coins in IMO 2010 (@lem:cons-double, @lem:cons-tower, @prop:cons-boxes). A change between two boxes forces the boxes of the cards around it, which leaves 12 placements in IMO 2000 (@lem:cons-change, @prop:cons-magician).
- In the hardest problems the example shows where the bound must be exact. One red circle per group of rows $2^t$ to $2^{t+1} - 1$ meets the bound $\lfloor \log_2 n \rfloor + 1$ from the sums of the rows in IMO 2023 (@lem:cons-ninja-sum, @prop:cons-japanese). In IMO 2018 Amy uses half of the sites, Ben answers within cycles of four sites, and both give 100 (@prop:cons-stones).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G_d$ | the binary reflected Gray code of length $d$ | @sec:cons-induction |
