---
title: Riemann's theorem
---

## The defect of a divisor

By @prop:cdiv-bound $l(D)$ is at most $\deg D + 1$ if $\deg D \ge -1$. How much smaller can it be? We put
$$ s(D) = \deg D + 1 - l(D) . $$ {#eq:cdiv-defect}
On $y^2 = h(x)$ with $\deg h = 2m + 1$ and $\operatorname{char} k \ne 2$, @eq:cdiv-hyperelliptic-count gives $s(nO) = m$ for all large $n$. For $m = 1$ and $n = 0, 1, 2, 3$ the values are $0, 1, 1, 1$. The defect grows for a while and then stays the same. Riemann's theorem says that this happens on every curve, and for all divisors at once.

::: lemma lem:cdiv-defect (Three rules)
1. $s(0) = 0$.
2. If $D \sim E$, then $s(D) = s(E)$.
3. If $D \le E$, then $s(D) \le s(E)$.
:::

::: proof
Rule 1 is $l(0) = 1$. Equivalent divisors have the same degree and the same $l$. For rule 3 we go from $D$ to $E$ by adding one point at a time. In each step the degree grows by $1$, and $l$ grows by at most $1$ (@lem:cdiv-one-step).
:::

::: theorem thm:cdiv-riemann (Riemann's theorem)
Let $C$ be a smooth projective curve.

1. There is a least integer $g \ge 0$ such that $l(D) \ge \deg D + 1 - g$ for every divisor $D$ on $C$.
2. There is an integer $N$ such that $l(D) = \deg D + 1 - g$ for every divisor $D$ with $\deg D \ge N$.
:::

::: proof
*Step 1. One family of divisors.* Let $x \in k(C)$ be not constant, and let $n = [k(C) : k(x)]$. Let $P$ be the divisor of the poles of $x$, that is, $P = x^*[\infty]$. It has degree $n$ (@cor:cdiv-degree-zero). Choose a basis $w_1, \dots, w_n$ of $k(C)$ over $k(x)$. If $w_j$ has a pole at a point $p$ with $x(p) = a \ne \infty$, then we multiply $w_j$ by a power of $x - a$ and remove this pole. The factor $x - a$ has poles only at the points of $P$. After finitely many steps every $w_j$ has poles only at points of $P$, and the $w_j$ are still a basis. So there is $m_0 \ge 0$ with $w_j \in L(m_0P)$ for all $j$. For $m \ge m_0$ the space $L(mP)$ contains the functions
$$ x^iw_j \qquad \text{with } 0 \le i \le m - m_0 , \ 1 \le j \le n . $$ {#eq:cdiv-riemann-basis}
They are linearly independent over $k$. So $l(mP) \ge n(m - m_0 + 1)$, and
$$ s(mP) \le nm + 1 - n(m - m_0 + 1) = n(m_0 - 1) + 1 . $$ {#eq:cdiv-riemann-bound}
The right side does not depend on $m$. We call it $c$. By rule 3, $s(mP) \le c$ holds for all $m \ge 0$.

*Step 2. All divisors.* Let $D$ be any divisor. Let $h$ be the product of the factors $(x - x(p))^{n_p(D)}$ over all points $p$ with $n_p(D) > 0$ and $x(p) \ne \infty$. At such a point, $\operatorname{ord}_p h \ge n_p(D)$. At the other points with $x \ne \infty$ we have $\operatorname{ord}_p h \ge 0 \ge n_p(D)$. So $D - \operatorname{div} h$ has positive coefficients only at points of $P$, and $D - \operatorname{div} h \le mP$ for some $m$. By rules 2 and 3, $s(D) = s(D - \operatorname{div} h) \le s(mP) \le c$.

*Step 3. The number $g$.* The integers $s(D)$ are bounded above, so they have a largest value $g$. By rule 1, $g \ge s(0) = 0$. This is the least number in part 1.

*Step 4. Equality.* Let $D_0$ be a divisor with $s(D_0) = g$, and put $N = \deg D_0 + g$. If $\deg D \ge N$, then part 1 gives $l(D - D_0) \ge \deg D - \deg D_0 + 1 - g \ge 1$. So there is a nonzero $f \in L(D - D_0)$, and $D_0 \le D + \operatorname{div} f$. By the rules, $g = s(D_0) \le s(D + \operatorname{div} f) = s(D) \le g$. Hence $s(D) = g$.
:::

::: definition def:cdiv-genus (Genus)
The number $g$ in @thm:cdiv-riemann is the **genus of a smooth projective curve** $C$. We also write $g(C)$.
:::

So the genus is the number of dimensions that the curve loses against the line, for divisors of large degree. It is defined by the field $k(C)$ over $k$, since the points and the orders are (@prop:cdiv-points). Isomorphic curves have the same genus. No coordinates and no topology are used.

## Computing the genus

To find $g$ it is enough to know $l(D_n)$ for one sequence of divisors $D_n$ whose degrees tend to infinity: by part 2 of the theorem $g = \deg D_n + 1 - l(D_n)$ for all large $n$.

::: example ex:cdiv-genus (The curves $y^2 = h(x)$)
1. On the line $l(n[\infty]) = n + 1$ for $n \ge 0$. So $\mathbb{P}^1$ has genus $0$.
2. Let $\operatorname{char} k \ne 2$, and let $C$ be the smooth model of $y^2 = h(x)$, where $h$ has degree $2m + 1$ and only simple roots. By @eq:cdiv-hyperelliptic-count it has genus $m$. So the cubic $y^2 = x^3 - x$ has genus $1$. The curve $y^2 = x^5 - 1$ has genus $2$ if $\operatorname{char} k \ne 2, 5$. Every number $m \ge 0$ is the genus of a curve.
:::

::: figure fig:cdiv-ell {fig=g7-cdiv-ell width=0.95}
The numbers $l(nO)$ for the line and for $y^2 = h(x)$ of genus $1$, $2$ and $3$. The upper dashed line is $n + 1$, and the lower one is $n + 1 - g$. From $n = 2g - 1$ on the points lie on the lower line.
:::

@fig:cdiv-ell shows the two bounds together. If $n < g$, then the lower bound $n + 1 - g$ is not positive, and it says nothing. Between $n = 0$ and $n = 2g - 2$ the theorem of Riemann gives only an inequality, and the number $N$ in part 2 is not explicit. The missing term is the subject of the next two sections. We shall see that $N = 2g - 1$ is always enough.

::: remark
The number $c$ in the proof is an upper bound for the genus, often a bad one. For $y^2 = h(x)$ with $\deg h = 2m + 1$ take the basis $1, y$ of $k(C)$ over $k(x)$. Here $P = 2O$ and $n = 2$, and $y \in L(m_0P)$ needs $2m_0 \ge 2m + 1$, so $m_0 = m + 1$. The bound is $c = 2m + 1$.
:::

::: check chk:cdiv-riemann
1. Let $D$ be a divisor of degree $5$ on a curve of genus $2$. Which values of $l(D)$ do @thm:cdiv-riemann and @prop:cdiv-bound allow?
2. Show that on a curve of genus $g$ every divisor $D$ with $\deg D \ge g$ is linearly equivalent to an effective divisor.
3. The curves $y^2 = x^7 - x$ and $y^2 = x^5 - x$ over $\mathbb{C}$: are their function fields isomorphic over $\mathbb{C}$?
:::
