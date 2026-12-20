---
title: The descent map
---

Doubling a point is easy. Halving one is the hard direction: given $P$, is there a rational $Q$ with $2Q = P$? This section builds a map that answers the question with nothing more than square roots.

## Square classes

Let $K$ be a field with $2 \neq 0$. The squares of $K^\times$ form a subgroup $K^{\times 2}$, and $K^\times/K^{\times 2}$ is the group of square classes. Every element of it has order 1 or 2. We write a class by any of its members, so $a = b$ in $K^\times/K^{\times 2}$ means that $a/b$ is a square.

Over $\mathbb{Q}$, each class has exactly one squarefree integer in it. A rational $a = \pm \prod p^{v_p(a)}$ lies in the class of $\pm \prod p$, the product over the primes with $v_p(a)$ odd. So $12 = 3$, $-18 = -2$ and $25/4 = 1$ in $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$. Over $\mathbb{R}$ there are two classes, the signs $1$ and $-1$.

## The map

From now on, $E$ is a curve
$$ y^2 = f(x) = (x - e_1)(x - e_2)(x - e_3) $$ {#eq:tdsc-full-two}
with $e_1$, $e_2$, $e_3$ distinct elements of $K$. Its points of order 2 are $T_i = (e_i, 0)$, by @prop:tors-order-two, and all of them lie in $E(K)$. A shift of $x$ turns this into a short form, and the group law (@def:glaw-group) is the chord-and-tangent rule on either form.

::: definition def:tdsc-descent-map (The descent map)
For $i = 1, 2, 3$ define $\phi_i : E(K) \to K^\times/K^{\times 2}$ by $\phi_i(O) = 1$ and
$$ \phi_i(x, y) = x - e_i \quad \text{if } x \neq e_i , \qquad \phi_i(T_i) = (e_i - e_j)(e_i - e_k) , $$
where $\{i, j, k\} = \{1, 2, 3\}$. The descent map of $E$ is
$$ \delta = (\phi_1, \phi_2) : E(K) \to (K^\times/K^{\times 2})^2 . $$
:::

The value at $T_i$ looks odd, but it is forced. For $P = (x, y)$ not of order 2, $\phi_1(P)\phi_2(P)\phi_3(P) = f(x) = y^2$, which is the class 1. The value at $T_1$ is the one that keeps this rule: $\phi_1(T_1) = (e_1 - e_2)(e_1 - e_3)$ times $(e_1 - e_2)(e_1 - e_3)$ is a square. So $\phi_3 = \phi_1\phi_2$ on all of $E(K)$, and $\delta$ loses nothing by leaving $\phi_3$ out.

For the curve of the opening, $y^2 = x^3 - 36x$, take $e_1 = 0$, $e_2 = 6$ and $e_3 = -6$. Then
$$ \delta(T_1) = (-36, -6) = (-1, -6) , \quad \delta(T_2) = (6, 72) = (6, 2) , \quad \delta(T_3) = (-6, -12) = (-6, -3) , $$
and $\delta(-3, 9) = (-3, -9) = (-3, -1)$. The point $2P = (25/4, -35/8)$ has $\delta(2P) = (25/4, 1/4) = (1, 1)$. This is no accident.

::: theorem thm:tdsc-descent-hom (The descent map is a homomorphism)
Let $K$ be a field with $2 \neq 0$, and let $E$ be the curve @eq:tdsc-full-two over $K$. Then $\delta$ is a group homomorphism, and its kernel is $2E(K)$. So $\delta$ induces an injective homomorphism $E(K)/2E(K) \to (K^\times/K^{\times 2})^2$.
:::

::: proof
*Homomorphism.* By symmetry it is enough to treat $\phi = \phi_1$. Since $\phi(-P) = \phi(P)$, and every class has order at most 2, it suffices to show
$$ \phi(P_1)\phi(P_2)\phi(P_3) = 1 \quad \text{whenever } P_1 + P_2 + P_3 = O . $$
Then $\phi(P_1 + P_2) = \phi(-P_3) = \phi(P_3) = \phi(P_1)\phi(P_2)$. Three points with sum $O$ are the three points of a line on $E$, with multiplicity, since $P + Q = -(P * Q)$.

If one of the points is $O$, the other two are $P$ and $-P$, and the product is $\phi(P)^2 = 1$. Otherwise the line is $y = \lambda x + \nu$, and its points have $x$-coordinates $x_1$, $x_2$, $x_3$ with
$$ f(x) - (\lambda x + \nu)^2 = (x - x_1)(x - x_2)(x - x_3) . $$
Suppose first that no $P_i$ is $T_1$. Then no $x_i$ is $e_1$, and $x = e_1$ gives $(x_1 - e_1)(x_2 - e_1)(x_3 - e_1) = (\lambda e_1 + \nu)^2$. The left side is not 0, so this is a nonzero square.

Suppose next that $P_3 = T_1$. A line through $T_1$ that is not vertical meets $E$ there only once, so $P_1, P_2 \neq T_1$. Now $\lambda e_1 + \nu = 0$, and dividing by $x - e_1$ gives
$$ (x - e_2)(x - e_3) - \lambda^2(x - e_1) = (x - x_1)(x - x_2) . $$
At $x = e_1$ this reads $(e_1 - e_2)(e_1 - e_3) = (x_1 - e_1)(x_2 - e_1)$, which says $\phi(P_1)\phi(P_2) = \phi(T_1)$. So the product of the three classes is $\phi(T_1)^2 = 1$.

*Kernel.* If $P = 2Q$, then $\delta(P) = \delta(Q)^2 = (1, 1)$. Conversely let $\delta(P) = (1, 1)$ with $P = (x, y)$. Then $\phi_1$, $\phi_2$ and $\phi_3 = \phi_1\phi_2$ are squares at $P$. So there are $r_1, r_2, r_3 \in K$ with $x - e_i = r_i^2$. If $P = T_i$, take $r_i = 0$, and take $r_j, r_k$ with $r_j^2 = e_i - e_j$, $r_k^2 = e_i - e_k$; these are squares because $\phi_i(T_i)$ and $\phi_j(T_i)$ are. The $r_i^2$ are distinct, so the $r_i$ are distinct.

We look for the tangent line $y = \lambda x + \nu$ at a point $Q = (x', y')$ with $2Q = \pm P$. Consider the linear system
$$ \lambda e_i + \nu + r_i x' = r_i e_i , \qquad i = 1, 2, 3 , $$
in the unknowns $\lambda$, $\nu$, $x'$. Since $e_i = x - r_i^2$, its determinant equals $\pm (r_1 - r_2)(r_1 - r_3)(r_2 - r_3) \neq 0$, by Vandermonde. Let $(\lambda, \nu, x')$ be the solution, and put
$$ h(X) = f(X) - (\lambda X + \nu)^2 - (X - x')^2(X - x) . $$
The cubic terms cancel, so $h$ has degree at most 2. At $X = e_i$, the system gives $\lambda e_i + \nu = r_i(e_i - x')$, and $e_i - x = -r_i^2$. So $h(e_i) = -r_i^2(e_i - x')^2 + r_i^2(e_i - x')^2 = 0$. A polynomial of degree at most 2 with three roots is 0.

So $f(X) - (\lambda X + \nu)^2 = (X - x')^2(X - x)$. Put $y' = \lambda x' + \nu$ and $Q = (x', y')$. Then $Q \in E(K)$, and the line meets $E$ at $Q$ with multiplicity 2 and at $R = (x, \lambda x + \nu)$. Since $(\lambda x + \nu)^2 = f(x) = y^2$, $R = P$ or $R = -P$. From $2Q + R = O$ we get $P = 2(\pm Q)$, so $P \in 2E(K)$.
:::

The proof of the kernel is constructive. It halves $P$ by solving a $3 \times 3$ linear system, once the square roots $r_i$ are known. @fig:tdsc-map shows the map on $y^2 = x^3 - 36x$.

::: figure fig:tdsc-map {fig=t4-tdsc-map width=0.95}
The descent map of $y^2 = x^3 - 36x$. Left: the points $T_1$, $T_2$, $T_3$ and $P = (-3, 9)$, with $2P$ and $P + T_1$. Right: these points and $O$, each with its image among the pairs of squarefree integers. The points $O$ and $2P$ of $2E(\mathbb{Q})$ both land on $(1, 1)$, and $P + T_1$ lands on the product $(3, 6)$ of the images of $P$ and $T_1$.
:::

The map $\delta$ forgets which multiple of 2 we started from, and keeps the rest. For the rank this is all we need. The theorem holds over every field $K$ with $2 \neq 0$, and @sec:tdsc-local uses it for $K = \mathbb{R}$ and $K = \mathbb{Q}_p$ as well.

::: check chk:tdsc-map
1. Write $-12$, $50$ and $-1/8$ as squarefree integers in $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$.
2. On $y^2 = x^3 - 36x$, compute $\delta(T_1 + T_2)$ in two ways: from $T_1 + T_2 = T_3$, and as $\delta(T_1)\delta(T_2)$.
3. Why is $\delta(P)$ unchanged when $P$ is replaced by $-P$?
:::
