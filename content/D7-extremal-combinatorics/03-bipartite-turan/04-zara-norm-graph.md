---
title: The norm graph
---

The bound for $K_{3,3}$ has the order $n^{5/3}$. To show that this order is right we need a graph in which three vertices never have three common neighbors, although many triples have two. The graph of this section comes from algebra [@kollar1996; @alonronyai1999]. The first graphs of this kind are due to W. G. Brown, who used spheres in $\mathbb{F}_p^3$ [@brown1966].

## A field with $p^2$ elements

Let $p$ be an odd prime. A nonzero number modulo $p$ is a [nonresidue]{.idx} if it is not a square modulo $p$. By @prop:srg-squares-mod-p there are $\frac{1}{2}(p - 1)$ nonzero squares, so there are also $\frac{1}{2}(p - 1)$ nonresidues. Fix a nonresidue $d$. Let $\mathbb{F}_p[\sqrt d]$ be the set of all expressions $X = x + y \sqrt d$ with $x, y \in \mathbb{F}_p$. We calculate with them as usual and replace $\sqrt d \cdot \sqrt d$ by $d$. The construction is the same as that of the complex numbers from the real numbers, where $-1$ is not a square. The [conjugate]{.idx} of $X$ is $\bar X = x - y \sqrt d$, and the [norm]{.idx} is
$$ N(X) = X \bar X = x^2 - d y^2 \in \mathbb{F}_p . $$

::: lemma lem:zara-norm (The norm)
Let $p$ be an odd prime and $d$ a nonresidue modulo $p$.

1. $N(XY) = N(X) \, N(Y)$, and $N(X) = 0$ only for $X = 0$.
2. $\mathbb{F}_p[\sqrt d]$ is a field with $p^2$ elements.
3. For each $c \in \mathbb{F}_p$ with $c \ne 0$ there are exactly $p + 1$ elements $X$ with $N(X) = c$.
:::

::: proof
1. A short calculation gives $\overline{XY} = \bar X \bar Y$. So $N(XY) = X Y \bar X \bar Y = N(X) N(Y)$. Let $x^2 = d y^2$. If $y \ne 0$, then $d = (x/y)^2$ is a square, which is false. So $y = 0$ and then $x = 0$.
2. The rules for sums and products hold as for complex numbers. If $X \ne 0$, then $N(X) \ne 0$, and $\bar X / N(X)$ is an inverse of $X$.
3. We first show that each $c \ne 0$ is a norm. The expression $x^2$ takes $\frac{1}{2}(p + 1)$ values for $x \in \mathbb{F}_p$, and so does $c + d y^2$ for $y \in \mathbb{F}_p$. Together these are $p + 1 > p$ values, so $x^2 = c + d y^2$ for some $x$ and $y$. Then $N(x + y \sqrt d) = c$. Now let $N(X_0) = c$. By part 1, $N(X) = c$ if and only if $N(X/X_0) = 1$. So all $c \ne 0$ are the norm of equally many elements. The $p^2 - 1$ nonzero elements are shared by $p - 1$ values, and $(p^2 - 1)/(p - 1) = p + 1$.
:::

::: example ex:zara-field-nine (The field with 9 elements)
For $p = 3$ the squares are 0 and 1, so $d = 2$ is the only nonresidue. The norm is $N(x + y \sqrt 2) = x^2 - 2 y^2 = x^2 + y^2$. The elements $1, 2, \sqrt 2, 2 \sqrt 2$ have the norm 1, and the four elements with $x \ne 0$ and $y \ne 0$ have the norm 2. So both nonzero values have $p + 1 = 4$ elements (@fig:zara-norm-field). Inverses come from the conjugate: $N(1 + \sqrt 2) = 2$, so $(1 + \sqrt 2)^{-1} = 2 (1 - \sqrt 2) = 2 + \sqrt 2$.
:::

::: figure fig:zara-norm-field {fig=d7-zara-norm-field width=0.62}
The nine elements $x + y \sqrt 2$ over $\mathbb{F}_3$, with $x$ to the right and $y$ up. The number in each cell is the norm $x^2 + y^2$ modulo 3. Four elements have the norm 1 and four have the norm 2.
:::

## The graph

::: definition def:zara-norm-graph (Norm graph)
Let $p$ be an odd prime and $d$ a nonresidue modulo $p$. The **norm graph** has as vertices all pairs $(A, a)$ with $A \in \mathbb{F}_p[\sqrt d]$ and $a \in \mathbb{F}_p$, $a \ne 0$. Two different vertices $(A, a)$ and $(B, b)$ are adjacent if $N(A + B) = ab$.
:::

This graph is called the projective norm graph in the literature, and the name norm graph is also used for an earlier version. We need only this one.

::: theorem thm:zara-norm-graph (The norm graph)
Let $p$ be an odd prime.

1. The norm graph has $p^3 - p^2$ vertices. Each vertex has the degree $p^2 - 1$ or $p^2 - 2$.
2. Three different vertices have at most 2 common neighbors. So the norm graph has no $K_{3,3}$.
:::

For part 2 we take three equations with two unknowns and divide by one of them. This leaves two equations for one element $Y$. Their difference is linear, so $Y$ moves on a line. On a line one norm equation is a quadratic equation in one variable.

::: proof
*Part 1.* There are $p^2$ choices of $A$ and $p - 1$ choices of $a$. Fix a vertex $(A, a)$. For $B = -A$ the equation $N(A + B) = ab$ says $0 = ab$, which is false. For each of the $p^2 - 1$ other elements $B$ there is exactly one solution $b = N(A + B)/a$, and $b \ne 0$. One of these $p^2 - 1$ pairs may be $(A, a)$ itself, and it does not count. So the degree is $p^2 - 1$ or $p^2 - 2$.

*Part 2, distinct elements.* Let $(A_1, a_1)$, $(A_2, a_2)$, $(A_3, a_3)$ be three different vertices, and let $(X, x)$ be a common neighbor. Then
$$ N(A_i + X) = a_i x \qquad (i = 1, 2, 3) . $$ {#eq:zara-three-norms}
If $A_i = A_j$, then $a_i x = a_j x$. Since $x \ne 0$, this gives $a_i = a_j$, so the two vertices are the same. So $A_1, A_2, A_3$ are different if there is any common neighbor, and we assume this now. The numbers $a_i x$ are not zero, so $A_i + X \ne 0$.

*Division.* Let $Y = 1/(A_3 + X)$, and for $i = 1, 2$ let $B_i = 1/(A_i - A_3)$. We divide @eq:zara-three-norms for $i = 1, 2$ by the equation for $i = 3$. Since $(A_i + X)/(A_3 + X) = 1 + (A_i - A_3) Y = (A_i - A_3)(B_i + Y)$ and the norm is multiplicative, we get
$$ N(Y + B_i) = b_i, \qquad b_i = \frac{a_i}{a_3 \, N(A_i - A_3)} \qquad (i = 1, 2) . $$ {#eq:zara-two-norms}
The element $Y$ determines $X = 1/Y - A_3$ and then $x = N(A_3 + X)/a_3$. So it is enough to show that @eq:zara-two-norms has at most two solutions $Y$. The numbers $b_1, b_2$ and the elements $B_1 \ne B_2$ depend only on the three vertices.

*The line.* Write $Y = y_1 + y_2 \sqrt d$ and $B_i = u_i + v_i \sqrt d$. Then $N(Y + B_i) = (y_1 + u_i)^2 - d (y_2 + v_i)^2$. The squares of $y_1$ and $y_2$ cancel in the difference of the two equations, and we get
$$ 2 (u_1 - u_2) \, y_1 - 2 d (v_1 - v_2) \, y_2 = c $$
with a number $c \in \mathbb{F}_p$ that does not depend on $Y$. The numbers 2 and $d$ are not zero modulo $p$, and $B_1 \ne B_2$. So at least one coefficient on the left is not zero. The solutions of this equation are therefore $Y = P + zQ$ for $z \in \mathbb{F}_p$, with fixed elements $P$ and $Q \ne 0$.

*The quadratic equation.* Put this into the first equation of @eq:zara-two-norms. For $R = P + B_1$ we get
$$ N(R + zQ) = (R + zQ)(\bar R + z \bar Q) = N(Q) \, z^2 + (R \bar Q + \bar R Q) \, z + N(R) = b_1 . $$
The coefficients are in $\mathbb{F}_p$, and $N(Q) \ne 0$. A quadratic equation over a field has at most two solutions $z$. So there are at most two elements $Y$, and at most two common neighbors.
:::

::: example ex:zara-norm-three (The norm graph for p = 3)
There are $27 - 9 = 18$ vertices. A vertex $(A, a)$ has the smaller degree if $N(2A) = a^2$. Here $a^2 = 1$ for both $a$, and $N(2A) = 4 N(A) = N(A)$. So this happens for the 4 elements with norm 1 and for both $a$, which gives 8 vertices of degree 7. The other 10 vertices have degree 8. The number of edges is $(8 \cdot 7 + 10 \cdot 8)/2 = 68$. For $p = 7$ there are $343 - 49 = 294$ vertices, and by @exr:zara-loops there are 7032 edges.

@fig:zara-norm-graph shows the neighborhoods of the three vertices $(0, 1)$, $(1, 1)$ and $(\sqrt 2, 1)$. The equations for a common neighbor $(X, x)$ are $N(X) = N(1 + X) = N(\sqrt 2 + X) = x$. With $X = x_1 + x_2 \sqrt 2$ the first two give $2 x_1 + 1 = 0$, so $x_1 = 1$, and the first and the last give $x_2 = 1$. So $X = 1 + \sqrt 2$ and $x = 2$, and there is exactly one common neighbor.
:::

::: figure fig:zara-norm-graph {fig=d7-zara-norm-graph width=1}
The norm graph for $p = 3$. Each panel shows all 18 vertices $(x + y \sqrt 2, a)$ as two squares of nine places, the lower one for $a = 1$ and the upper one for $a = 2$, with $x$ to the right and $y$ up. The ring is the vertex $(0, 1)$ in (a), $(1, 1)$ in (b) and $(\sqrt 2, 1)$ in (c). The filled places are its neighbors. The square marks the only common neighbor of the three, $(1 + \sqrt 2, 2)$.
:::

::: corollary cor:zara-k33 (The order of $\operatorname{ex}(n, K_{3,3})$)
As $n \to \infty$, $\operatorname{ex}(n, K_{3,3}) \ge \left( \frac{1}{2} - o(1) \right) n^{5/3}$.
:::

::: proof
Let $n \ge 27$, and let $p$ be the largest prime with $p^3 \le n$. Take the norm graph for $p$ and add isolated vertices until there are $n$ vertices. By @thm:zara-norm-graph there is no $K_{3,3}$, and there are at least $\frac{1}{2} (p^3 - p^2)(p^2 - 2)$ edges. This is $(\frac{1}{2} - o(1)) p^5$ as $p \to \infty$. As in the proof of @thm:tur-c4 we use that for every $\varepsilon > 0$ and all large $x$ there is a prime between $(1 - \varepsilon) x$ and $x$. With $x = n^{1/3}$ this gives $p \ge (1 - o(1)) n^{1/3}$.
:::

The upper bound of @thm:tur-kst is $\frac{1}{2} \sqrt[3]{2} \, n^{5/3} + n$. Füredi lowered the constant $\frac{1}{2} \sqrt[3]{2}$ to $\frac{1}{2}$ [@furedi1996b]. So $\operatorname{ex}(n, K_{3,3}) = (\frac{1}{2} + o(1)) n^{5/3}$, and the norm graph is best up to lower terms. We state this without proof.

## Larger complete bipartite graphs

The construction has a form for every $s \ge 2$. Take the field with $p^{s-1}$ elements in place of $\mathbb{F}_p[\sqrt d]$, and the norm $N(X) = X^{1 + p + \dots + p^{s-2}}$. Alon, Rónyai and Szabó proved that this graph has no $K_{s,t}$ for $t = (s - 1)! + 1$ [@alonronyai1999]. An earlier version of Kollár, Rónyai and Szabó has $t = s! + 1$ [@kollar1996]. So for $t > (s - 1)!$ the order of $\operatorname{ex}(n, K_{s,t})$ is $n^{2 - 1/s}$, with constants that depend on $s$ and $t$. The proof needs a theorem on systems of polynomial equations, and we do not give it. For $s = 3$ it is the theorem of this section, since $2! + 1 = 3$.

For $s = 2$ even the constant is known: $\operatorname{ex}(n, K_{2,t}) = \left( \frac{1}{2} \sqrt{t - 1} + o(1) \right) n^{3/2}$ for each fixed $t \ge 2$, also a theorem of Füredi [@furedi1996]. The smallest open case is $K_{4,4}$. The order is at least $n^{5/3}$, since a graph without $K_{3,3}$ has no $K_{4,4}$, and at most $n^{7/4}$.

::: pitfall pit:zara-plus (A sum and not a difference)
The condition is $N(A + B) = ab$ and not $N(A - B) = ab$. The norm of $-1$ is 1, so $N(A - B) = N(B - A)$, and both conditions are symmetric. Both graphs have no $K_{3,3}$. But for $A - B$ no pair is adjacent to itself, so the graph with the difference is regular of degree $p^2 - 1$. The sum is the usual choice in the literature, and @exr:zara-loops counts its loops.
:::

::: check chk:zara-norm-graph
1. For $p = 5$ the number $d = 2$ is a nonresidue. Compute $N(1 + \sqrt 2)$ and the inverse of $1 + \sqrt 2$ in $\mathbb{F}_5[\sqrt 2]$.
2. Where does the proof use that $d$ is a nonresidue?
3. How many vertices has the norm graph for $p = 5$, and what are the degrees?
:::
