---
title: The price
---

The bound of @thm:focl-cut-elimination is a tower of exponentials whose number of levels grows with the rank of the cuts. Is this only a weakness of the method? This section shows that each method must pay. We give a sequence of sequents with short derivations that use one cut, and we show that a derivation without cuts needs at least $2_k$ instances of one axiom, a number that is itself a tower.

## Steps of length two to the power x

The language has the constant $0$, a function symbol $S$, and a relation symbol $R$. Think of natural numbers, and read $R(y, x, z)$ as $z = y + 2^x$. Take two axioms:
$$ \begin{aligned} \mathrm{Hyp}_1 &= \forall y \, R(y, 0, Sy), \\ \mathrm{Hyp}_2 &= \forall y \, \forall x \, \forall z \, \forall w \, \bigl( R(y, x, z) \wedge R(z, x, w) \to R(y, Sx, w) \bigr). \end{aligned} $$
The first says $y + 2^0 = y + 1$. The second says that two steps of length $2^x$ make one step of length $2^{x+1}$. Let
$$ C_k = \exists z_k \dots \exists z_0 \, \bigl( R(0, 0, z_k) \wedge R(0, z_k, z_{k-1}) \wedge \dots \wedge R(0, z_1, z_0) \bigr). $$
With the reading above, $z_k = 2^0 = 1$, $z_{k-1} = 2^1$, and each number is $2$ to the power of the one before. So $z_0 = 2_k$, and $C_k$ says that the number $2_k$ exists. It follows from the two axioms. Let $G_k$ be the sequent $\neg \mathrm{Hyp}_1, \neg \mathrm{Hyp}_2, C_k$.

::: theorem thm:focl-lower-bound (Cut elimination needs towers) {lean="none: the calculus is not in Mathlib"}
Let $k$ be a natural number.

1. $G_k$ has a derivation of height at most $8k + 11$ with one cut.
2. In each derivation of $G_k$ without cuts, the steps for $\exists$ with the main formula $\neg \mathrm{Hyp}_1$ use at least $2_k$ different terms. So for $k \geq 1$ the height of such a derivation is greater than $2_{k-1}$.
:::

## Without cuts

We prove part 2 first, since its proof explains the axioms. By the theorem of Herbrand a derivation without cuts gives finitely many instances that are valid together. The instances of $\mathrm{Hyp}_1$ are single steps from $y$ to $y + 1$. To reach $2_k$ from $0$ we need all of them, for $y = 0, 1, \dots, 2_k - 1$.

::: proof {of=thm:focl-lower-bound}
*Part 2.* Let a derivation of $G_k$ without cuts be given. The formulas $\neg \mathrm{Hyp}_1$, $\neg \mathrm{Hyp}_2$ and $C_k$ are prenex and have only the quantifier $\exists$. By @lem:focl-instances the minor formulas without quantifiers in the steps for $\exists$ are valid together. They are instances of the matrices of the three formulas.

Let $T$ be the set of the terms $t$ for which $\neg R(t, 0, St)$ is among them. We build a structure with the natural numbers as universe, with the usual $0$ and with $n + 1$ as the value of $Sn$, and we give all variables the value $0$. Let $Y$ be the set of the values of the terms in $T$. Let $R(y, x, z)$ be true if
$$ z = y + 2^x \quad \text{and} \quad y, y + 1, \dots, z - 1 \in Y. $$
So a step from $y$ to $z$ is allowed only over points of $Y$. Now look at the three kinds of instances.

- $\neg R(t, 0, St)$ with $t$ in $T$ is false. If $t$ has the value $n$, then $n + 1 = n + 2^0$ and $n \in Y$.
- An instance $R(y, x, z) \wedge R(z, x, w) \wedge \neg R(y, Sx, w)$ of the matrix of $\neg \mathrm{Hyp}_2$ is false. If the first two parts are true, then $w = y + 2^x + 2^x = y + 2^{x+1}$, and all points from $y$ to $w - 1$ are in $Y$. So $R(y, Sx, w)$ is true.
- So an instance of the matrix of $C_k$ is true, with values $z_k, \dots, z_0$. Then $z_k = 2^0 = 1 = 2_0$, and $z_{i-1} = 2^{z_i}$ for $i = k, \dots, 1$. Hence $z_0 = 2_k$. The last part of the conjunction, which is $R(0, z_1, z_0)$ or for $k = 0$ the formula $R(0, 0, z_0)$, says that $0, 1, \dots, 2_k - 1$ are in $Y$.

So $Y$ has at least $2_k$ elements, and $T$ has at least as many. A derivation of height $h$ has fewer than $2^h$ steps for $\exists$. For $k \geq 1$ we get $2^{2_{k-1}} = 2_k < 2^h$, and $h > 2_{k-1}$.
:::

::: figure fig:focl-lower-bound {fig=f13-focl-lower-bound width=1.0}
The points that the instances of the first axiom must cover. An instance for $y$ covers the interval from $y$ to $y + 1$. The formula $C_k$ needs the whole interval from $0$ to $2_k$. For $k = 3$ there are 16 intervals; for $k = 4$ there would be 65536.
:::

## With one cut

How can one reach $2_k$ without making all the steps? The idea is to prove a general lemma: "from each point a step of length $2^x$ is possible". Then prove that the numbers $x$ with this property are closed under $S$, and that the new number $2^x$ has a property of the same kind. Each level of this needs a formula with more quantifiers:
$$ \begin{aligned} A_0(x) &= \forall y \, \exists z \, R(y, x, z), \\ A_{i+1}(x) &= \forall y \, \bigl( A_i(y) \to \exists z \, (A_i(z) \wedge R(y, x, z)) \bigr). \end{aligned} $$
So $A_{i+1}(x)$ says: from each point with the property $A_i$, a step of length $2^x$ leads to a point with the property $A_i$. A level adds 4 to the rank, so $\operatorname{rk}(A_i(x)) = 4i + 2$. The one cut will be on $A_k(0)$.

::: example ex:focl-short (The short derivation for k = 2)
We show $\exists z_2 \, \exists z_1 \, \exists z_0 \, (R(0, 0, z_2) \wedge R(0, z_2, z_1) \wedge R(0, z_1, z_0))$ from the lemma $A_2(0)$, if $A_1(0)$ and $A_0(0)$ are known too.

1. Use $A_2(0)$ for $y = 0$. Since $A_1(0)$ holds, there is $z_2$ with $A_1(z_2)$ and $R(0, 0, z_2)$.
2. Use $A_1(z_2)$ for $y = 0$. Since $A_0(0)$ holds, there is $z_1$ with $A_0(z_1)$ and $R(0, z_2, z_1)$.
3. Use $A_0(z_1)$ for $y = 0$. There is $z_0$ with $R(0, z_1, z_0)$.

No number is computed. The point $z_1$ comes with the property that the next step needs. In the calculus the whole derivation, with the proofs of $A_0(0)$, $A_1(0)$ and $A_2(0)$, has height 27 and 93 sequents. The derivation without cuts must use the instances $R(0, 0, S0)$, $R(S0, 0, SS0)$, $R(SS0, 0, SSS0)$ and $R(SSS0, 0, SSSS0)$ of the first axiom.
:::

::: proof {of=thm:focl-lower-bound}
*Part 1.* We build three kinds of derivations without cuts and count their heights. Then one cut joins them.

*Progress.* Let $p_i$ be the height of a derivation of $\neg \mathrm{Hyp}_2, \neg A_i(a), A_i(Sa)$ for a variable $a$. We claim that $p_i \leq 8i + 13$ is possible. The argument in words: let $b$ be a point, with $A_{i-1}(b)$ if $i > 0$. By $A_i(a)$ there is $c$ with $R(b, a, c)$, and then $d$ with $R(c, a, d)$, and for $i > 0$ with $A_{i-1}(c)$ and $A_{i-1}(d)$. By $\mathrm{Hyp}_2$ we have $R(b, Sa, d)$. Now count.

- The use of $\mathrm{Hyp}_2$ takes 6 steps, four for $\exists$ and two for $\wedge$.
- For $i = 0$ there are one step for $\exists$ with $d$, two steps for each of the two uses of $A_0(a)$, and one step for $\forall$ with $b$. So $p_0 = 6 + 1 + 4 + 1 = 12$.
- For $i > 0$ let $q = 2 \operatorname{rk}(A_{i-1}) = 8i - 4$. This is the height of $A_{i-1}(t), \neg A_{i-1}(t)$ by @lem:focl-identity. The target $\exists z \, (A_{i-1}(z) \wedge R(b, Sa, z))$ with $z = d$ costs height $\max(q, 6) + 2$. A use of $A_i(a)$ at a point turns a height $h$ into $\max(q, h + 3) + 2$: there are two steps for $\vee$ and one for $\forall$ above, then the steps for $\wedge$ and $\exists$. There are two uses. At the end, two steps for $\vee$ and one for $\forall$ follow. For $i = 1$ the heights are 8, 13, 18 and at last 21. For $i \geq 2$ they are $8i - 2$, $8i + 3$, $8i + 8$ and at last $8i + 11$.

*Zero.* Let $e_i$ be the height of a derivation of $\neg \mathrm{Hyp}_1, \neg \mathrm{Hyp}_2, A_i(0)$. For $i = 0$ the sequent $\neg \mathrm{Hyp}_1, R(b, 0, Sb)$ has height 1, and steps for $\exists$ and $\forall$ give $e_0 = 3$. For $i > 0$ let $b$ be a point with $A_{i-1}(b)$. Take $z = Sb$. Progress for $i - 1$ gives $A_{i-1}(Sb)$, and $\mathrm{Hyp}_1$ gives $R(b, 0, Sb)$. The steps for $\wedge$ and $\exists$, two for $\vee$ and one for $\forall$ follow. So $e_i = p_{i-1} + 5 \leq 8i + 10$, and $e_0 \leq 10$ too.

*Going down.* Let $d_i$ be the height of a derivation of $G_k$ together with $\neg A_i(x)$ and some literals $\neg R(0, z_{j+1}, z_j)$ that were found before, as in @ex:focl-short. For $i = 0$ we use $A_0(x)$ with two steps, and then $C_k$ with $k + 1$ steps for $\exists$ and $k$ for $\wedge$. So $d_0 = 2k + 3$. For $i > 0$ we use $A_i(x)$ at the point $0$. One branch needs $A_{i-1}(0)$, with height $e_{i-1}$. The other has a new variable $z$ with $\neg A_{i-1}(z)$, and goes on with height $d_{i-1}$. So
$$ d_i = \max(e_{i-1}, \, d_{i-1} + 3) + 2. $$
By induction $d_i \leq \max(8i + 4, \, 2k + 3 + 5i)$. For $i = k$ this gives $d_k \leq 8k + 4$.

*The cut.* A cut on $A_k(0)$ joins the derivation of height $e_k$ and the one of height $d_k$ for $x = 0$. The height is at most $\max(8k + 10, 8k + 4) + 1 = 8k + 11$.
:::

::: corollary cor:focl-no-fixed-tower (No fixed number of exponentials) {lean="none: the calculus is not in Mathlib"}
For no fixed $m$ does each sequent with a derivation of height $h$ have a derivation without cuts of height at most $2_m(h)$.
:::

::: proof
By part 1 of @thm:focl-lower-bound the derivation without cuts of $G_k$ would have height at most $2_m(8k + 11)$, and by part 2 more than $2_{k-1}$. Take the logarithm to the base 2 on both sides $m$ times. For $k > m$ we get $2_{k-1-m} < 8k + 11$. This is false for large $k$.
:::

## What the programs find

The program of @sec:focl-computing builds the short derivation, checks each step, and removes the cut.

| $k$ | Height with the cut | Sequents with the cut | $2_k$ | Instances of $\mathrm{Hyp}_1$ after the elimination | Height after | Sequents after |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 4 | 9 | 1 | 1 | 2 | 3 |
| 1 | 18 | 39 | 2 | 2 | 11 | 16 |
| 2 | 27 | 93 | 4 | 4 | 26 | 47 |
| 3 | 33 | 195 | 16 | 16 | 104 | 186 |
| 4 | 41 | 393 | 65536 | not run | not run | not run |

The elimination finds exactly the $2_k$ instances that the theorem asks for. For $k \leq 2$ the derivation without cuts is even smaller than the one with the cut. For $k = 3$ it is higher, and for $k = 4$ it must have a height above 16 and at least 65536 steps for $\exists$, while the derivation with the cut still has 393 sequents. So with a cut one can prove in a short text what no computer could write down without it for $k = 5$. The upper bound of @thm:focl-cut-elimination has more levels than the lower one: the cut formula has rank $4k + 2$, and the bound for it is a tower of $4k + 3$ exponentials.

::: check chk:focl-lower-bound
1. What do the numbers $z_2, z_1, z_0$ in $C_2$ have to be under the reading $z = y + 2^x$?
2. In the proof of part 2, why is $R(y, x, z)$ not true for all numbers with $z = y + 2^x$?
3. Which rank has the cut formula for $k = 3$? Which bound does @thm:focl-cut-elimination give for the height without cuts, and which height did the program find?
:::
