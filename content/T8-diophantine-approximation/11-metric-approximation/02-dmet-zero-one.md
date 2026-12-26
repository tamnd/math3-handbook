---
title: Zero or one
---

To show that $W(\psi)$ has full measure it is enough to show that its measure is positive. This is a theorem of Gallagher from 1961 [@gallagher1961]. Its first tool says that a constant factor in $\psi$ does not matter.

::: lemma lem:dmet-cassels (Longer intervals) {lean="none: Mathlib has it only inside a more general lemma on blow-ups"}
Let $I_1, I_2, \dots$ be bounded intervals on the line with positive lengths that tend to $0$. Let $\delta > 0$, and let $U_k \subseteq I_k$ be measurable with $\operatorname{leb}(U_k) \geq \delta\operatorname{leb}(I_k)$. Then almost every number that lies in infinitely many $I_k$ lies in infinitely many $U_k$.
:::

::: proof
For $j \geq 1$ let $D_j$ be the set of the $x$ that lie in infinitely many $I_k$, but in no $U_k$ with $k \geq j$. A number that lies in infinitely many $I_k$ and in only finitely many $U_k$ is in some $D_j$. So we show $\operatorname{leb}(D_j) = 0$. Otherwise $D_j$ contains a point of density $x$ of $D_j$ (N6, @thm:ldiff-density). There are infinitely many $k \geq j$ with $x \in I_k$. Let $\ell_k = \operatorname{leb}(I_k)$. Then $I_k$ lies in the interval $[x - \ell_k, x + \ell_k]$, and the part of this interval outside $D_j$ has a measure of at most $\frac\delta2\ell_k$ if $k$ is large. But $U_k$ lies in this part, and its measure is at least $\delta\ell_k$. This is a contradiction.
:::

The second tool counts integers prime to $q$. We need it twice in this chapter.

::: lemma lem:dmet-count (Integers prime to $q$ in an interval) {lean="none: Mathlib has the count only for intervals of length q"}
Let $q \geq 1$, and let $I$ be an interval of length $L$. The number of the integers in $I$ that are prime to $q$ differs from $L\frac{\varphi(q)}q$ by at most $5q^{1/4}$. Moreover $\varphi(q) \geq \frac15q^{3/4}$.
:::

::: proof
Let $\omega$ be the number of the prime divisors of $q$. For each squarefree divisor $d$ of $q$ take $\pm1$ times the number of the multiples of $d$ in $I$, with the sign $+$ if $d$ has an even number of prime factors. The sum of these is the number of the integers in $I$ prime to $q$. The number of the multiples differs from $\frac Ld$ by at most $1$. The sum of the $\pm\frac Ld$ is $L\frac{\varphi(q)}q$ (T1, @prop:arf-phi-mobius). So the error is at most $2^\omega$. Finally
$$ \frac{4^\omega}{\sqrt q} \leq \prod_{p \mid q}\frac4{\sqrt p} \leq \prod_{p \leq 13}\frac4{\sqrt p} = 23.63\ldots < 25 , $$ {#eq:dmet-omega}
since the factor is less than $1$ for $p > 16$. So $2^\omega \leq 5q^{1/4}$. As $1 - \frac1p \geq \frac12$ for each prime $p$, also $\varphi(q) \geq q2^{-\omega} \geq \frac15q^{3/4}$.
:::

For an integer $b \geq 2$ and $c \in [0, 1)$ let $T$ be the map $x \mapsto bx + c$ on the circle. On an interval of length $b^{-k}$ the map $T^k$ is one to one, up to the ends, and it covers the circle once. It multiplies the measure of each measurable part by $b^k$. @fig:dmet-zero-one shows what this does to a set that nearly fills such an interval.

::: lemma lem:dmet-spread (A set that a map keeps) {lean="none: Mathlib has the ergodicity of the maps x -> bx + c, which implies this"}
Let $E$ be a measurable subset of the circle with $\operatorname{leb}(E) > 0$ and $T(E) \subseteq E$. Then $\operatorname{leb}(E) = 1$.
:::

::: proof
Let $x$ be a point of density of $E$, and let $\varepsilon > 0$. If $k$ is large, the interval $I$ with center $x$ and length $b^{-k}$ satisfies $\operatorname{leb}(E \cap I) \geq (1 - \varepsilon)b^{-k}$. Then $\operatorname{leb}(E) \geq \operatorname{leb}(T^k(E \cap I)) \geq 1 - \varepsilon$.
:::

::: figure fig:dmet-zero-one {fig=t8-dmet-zero-one width=0.9}
The map $x \mapsto 3x$ and an interval of length $3^{-2}$ that a set $E$ (dark) fills up to one small gap. Two steps of the map stretch the interval over the whole circle. The gap keeps its share.
:::

::: theorem thm:dmet-gallagher (Gallagher) {lean="none: Mathlib has it on the circle for radii that tend to 0, as AddCircle.addWellApproximable_ae_empty_or_univ; the tie is not made yet"}
For every $\psi \geq 0$ the measure of $W(\psi)$ is $0$ or $1$.
:::

This is **Gallagher's zero-one law**. For each prime $p$ we divide the fractions into three classes, by the power of $p$ in the denominator. On two classes a map that stretches by $p$ acts, and on the third a translation by $\frac1p$ acts.

::: proof
*When $\psi(q)/q$ does not tend to $0$.* Then there is $\varepsilon > 0$ with $\psi(q)/q \geq \varepsilon$ for infinitely many $q$. For such a $q$ and each $\xi$, the interval of length $\varepsilon q$ with center $q\xi$ contains at least $\varepsilon\varphi(q) - 5q^{1/4}$ integers prime to $q$. By @lem:dmet-count this is positive if $q$ is large, and an integer $a$ of this kind gives @eq:dmet-approximable. So $W(\psi) = [0, 1)$.

*Three classes.* Now let $\psi(q)/q \to 0$, and let $p$ be a prime. Let $W_0(\psi)$, $W_1(\psi)$ and $W_2(\psi)$ be the sets of the points $\xi$ of the circle that lie in $A_q$ for infinitely many $q$ with $p \nmid q$, with $p \mid q$ and $p^2 \nmid q$, and with $p^2 \mid q$. Their union is $W(\psi)$.

1. Let $p \nmid q$. If $\frac aq$ is reduced, so is $\frac{pa}q$. If $\xi$ has a distance less than $\psi(q)/q$ from $\frac aq$, then $p\xi$ has a distance less than $p\psi(q)/q$ from $\frac{pa}q$. So $x \mapsto px$ maps $W_0(\psi)$ into $W_0(p\psi)$.
2. Let $q = pq'$ with $p \nmid q'$. The map $x \mapsto px + \frac1p$ takes $\frac aq$ to $\frac{pa + q'}q$. This fraction is reduced: $p$ does not divide $q'$, and a prime divisor of $q'$ does not divide $pa$. So the map takes $W_1(\psi)$ into $W_1(p\psi)$.
3. Let $p^2 \mid q$. The map $x \mapsto x + \frac1p$ takes $\frac aq$ to $\frac{a + q/p}q$. Each prime divisor of $q$ divides $\frac qp$, so this fraction is reduced. The map takes $W_2(\psi)$ onto itself.

*The classes 0 and 1.* For $i = 0, 1$ let $W_i^*$ be the union of the sets $W_i(p^k\psi)$ for $k \geq 0$. By the first two steps the map of the class $i$ takes $W_i^*$ into itself, and by @lem:dmet-spread its measure is $0$ or $1$. For each $k$ the intervals for $p^k\psi$ have lengths that tend to $0$, and those for $\psi$ have the same centers and the part $p^{-k}$ of the length. So by @lem:dmet-cassels the sets $W_i(p^k\psi)$ and $W_i(\psi)$ differ by a set of measure $0$. Hence $\operatorname{leb}(W_i(\psi)) = \operatorname{leb}(W_i^*)$ is $0$ or $1$.

*The end.* If for some prime $p$ one of these two measures is $1$, then $\operatorname{leb}(W(\psi)) = 1$. Otherwise $W(\psi)$ differs from $W_2(\psi)$ by a set of measure $0$, for every prime $p$. Then $W(\psi)$ has the same measure in each interval of length $\frac1p$ as in its translate by $\frac1p$. The circle consists of $p$ such translates, so each interval of length $\frac1p$ contains exactly the part $\frac1p\operatorname{leb}(W(\psi))$. Suppose that $\operatorname{leb}(W(\psi)) > 0$, and let $\xi$ be a point of density. In the interval of length $\frac1p$ with center $\xi$ the share of $W(\psi)$ is $\operatorname{leb}(W(\psi))$ for every $p$, and it tends to $1$ for $p \to \infty$. So $\operatorname{leb}(W(\psi)) = 1$.
:::

The law does not say which of the two values occurs. It also holds if fractions need not be reduced. Cassels proved that case in 1950 [@cassels1950], and one map $x \mapsto px$ is enough for it.

::: check chk:dmet-zero-one
1. Where does the proof of @lem:dmet-cassels use that the lengths tend to $0$?
2. Take $p = 2$ and $\frac aq = \frac56$. Where does the map of its class send it?
3. Why does the map $x \mapsto px$ not work for the class $p \mid q$?
:::
