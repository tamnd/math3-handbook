---
title: Proof by p-adic valuations
---

This section proves @thm:tors-nagell-lutz. The tool is the $p$-adic valuation, which measures how often a prime $p$ divides the numerator or the denominator of a rational number.

## Valuations of rational numbers

T1 defines $v_p(n)$ for a nonzero integer $n$ (@def:cheb-valuation). For a nonzero rational $r = m/n$ put $v_p(r) = v_p(m) - v_p(n)$, which does not depend on how $r$ is written, and put $v_p(0) = \infty$. Write $r = p^i u$, where the numerator and the denominator of $u$ are prime to $p$. Then $i = v_p(r)$, and
$$ v_p(rs) = v_p(r) + v_p(s) , \qquad v_p(r + s) \geq \min(v_p(r), v_p(s)) , $$
with equality in the second rule when $v_p(r) \neq v_p(s)$. We write $r \equiv s \pmod{p^m}$ when $v_p(r - s) \geq m$. In this section $p$ is fixed and $v = v_p$.

::: lemma lem:tors-denominators (The shape of the denominators)
Let $E : y^2 = x^3 + ax + b$ with $a, b \in \mathbb{Z}$, and let $(x, y) \in E(\mathbb{Q})$. If $v(x) < 0$, then $v(x) = -2j$ and $v(y) = -3j$ for an integer $j \geq 1$. If $v(x) \geq 0$, then $v(y) \geq 0$.
:::

::: proof
Let $v(x) = -i < 0$. Then $v(x^3) = -3i$, while $v(ax) \geq -i$ and $v(b) \geq 0$. So $v(x^3 + ax + b) = -3i$, and $2v(y) = -3i$. Hence $i$ is even, $i = 2j$, and $v(y) = -3j$. If $v(x) \geq 0$, then $v(y^2) = v(x^3 + ax + b) \geq 0$, so $v(y) \geq 0$.
:::

So a rational point has $x = m/e^2$ and $y = n/e^3$ in lowest terms, with $e > 0$: step 1 of the plan. For $k \geq 1$ let
$$ E(p^k) = \{ O \} \cup \{ (x, y) \in E(\mathbb{Q}) : v_p(x) \leq -2k \} . $$ {#eq:tors-filtration-def}
A point of $E(p) \setminus E(p^{j+1})$ other than $O$ has $v(x) = -2j$ exactly; call $j$ its level. Points outside $E(p)$ have level 0.

## The filtration theorem

Near $O$ the coordinates $x$ and $y$ are large. Better coordinates are
$$ t = \frac{x}{y} , \qquad s = \frac{1}{y} . $$
Dividing $y^2 = x^3 + ax + b$ by $y^3$ gives the equation
$$ s = t^3 + ats^2 + bs^3 . $$ {#eq:tors-ts-curve}
In projective terms $t = X/Y$ and $s = Z/Y$, so this chart contains every point with $Y \neq 0$, and $O = [0 : 1 : 0]$ is the origin $(0, 0)$. The point $-P$ has coordinates $(-t, -s)$. A point of level $j \geq 1$ has $v(t) = j$ and $v(s) = 3j$, and a point of level 0 has $v(s) \leq 0$ or $y = 0$.

::: theorem thm:tors-filtration (The filtration by denominators)
Let $E : y^2 = x^3 + ax + b$ with $a, b \in \mathbb{Z}$ and $4a^3 + 27b^2 \neq 0$, let $p$ be any prime, and let $k \geq 1$. Put $t(P) = x/y$ for $P \in E(p)$ with $P \neq O$, and $t(O) = 0$.

1. $E(p^k)$ is a subgroup of $E(\mathbb{Q})$, and $E(\mathbb{Q}) \supseteq E(p) \supseteq E(p^2) \supseteq \cdots$.
2. For $P_1, P_2 \in E(p^k)$, $t(P_1 + P_2) \equiv t(P_1) + t(P_2) \pmod{p^{5k}}$.
3. The only point of finite order in $E(p)$ is $O$.
:::

::: proof
Let $P_1 = (t_1, s_1)$ and $P_2 = (t_2, s_2)$ lie in $E(p^k)$. If one of them is $O$, or $P_2 = -P_1$, then parts 1 and 2 hold, since $t(-P) = -t(P)$. So assume neither is $O$ and $P_2 \neq -P_1$.

Step 1: the line. Subtract the equations @eq:tors-ts-curve of the two points and sort the terms:
$$ (s_1 - s_2)\, U = (t_1 - t_2)\, V , \quad U = 1 - at_1(s_1 + s_2) - b(s_1^2 + s_1s_2 + s_2^2) , \quad V = t_1^2 + t_1t_2 + t_2^2 + as_2^2 . $$
Since $v(t_i) \geq k$ and $v(s_i) \geq 3k$, the terms of $U$ after 1 have valuation at least $4k$. So $v(U) = 0$ and $U \neq 0$. If $t_1 = t_2$, this gives $s_1 = s_2$ and $P_1 = P_2$.

Let $\alpha = V/U$. If $P_1 \neq P_2$, then $t_1 \neq t_2$ and $\alpha$ is the slope $(s_1 - s_2)/(t_1 - t_2)$ of the line through them. If $P_1 = P_2$, implicit differentiation of @eq:tors-ts-curve gives the tangent slope $(3t_1^2 + as_1^2)/(1 - 2at_1s_1 - 3bs_1^2)$, which is also $V/U$. In both cases $v(\alpha) \geq 2k$. The line is $s = \alpha t + \beta$ with $\beta = s_1 - \alpha t_1$, and $v(\beta) \geq 3k$.

Step 2: the third point. Put $s = \alpha t + \beta$ in @eq:tors-ts-curve. This gives a cubic in $t$ whose two top coefficients are
$$ (1 + a\alpha^2 + b\alpha^3)\, t^3 + (2a\alpha\beta + 3b\alpha^2\beta)\, t^2 + \cdots = 0 . $$
The leading coefficient has valuation 0, so it is not 0. So the line has no point $[X : 0 : Z]$ on $E$, since such a point would need $Z = \alpha X$ and $(1 + a\alpha^2 + b\alpha^3)X^3 = 0$. All three intersections lie in the chart, and the cubic has roots $t_1$, $t_2$ and a third root $t_3$, counted with the multiplicities of @def:cubc-multiplicity. So the line meets $E$ in $P_1$, $P_2$ and $P_3 = (t_3, \alpha t_3 + \beta)$, and $P_1 + P_2 + P_3 = O$ by @exr:glaw-collinear-sum. The sum of the roots is
$$ t_1 + t_2 + t_3 = -\frac{2a\alpha\beta + 3b\alpha^2\beta}{1 + a\alpha^2 + b\alpha^3} , $$
and its valuation is at least $v(\alpha\beta) \geq 5k$.

Step 3: the sum. So $t_3 = -(t_1 + t_2) + w$ with $v(w) \geq 5k$, hence $v(t_3) \geq k$, and $s_3 = \alpha t_3 + \beta$ has $v(s_3) \geq 3k$. If $s_3 = 0$, then @eq:tors-ts-curve gives $t_3 = 0$, and $P_3 = O$. Otherwise $P_3$ has $y = 1/s_3$ with $v(y) < 0$, so $P_3$ lies in $E(p)$, with level $v(t_3) \geq k$. In both cases $P_3 \in E(p^k)$, and $P_1 + P_2 = -P_3 \in E(p^k)$ with
$$ t(P_1 + P_2) = -t_3 = t_1 + t_2 - w \equiv t_1 + t_2 \pmod{p^{5k}} . $$
This proves part 2. With $-P \in E(p^k)$ for $P \in E(p^k)$, it also proves part 1.

Step 4: no torsion. Let $P \in E(p)$, $P \neq O$, have finite order $n$, and let $k$ be its level, so $v(t(P)) = k$. By part 2 and induction, $t(mP) \equiv m\,t(P) \pmod{p^{5k}}$ for every $m \geq 1$.

If $p \nmid n$, then $0 = t(nP) \equiv n\,t(P)$, so $v(n\,t(P)) \geq 5k$. But $v(n\,t(P)) = k < 5k$, a contradiction.

If $p \mid n$, then $Q = (n/p)P$ has order $p$ and lies in $E(p)$ by part 1. Let $k'$ be its level. Then $0 = t(pQ) \equiv p\,t(Q) \pmod{p^{5k'}}$, so $1 + k' \geq 5k'$. That is impossible for $k' \geq 1$.
:::

The proof never divides by 2 or by 3, so it holds for $p = 2$ and $p = 3$ as well. The prime 2 needs this care. For $P$ in $E(2)$ of level $k$, part 2 gives $t(2P) \equiv 2t(P) \pmod{2^{5k}}$, so $2P$ has level $k + 1$.

@fig:tors-filtration shows the levels for the multiples of $P = (3, 5)$ on $y^2 = x^3 - 2$. For instance $2P = (129/100, -383/1000)$ has level 1 at $p = 2$ and at $p = 5$.

::: figure fig:tors-filtration {fig=t4-tors-filtration width=0.75}
The level $k$ of $nP$, for $P = (3, 5)$ on $y^2 = x^3 - 2$ and $n \leq 12$. Top: $p = 2$, where doubling an even multiple raises the level by 1. Bottom: $p = 5$, where the level rises only at $10P = 5 \cdot 2P$. The odd multiples have level 0 at both primes.
:::

The pattern follows from part 2. At $p = 2$, $t(2Q) \equiv 2t(Q)$ raises the valuation of $t$ by one, so $2P$, $4P$, $8P$ have levels 1, 2, 3. At $p = 5$, doubling keeps the level, and $t(5Q) \equiv 5t(Q)$ raises it: $10P = 5(2P)$ has level 2.

## Proof of the Nagell-Lutz theorem

::: proof (Proof of @thm:tors-nagell-lutz)
Let $P = (x, y)$ have finite order. Step 1 is @lem:tors-denominators.

Steps 2 and 3. If $v_p(x) < 0$ for a prime $p$, then $P \in E(p)$ by @lem:tors-denominators, and $P \neq O$. This contradicts part 3 of @thm:tors-filtration. So $v_p(x) \geq 0$ for every $p$, and $x$ is an integer. By the lemma $v_p(y) \geq 0$ for every $p$, so $y$ is an integer too.

Step 4. Let $y \neq 0$. Then $P \neq -P$, so $2P \neq O$, and $2P$ has finite order. By steps 2 and 3 applied to $2P$, the number $X = x(2P)$ is an integer. By @eq:tors-double-x, $x^4 - 2ax^2 - 8bx + a^2 = 4y^2X$. Put this and $x^3 + ax + b = y^2$ into @eq:tors-identity:
$$ D = y^2 \left( 4X(3x^2 + 4a) - (3x^3 - 5ax - 27b) \right) . $$
The bracket is an integer, so $y^2 \mid D$.
:::

::: check chk:tors-proof
1. What are $v_2(3/40)$ and $v_5(3/40)$?
2. The point $2P = (129/100, -383/1000)$ of $y^2 = x^3 - 2$ lies in $E(p)$ for which primes $p$?
3. In Step 4 of the proof of @thm:tors-filtration, why does a point of order $p$ give $1 + k' \geq 5k'$?
:::
