---
title: Summary
---

- Read a problem slowly and write down what is given, what is asked and what form the answer takes. The handshake puzzle (@prop:atk-handshake) yields to this reading: the bound on the answers forces the list $0, 1, \dots, 2n$, the extreme answers form a couple, and an induction removes that couple.
- Compute small cases, put them in a table and write down every observation. The table of the Josephus circle gives the guess $J(2^m + l) = 2l + 1$.
- A table is not a proof. The regions of a circle cut by the chords between $n$ points start $1, 2, 4, 8, 16$ and go on with $31$, not $32$. A condition such as "no three chords through one point" may be needed to make the answer a function of $n$ at all.
- A recursion found in the structure of the problem turns a guess into a proof. One trip round the Josephus circle halves it (@lem:atk-josephus-rec, @prop:atk-josephus). In the balance problem of IMO 2011 the heaviest weight on the balance decides (@lem:atk-heaviest), and the lightest weight can be added in $2n - 1$ ways, so $f(n) = 1 \cdot 3 \cdots (2n - 1)$ (@prop:atk-balance).
- Change the problem. Work backwards from the end, as in the game to 100. Count the complement, as for strings with two 1s in a row. Translate into a count, as for products of consecutive integers (@prop:atk-consecutive-product). Add or drop a condition to see what it does.
- A more general statement can be easier to prove. The bound $1 + \frac14 + \dots + \frac{1}{n^2} \le 2 - \frac{1}{n}$ goes through by induction where the bound 2 does not (@prop:atk-inverse-squares). Any $m$ chords with $c$ crossings and no three through one point cut the disc into $1 + m + c$ regions (@lem:atk-chords), and so $n$ points on a circle give $1 + \binom{n}{2} + \binom{n}{4}$ regions (@prop:atk-circle-regions).
- A written solution states the answer first, proves that the answer works, and proves that nothing else works (@prop:atk-equal-split). Each step has its reason on the page.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $J(n)$ | the survivor of the Josephus circle of $n$ people | @sec:atk-small-cases |
| $R(n)$ | the number of regions of a disc cut by the chords between $n$ points in general position on its circle | @sec:atk-small-cases |
