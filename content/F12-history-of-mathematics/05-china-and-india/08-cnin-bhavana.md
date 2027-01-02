---
title: Brahmagupta's composition and the cyclic method
---

Chapter XVIII of Brahmagupta has a section on the "square affected by coefficient" [@colebrooke1817, p. 363]. It asks for integers $x, y \ge 1$ with $x^2 - Ny^2 = 1$, for a non-square $N \ge 2$. In Colebrooke, $y$ is the "least" root, $x$ the "greatest" root and the right side the "additive". A triple $(x, y, k)$ is a solution of $x^2 - Ny^2 = k$ in integers.

## Composition

Stanzas 65 and 66 combine two triples (p. 363). "The multiplier" is $N$, and the "first" and "last" roots are $y$ and $x$:

> The product of the first [pair], taken into the multiplier, with the product of the last [pair] added, is a "last" root. The sum of the products of oblique multiplication is a "first" root.

The new additive is the product of the two additives. We call the new triple the **bhavana** of the two. Colebrooke renders this Sanskrit word as "composition", in a note to Bhaskara's *Bijaganita* that he takes from the commentator Krishna (p. 171).

::: proposition prop:cnin-bhavana (Composition) {lean="none: an identity of polynomials, checked by expanding both sides"}
For all numbers $x_1, y_1, x_2, y_2$ and $N$,
$$ (x_1^2 - Ny_1^2)(x_2^2 - Ny_2^2) = (x_1x_2 + Ny_1y_2)^2 - N(x_1y_2 + x_2y_1)^2. $$ {#eq:cnin-bhavana}
:::

::: proof
Expand the right side. The two terms $\pm 2Nx_1x_2y_1y_2$ cancel, and the four other terms are those of the expanded left side.
:::

The roots, "divided by the [original] additive", then answer "for additive unity" (p. 363). The bhavana of $(x, y, k)$ with itself is $(x^2 + Ny^2, 2xy, k^2)$, and we divide by $|k|$. The results need not be integers, but for small $k$ they are.

::: proposition prop:cnin-brahmagupta-lemmas (Brahmagupta's lemmas) {lean="none: one use of the composition identity and a parity argument"}
Let $(x, y, k)$ be a triple with $x, y \ge 1$ and $k \in \{-1, 2, -2\}$. Then $X = (x^2 + Ny^2)/|k|$ and $Y = 2xy/|k|$ are positive integers with $X^2 - NY^2 = 1$.
:::

::: proof
By @prop:cnin-bhavana, $(x^2 + Ny^2)^2 - N(2xy)^2 = k^2$. Divide by $k^2$ to get $X^2 - NY^2 = 1$. If $k = -1$, then $X$ and $Y$ are integers. If $|k| = 2$, then $Y = xy$, and $x^2 + Ny^2 = 2Ny^2 + k$ is even, so $X$ is an integer.
:::

Page 365 gives a rule for $k = 4$, and @exr:cnin-four treats $k = \pm 4$.

::: example ex:cnin-ninety-two (Brahmagupta's examples)
The question on p. 364 asks for this for $N = 92$ and $N = 83$, and promises that the solver "within a year [is] a mathematician". For 92, the worked solution after the question starts from $10^2 - 92 \cdot 1^2 = 8$. The bhavana with itself gives $(192, 20, 64)$. Division by 8 gives $(24, 5/2, 1)$, with a fraction. The bhavana of this triple with itself gives $(1151, 120, 1)$. For 83, it starts from $9^2 - 83 \cdot 1^2 = -2$, and @prop:cnin-brahmagupta-lemmas gives $(82, 9)$ (p. 364).
:::

@fig:cnin-pell shows the path for 92. Each triple is a point near the line of its $k$, and division by 8 keeps the ratio $x/y$.

::: figure fig:cnin-pell {fig=f12-cnin-pell width=0.8}
The triples of Brahmagupta's example for $N = 92$. A triple is drawn at $\log_{10} y$ across and $\log_{10}|x/y - \sqrt{92}|$ up. The slanted lines are $|k|/(2\sqrt{92}\,y^2)$ for $k = 1, 8, 64$. The dots are $A = (10, 1, 8)$, $B = (192, 20, 64)$, $C = (24, 5/2, 1)$ and $D = (1151, 120, 1)$. The dotted segment is the division by 8.
:::

## The cyclic method

Bhaskara II completed his work in 1150 (p. iii). His *Bijaganita* starts from any triple and repeats one step (p. 175): "This method mathematicians call that of the circle." A note gives the Sanskrit name, *chakravala*. The step finds a multiplier $m$ by the kuttaka of @sec:cnin-kuttaka, with $|m^2 - N|$ small.

::: proposition prop:cnin-chakravala-step (One step of the cyclic method) {lean="none: congruences and one use of the composition identity, written out in full here"}
Let $(x, y, k)$ be a triple with $k \ne 0$ and $\gcd(x, y) = 1$. Then:

1. $\gcd(y, k) = 1$, so some integer $m$ makes $k$ divide $x + ym$;
2. for such $m$, $X = (xm + Ny)/|k|$, $Y = (x + ym)/|k|$ and $K = (m^2 - N)/k$ are integers, and $X^2 - NY^2 = K$;
3. $xY - yX = \pm 1$, so $\gcd(X, Y) = 1$ and the step can repeat.
:::

::: proof
For 1, a prime that divides $y$ and $k$ divides $x^2 = k + Ny^2$, so it divides $x$, which is false. So $y$ is invertible modulo $|k|$, and $m \equiv -xy^{-1}$ works (@prop:div-linear-solvable).

For 2, $|k|$ divides $x + ym$ by the choice of $m$. Modulo $|k|$ we have $x \equiv -ym$, so $y^2(m^2 - N) \equiv x^2 - Ny^2 = k \equiv 0$. Since $\gcd(y, k) = 1$, $k$ divides $m^2 - N$. Next, $m(x + ym) - (xm + Ny) = y(m^2 - N)$, so $|k|$ divides $xm + Ny$ too. The bhavana of $(x, y, k)$ and $(m, 1, m^2 - N)$ is $(xm + Ny, x + ym, k(m^2 - N))$ by @prop:cnin-bhavana. Divide by $k^2$ to get $X^2 - NY^2 = K$.

For 3, $|k|(xY - yX) = x^2 + xym - xym - Ny^2 = k$.
:::

::: example ex:cnin-sixty-seven (Bhaskara's examples)
Bhaskara asks for $N = 67$ and $N = 61$ (p. 176). He adds: "Declare it, friend, if the method of the affected square be thoroughly spread, like a creeper, over thy mind." For 67 he starts from $(8, 1, -3)$. The multipliers 7, 5 and 9 give $(41, 5, 6)$, $(90, 11, -7)$ and $(221, 27, -2)$ (pp. 176-177). The bhavana of the last triple with itself gives $(97684, 11934, 4)$. Division of the roots by 2, the root of the additive 4, gives $48842^2 - 67 \cdot 5967^2 = 1$ (pp. 177-178), as in @prop:cnin-brahmagupta-lemmas. For 61, the multiplier 7 takes $(8, 1, 3)$ to $(39, 5, -4)$. Division by 2 gives $(39/2, 5/2, -1)$, and two compositions with this triple give $(29718, 3805, -1)$, the triple of @exr:cnin-four. The bhavana of that triple with itself gives (p. 178)
$$ 1766319049^2 - 61 \cdot 226153980^2 = 1. $$
:::

*What the restatement loses.* We do not prove that the method always reaches the additive 1. Colebrooke reports that Lagrange first proved that the equation always has a solution in whole numbers (p. xv), and that Fermat set the general problem as a challenge in 1657 (p. xviii). We did not open the works of Lagrange or Fermat. Volume T1 gives a proof. The verses work with numbers, one problem at a time, and the triple is our notation. The sign rules of the notes become one formula for $K$.

::: check chk:cnin-bhavana

1. Compute the bhavana of $(1151, 120, 1)$ with itself for $N = 92$.
2. For $N = 67$ and the triple $(41, 5, 6)$, which $m$ satisfy the congruence, and why does Bhaskara take 5?
3. Why does @prop:cnin-brahmagupta-lemmas fail for $k = 3$? Try $(8, 1, 3)$ with $N = 61$.

:::
