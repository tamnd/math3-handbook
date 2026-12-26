---
title: "Toda's theorem"
---

In @sec:shrp-parity a set of the hierarchy became a question about parity with random coins. The coins disappear if we count the good coin words. S. Toda found a way to do this with one count [@toda1991].

::: theorem thm:shrp-toda (Toda) {lean="none: Mathlib has no polynomial hierarchy and no class of counting functions"}
$\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}}$. For each $A \in \mathrm{PH}$ there is a function $G \in \mathrm{\#P}$ such that a deterministic machine in polynomial time decides if $x \in A$ with the one question $G(x)$.
:::

This is [[toda-theorem|**Toda's theorem**]]. The proof has four steps.

1. By @thm:shrp-ph-parity there is an $f \in \mathrm{\#P}$ such that $f(\langle x, w \rangle)$ is odd for most coin words $w$ if $x \in A$, and for few $w$ if $x \notin A$.
2. We want to know the number $N$ of the words $w$ with an odd value. The sum of all values does not show it, because we know each value only modulo $2$.
3. A polynomial changes the values. Odd values become $-1$ modulo a high power of $2$, and even values become $0$ modulo the same power.
4. Now the sum of the new values is $-N$ modulo this power, and we can read $N$ from it.

## A polynomial that keeps two residues

::: lemma lem:shrp-toda-polynomial (Toda's polynomial) {lean="none: two divisibility rules for one polynomial, with a proof of two lines"}
Let $g(t) = 4 t^3 + 3 t^4$, and let $m \geq 1$ and $t$ be integers.

1. If $t \equiv 0 \pmod m$, then $g(t) \equiv 0 \pmod{m^2}$.
2. If $t \equiv -1 \pmod m$, then $g(t) \equiv -1 \pmod{m^2}$.
:::

::: proof
Part 1 holds since $t^2$ divides $g(t)$. Part 2 follows from
$$ g(t) + 1 = 3 t^4 + 4 t^3 + 1 = (t + 1)^2 (3 t^2 - 2 t + 1) , $$
since $m^2$ divides $(t+1)^2$.
:::

Why this polynomial? It has a double root at $0$, and $g + 1$ has a double root at $-1$. Its coefficients are not negative, so it is a rule for certificates.

Each step squares the modulus. We write $g^{(i)}$ for $g$ applied $i$ times, with $g^{(0)}(t) = t$. For odd $t$ we have $t \equiv -1 \pmod 2$, and so
$$ g^{(i)}(t) \equiv \begin{cases} -1 & \text{for odd } t , \\ 0 & \text{for even } t , \end{cases} \pmod{2^{2^i}} . $$ {#eq:shrp-toda}

::: example ex:shrp-toda-residues (From 4 to 16 and 256)
The number $3$ is $-1$ modulo $4$, and $g(3) = 108 + 243 = 351 = 21 \cdot 16 + 15$ is $-1$ modulo $16$. The number $15$ is $-1$ modulo $16$, and $g(15) = 13{,}500 + 151{,}875 = 165{,}375 = 645 \cdot 256 + 255$ is $-1$ modulo $256$. For the residue $0$ we have $g(4) = 1024 = 4 \cdot 256$.
:::

::: lemma lem:shrp-iterate (The iterated function is a count) {lean="none: Mathlib has no class of counting functions"}
Let $f \in \mathrm{\#P}$, and let $i(x)$ be a number that a machine computes from $x$ in polynomial time, with $4^{i(x)} \leq p(|x|)$ for a polynomial $p$. Then $x \mapsto g^{(i(x))}(f(x))$ is in $\mathrm{\#P}$.
:::

::: proof
Think of $g(t) = t^3 + t^3 + t^3 + t^3 + t^4 + t^4 + t^4$. If $t$ is the number of certificates of some kind, then $g(t)$ is the number of the following objects: a number from $1$ to $7$, which names a term, together with a list of three or four certificates, as the term demands. For $g^{(i)}(f(x))$ we get a tree. It has at most $4^i$ leaves, and each leaf is a certificate for $f(x)$. The tree has polynomial size, and a machine checks each of its parts.
:::

The number $i$ must stay small, since the size of the tree is exponential in $i$. The modulus $2^{2^i}$ grows much faster, and this is why the proof works.

## The proof

::: proof {of=thm:shrp-toda}
Let $A \in \mathrm{PH}$. By @thm:shrp-ph-parity with the constant polynomial $2$ there are $B \in \mathrm{\oplus P}$ and a polynomial $r$ such that $x \in A$ and $\langle x, w \rangle \in B$ disagree for at most a quarter of the words $w$ of length $r = r(|x|)$. Let $f \in \mathrm{\#P}$ belong to $B$, and let $N$ be the number of the $w \in \{0, 1\}^r$ for which $f(\langle x, w \rangle)$ is odd. Then
$$ N \geq \tfrac34 \cdot 2^r \text{ if } x \in A , \qquad N \leq \tfrac14 \cdot 2^r \text{ if } x \notin A . $$

Let $i = \lceil \log (r + 1) \rceil$ and $K = 2^i$. So $r + 1 \leq K < 2 (r + 1)$. Put
$$ G(x) = \sum_{w \in \{0, 1\}^r} g^{(i)} \left( f(\langle x, w \rangle) \right) . $$
Since $4^i = K^2 < 4 (r+1)^2$, @lem:shrp-iterate and @lem:shrp-closure give $G \in \mathrm{\#P}$. By @eq:shrp-toda each term is $-1$ or $0$ modulo $2^K$, and it is $-1$ for exactly $N$ words. So
$$ G(x) \equiv -N \pmod{2^K} , \qquad 0 \leq N \leq 2^r < 2^K . $$ {#eq:shrp-toda-sum}

The machine computes $r$ and $K$, asks for $G(x)$, and takes the last $K$ binary digits of the answer. They give the remainder of $-G(x)$ modulo $2^K$, and this is $N$. It accepts if $N > 2^{r-1}$.
:::

The exponent $K$ must be larger than the number $r$ of coins. For $K = r$ the counts $N = 0$ and $N = 2^r$ have the same residue.

@fig:shrp-toda shows the proof for three coins. Here $i = 2$ and $K = 4$, and two steps lead from the modulus $2$ to $4$ and to $16 > 2^3$.

::: figure fig:shrp-toda {fig=d14-shrp-toda width=1}
Eight coin words with the counts $5, 3, 4, 7, 1, 9, 2, 3$. Each step applies the polynomial $g$ and squares the modulus. The six odd counts become $15 = -1$ modulo $16$. The sum of the last row is $90 = 5 \cdot 16 + 10$, and $10 = 16 - 6$ shows that $N = 6$.
:::

## What the theorem says

A set in $\mathrm{PP}$ knows if a count is more than half. With a binary search such a set finds the whole count (@exr:shrp-pp-oracle), and thus $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{PP}}$. By @thm:shrp-zero-one a machine that has an oracle for the permanent of matrices with entries $0$ and $1$ decides each set in $\mathrm{PH}$ in polynomial time.

::: corollary cor:shrp-above (Exact counting and the levels) {lean="none: Mathlib has no polynomial hierarchy"}
If $\mathrm{P}^{\mathrm{\#P}} \subseteq \mathrm{PH}$, then $\mathrm{PH} = \Sigma_k^p$ for some $k$.
:::

::: proof
Let $D$ be the set of all $\langle \varphi, 1^i \rangle$ such that the binary digit number $i$ of $\mathrm{\#SAT}(\varphi)$ is $1$. It is in $\mathrm{P}^{\mathrm{\#P}}$, so by the hypothesis it is in some $\Sigma_j^p$. A machine with the oracle $D$ finds all digits of $\mathrm{\#SAT}(\varphi)$. By @thm:shrp-sharp-sat it answers all questions to functions in $\mathrm{\#P}$. Therefore
$$ \mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}} \subseteq \mathrm{P}^D \subseteq \Delta_{j+1}^p \subseteq \Sigma_{j+1}^p . $$
Take $k = j + 1$.
:::

If the hierarchy has infinitely many levels, then a machine with exact counts decides sets that lie outside all of them. The next section shows that approximate counts are different.

::: check chk:shrp-toda
1. A set $A$ has $r = 7$ coins in the proof. Which $i$ and $K$ does the proof take, and what is the modulus?
2. Three coin words of four have an odd count. The last row in the sense of @fig:shrp-toda has the modulus $16$. What is the residue of $G(x)$?
3. Why does the proof not use $h(t) = t^2$ in the place of $g$? What happens to the residues $0$ and $-1$?
:::
