---
title: Sixteen wrong bytes
---

The code $\operatorname{RS}_{256}[255, 223]$ has minimum distance 33. Suppose that a codeword $c$ is sent, that $y$ arrives, and that $d(y, c) \le 16$. By @thm:chan-correct-detect no other codeword is so near to $y$.

There are $256^{223}$ codewords, too many to compare them all with $y$. We can also guess the 16 wrong positions, interpolate through the other 239 letters, and test if the degree is less than 223. There are $\binom{255}{16} \approx 9.45 \cdot 10^{24}$ guesses. A machine that tests $10^9$ of them per second needs about 300 million years.

::: definition def:bwd-bounded-distance (Bounded distance decoding)
Let $C$ be a code with minimum distance $d$, and let $t \ge 0$ with $2t + 1 \le d$. **Bounded distance decoding** with the radius $t$ maps a word $y$ to the codeword at distance at most $t$ from $y$ if there is one. Otherwise it reports a failure. The largest possible radius, $\lfloor (d - 1)/2 \rfloor$, is the **unique decoding radius** of $C$.
:::

::: lean def:bwd-bounded-distance
:::

Two codewords at distance at most $t$ from $y$ would have distance at most $2t < d$, so there is at most one. For a Reed-Solomon code $d = n - k + 1$. From now on $t = \lfloor (n - k)/2 \rfloor$ is its unique decoding radius, and $w = d(y, c)$ is the number of errors. We do not know $w$, but we assume $w \le t$ in the theorems.

Nearest codeword decoding (@def:chan-nearest) is different. It looks for a nearest codeword at any distance. Bounded distance decoding gives up when $y$ lies in no ball of radius $t$ around a codeword.

::: example ex:bwd-balls (How much the balls cover)
For $\operatorname{RS}_{16}[15, 11]$ we have $t = 2$. A ball of radius 2 has $1 + 15 \cdot 15 + \binom{15}{2} 15^2 = 23851$ words, and the balls around the codewords are disjoint. So they cover the part $16^{11} \cdot 23851 / 16^{15} \approx 0.364$ of all words. A decoder reports a failure for the other words. For $\operatorname{RS}_{256}[255, 223]$ the same quotient is about $2.6 \cdot 10^{-14}$. So a random word almost surely gives a failure, and the receiver learns that the word is bad.
:::

::: check chk:bwd-opening
1. Find $t$ for $\operatorname{RS}_{16}[15, 5]$ and for $\operatorname{RS}_{16}[15, 6]$.
2. What does the decoder do for $t = 0$?
3. For which binary code of Chapter 3 with $d = 3$ does bounded distance decoding with $t = 1$ never report a failure?
:::
