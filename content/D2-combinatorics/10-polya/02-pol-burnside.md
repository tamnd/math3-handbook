---
title: Burnside's lemma
---

D1 counted the necklaces by a count of the pairs (turn, fixed word), and Chapter 7 did the same for the cycle construction. The count works for any group. This section proves it, and counts necklaces and bracelets with any number of colours.

## The lemma

For $g \in G$, let $\operatorname{fix}(g)$ be the number of points $y \in Y$ with $g \cdot y = y$.

::: theorem thm:pol-burnside (Burnside's lemma)
Let a permutation group $G$ act on a finite set $Y$. Then the number of orbits is
$$ \frac{1}{\lvert G \rvert} \sum_{g \in G} \operatorname{fix}(g) . $$ {#eq:pol-burnside}
:::

::: proof
Count the pairs $(g, y)$ with $g \in G$, $y \in Y$ and $g \cdot y = y$. For a fixed $g$ there are $\operatorname{fix}(g)$ of them, so the number of pairs is $\sum_g \operatorname{fix}(g)$. For a fixed $y$ there are $\lvert G_y \rvert$ of them. By @thm:pol-orbit-stabilizer, $\lvert G_y \rvert = \lvert G \rvert / \lvert G \cdot y \rvert$. Sum over the points $y$ of one orbit $O$: each term is $\lvert G \rvert / \lvert O \rvert$, and there are $\lvert O \rvert$ terms, so the orbit gives $\lvert G \rvert$. Hence the number of pairs is $\lvert G \rvert$ times the number of orbits.
:::

::: lean thm:pol-burnside
:::

In the words of the lemma, the number of orbits is the mean number of fixed points of an element of $G$. For the necklaces of @fig:pol-necklace-orbits, the turn $e$ fixes all 16 words, $\rho^2$ fixes the 4 words $0000$, $0101$, $1010$ and $1111$, and $\rho$ and $\rho^3$ each fix $0000$ and $1111$. The mean is $(16 + 2 + 4 + 2)/4 = 6$.

For colourings, the fixed points are easy to count.

::: lemma lem:pol-fixed-colourings (Colourings fixed by a permutation)
Let $g$ be a permutation of $X$ with $c(g)$ cycles, and let $K$ be a set of $k$ colours. A colouring $f : X \to K$ satisfies $g \cdot f = f$ exactly when $f$ is constant on each cycle of $g$. So $k^{c(g)}$ colourings are fixed by $g$.
:::

::: proof
By @eq:pol-colouring-action, $g \cdot f = f$ means $f \circ g^{-1} = f$, which is the same as $f \circ g = f$. So $f(g(x)) = f(x)$ for each $x$, and $f$ takes the same value on $x, g(x), g^2(x), \dots$, the cycle of $x$. Conversely, a colouring that is constant on the cycles satisfies $f(g(x)) = f(x)$. A colouring constant on the cycles is a choice of one colour for each of the $c(g)$ cycles.
:::

::: lean lem:pol-fixed-colourings
:::

So the number of colourings of $X$ with $k$ colours up to $G$ is
$$ \frac{1}{\lvert G \rvert} \sum_{g \in G} k^{c(g)} . $$ {#eq:pol-colour-count}
For the cube, a rotation by $90$ degrees about the vertical axis has the cycles $\{\text{top}\}$, $\{\text{bottom}\}$ and the 4 side faces, so it fixes $2^3 = 8$ of the 64 colourings with two colours. @sec:pol-cycle-index finds the cycles of all 24 rotations, and the mean is 10.

## Necklaces

::: definition def:pol-necklace (Necklace)
A **necklace** with $n$ beads in $k$ colours is an orbit of the colourings of the places $\{0, 1, \dots, n - 1\}$ with $k$ colours under the cyclic group $C_n$.
:::

::: lean def:pol-necklace
:::

A colouring of the places is a word of length $n$, so a necklace is a word up to turns, as in D1 and Chapter 7. The turn $\rho^r$ sends $i$ to $i + r$, so its cycle through $i$ is the set $i + \{0, r, 2r, \dots\}$ modulo $n$. @fig:pol-fixed-points draws these cycles for $n = 6$.

::: figure fig:pol-fixed-points {fig=d2-pol-fixed-points width=1.0}
The 6 turns of the places of a necklace with 6 beads. In each hexagon the arrows join $i$ to $i + r$, and each cycle of $\rho^r$ has its own colour. Below each hexagon are the number $\gcd(r, 6)$ of cycles and the number $2^{\gcd(r, 6)}$ of binary words that $\rho^r$ fixes. The mean of $64, 2, 4, 8, 4, 2$ is $84/6 = 14$.
:::

::: theorem thm:pol-necklaces (Counting necklaces) {lean="none: needs the count `k^gcd(r,n)` of colourings fixed by a rotation, which needs the cycles of rotations of `ZMod n`"}
The number of necklaces with $n$ beads in $k$ colours is
$$ N_k(n) = \frac{1}{n} \sum_{d \mid n} \varphi(d) \, k^{n/d} . $$ {#eq:pol-necklaces}
:::

::: proof
Let $0 \le r < n$ and $g = \gcd(r, n)$, with $\gcd(0, n) = n$. The multiples of $r$ modulo $n$ are the multiples of $g$, since $g$ is a combination $a r + b n$ of $r$ and $n$. So the cycle of $\rho^r$ through $i$ is $i + \{0, g, 2g, \dots\}$, with $n/g$ places, and $\rho^r$ has $g$ cycles. By @lem:pol-fixed-colourings it fixes $k^g$ words.

The $r$ with $\gcd(r, n) = n/d$ are $r = (n/d) j$ with $0 \le j < d$ and $\gcd(j, d) = 1$, and there are $\varphi(d)$ of them. Group the terms of @eq:pol-burnside by $d$.
:::

For $n = 6$ and $k = 2$ the formula gives $(2^6 + 2^3 + 2 \cdot 2^2 + 2 \cdot 2)/6 = 14$, as in @fig:pol-fixed-points and @eq:smb-necklaces. The necklaces with $n$ beads relate to the primitive necklaces of Chapter 9. Each necklace is the orbit of a word $u^{n/d}$ with $u$ primitive of length $d \mid n$, by @lem:mob-primitive. So $N_k(n) = \sum_{d \mid n} M_k(d)$, with $M_k$ the count of @eq:mob-lyndon.

The formula has a number-theoretic corollary.

::: corollary cor:pol-fermat (Fermat's little theorem)
Let $p$ be a prime and $k \ge 1$. Then $N_k(p) = (k^p - k)/p + k$, and $p$ divides $k^p - k$.
:::

::: proof
The divisors of $p$ are $1$ and $p$, and $\varphi(p) = p - 1$. So $p \, N_k(p) = k^p + (p - 1) k$, which gives the formula. Since $N_k(p)$ is an integer, $p$ divides $k^p - k$.
:::

::: lean cor:pol-fermat
:::

The proof also counts the necklaces. The $k$ constant words are fixed by every turn. For each other word, the size of its orbit divides $p$ by @thm:pol-orbit-stabilizer, and it is not 1. So the other $k^p - k$ words fall into orbits of $p$. This proof of [[fermat-little-theorem|Fermat's little theorem]] by necklaces was published by S. W. Golomb in 1956.

## Bracelets

A necklace of beads on a string can also be turned over. The turned necklace reads the word backwards.

::: definition def:pol-bracelet (Bracelet)
A **bracelet** with $n$ beads in $k$ colours is an orbit of the colourings of the places $\{0, 1, \dots, n - 1\}$ with $k$ colours under the dihedral group $D_n$.
:::

::: lean def:pol-bracelet
:::

Each bracelet is one necklace or the union of two necklaces that are mirror images. @fig:pol-bracelets shows the smallest binary example, which has 6 beads.

::: figure fig:pol-bracelets {fig=d2-pol-bracelets width=0.85}
The words $001011$ and $001101$ are in different necklaces: no turn takes one to the other. A reflection does, so they are one bracelet. The right circle is the mirror image of the left one in the dashed line, and each word is read clockwise from the bead with the coloured mark.
:::

::: theorem thm:pol-bracelets (Counting bracelets) {lean="none: rests on necklaces and the reflections"}
The number of bracelets with $n$ beads in $k$ colours is
$$ \frac{1}{2} N_k(n) + \begin{cases} \tfrac{1}{2} k^{(n+1)/2} & n \text{ odd} , \\ \tfrac{1}{4} \bigl( k^{n/2} + k^{n/2 + 1} \bigr) & n \text{ even} . \end{cases} $$ {#eq:pol-bracelets}
:::

::: proof
The $n$ turns of $D_n$ give $n N_k(n)$ fixed words in the sum @eq:pol-burnside, by the proof of @thm:pol-necklaces. Divided by $\lvert D_n \rvert = 2n$, this is $N_k(n)/2$.

The reflection $\tau_r$ sends $i$ to $r - i$, and $\tau_r^2 = e$. So each cycle of $\tau_r$ has 1 or 2 places, and $i$ is a fixed place when $2i \equiv r \pmod{n}$. For $n$ odd this congruence has one solution, so $\tau_r$ has $1 + (n - 1)/2 = (n + 1)/2$ cycles. For $n$ even it has 2 solutions when $r$ is even and none when $r$ is odd. So $n/2$ of the reflections have $2 + (n - 2)/2 = n/2 + 1$ cycles, and the other $n/2$ have $n/2$ cycles. Apply @lem:pol-fixed-colourings and divide by $2n$.
:::

For $n = 6$ and $k = 2$ there are $7 + (8 + 16)/4 = 13$ bracelets. The 14 necklaces lose one, the pair of @fig:pol-bracelets. For $n \le 5$ and two colours, each necklace is its own mirror image, and the bracelets are the necklaces.

::: check chk:pol-burnside
1. Count the necklaces with 4 beads in 3 colours.
2. Count the bracelets with 5 beads in 2 colours, and compare with the necklaces.
3. A turn of a necklace of 12 beads by 8 places has how many cycles, and how many words in 2 colours does it fix?
:::
