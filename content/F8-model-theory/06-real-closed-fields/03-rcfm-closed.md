---
title: Real closed fields
---

The field $\mathbb{R}$ has an order, and no larger algebraic extension has one: the next field above it is $\mathbb{C}$. This section takes this property as a definition and proves that it has four forms. One of them is the intermediate value property for polynomials, which Sturm's method needs.

::: definition def:rcfm-real-closed (Real closed field)
A field $R$ is **real closed** if it is formally real and no algebraic extension $L \neq R$ of $R$ is formally real.
:::

We write $R(i)$ for the field $R[x] / (x^2 + 1)$ when $-1$ is not a square in $R$, and $i$ for the class of $x$. Its elements are $u + v i$ with $u, v \in R$. In an ordered field the interval $(a, b)$ is the set of the $x$ with $a < x < b$, and $\lvert x \rvert$ is the larger of $x$ and $-x$.

The proof below uses one estimate, so we prove it first.

::: lemma lem:rcfm-root-bound (Large arguments)
Let $K$ be an ordered field, and let $p = x^n + c_{n-1} x^{n-1} + \dots + c_0$ with $n \geq 1$ and $c_j \in K$. Put $M = 1 + \lvert c_0 \rvert + \dots + \lvert c_{n-1} \rvert$. If $\lvert x \rvert \geq M$, then $p(x)$ has the sign of $x^n$. In particular all roots of $p$ in $K$ lie in $(-M, M)$.
:::

::: proof
Let $\lvert x \rvert \geq M$. Then $\lvert x \rvert \geq 1$, so $\lvert x \rvert^j \leq \lvert x \rvert^{n-1}$ for $j \leq n - 1$. Hence
$$ \lvert c_{n-1} x^{n-1} + \dots + c_0 \rvert \leq (\lvert c_{n-1} \rvert + \dots + \lvert c_0 \rvert) \, \lvert x \rvert^{n-1} < M \lvert x \rvert^{n-1} \leq \lvert x \rvert^n . $$
So $p(x) = x^n + (\text{a term of absolute value smaller than } \lvert x^n \rvert)$ has the sign of $x^n$.
:::

## Four equivalent conditions

::: theorem thm:rcfm-equivalents (Real closed fields)
For a field $R$ the following are equivalent.

1. $R$ is real closed.
2. $R$ is formally real, for each $a \in R$ one of $a$ and $-a$ is a square, and each polynomial of odd degree over $R$ has a root in $R$.
3. $-1$ is not a square in $R$, and $R(i)$ is algebraically closed.
4. $R$ has an order with the intermediate value property for polynomials: if $p \in R[x]$, $a < b$ and $p(a) < 0 < p(b)$, then $p(c) = 0$ for some $c \in (a, b)$.
:::

::: proof
We prove $1 \Rightarrow 2 \Rightarrow 3 \Rightarrow 1$, then $3 \Rightarrow 4 \Rightarrow 2$.

$1 \Rightarrow 2$. A real closed field is formally real. Let $s \neq 0$ be a sum of squares, and suppose that $s$ is not a square. Then $L = R(\sqrt{s}) = R[x]/(x^2 - s)$ is an extension of degree $2$. If $-1 = \sum_j (u_j + v_j \sqrt{s})^2$, then the part without $\sqrt{s}$ gives $-1 = \sum_j u_j^2 + s \sum_j v_j^2$, which is a sum of squares in $R$. So $L$ is formally real, against 1. Thus each sum of squares is a square.

Now let $a \in R$, and suppose that $a$ is not a square. As before, $R(\sqrt{a})$ is not formally real, so $-1 = \sum_j u_j^2 + a \sum_j v_j^2$ with $u_j, v_j \in R$. Here $w = \sum_j v_j^2$ is not $0$, since $R$ is formally real. Then $-a = (1 + \sum_j u_j^2) / w$ is a sum of squares, because $1/w = w \cdot (1/w)^2$. So $-a$ is a square.

Suppose that some polynomial of odd degree has no root in $R$, and let $f$ be one of least degree $d$. Then $d > 1$. A factorization of $f$ would have a factor of odd degree less than $d$, with a root in $R$, so $f$ is irreducible. Then $L = R[x]/(f)$ is a field of degree $d$ over $R$, and by 1 it is not formally real. So there are $g_j \in R[x]$ of degree at most $d - 1$ with
$$ 1 + \sum_j g_j^2 = h f \quad \text{for some } h \in R[x] . $$
Let $m$ be the largest degree of the $g_j$. If $m \geq 1$, the coefficient of $x^{2m}$ on the left is a sum of nonzero squares. If $m = 0$, the left side is a constant $1 + \sum_j g_j^2$. In both cases this element is not $0$, since $R$ is formally real. So the left side has the even degree $2m \leq 2d - 2$, and $h$ has the odd degree $2m - d \leq d - 2$. By the choice of $d$, the polynomial $h$ has a root $c \in R$. Then $1 + \sum_j g_j(c)^2 = 0$, which is false in a formally real field.

$2 \Rightarrow 3$. Since $R$ is formally real, $-1$ is not a square. A sum $a^2 + b^2$ is a square: otherwise $-(a^2 + b^2) = c^2$, and $a^2 + b^2 + c^2 = 0$ with $a \neq 0$ or $b \neq 0$ gives $-1$ as a sum of squares. So the squares form a cone $P$ with $P \cup (-P) = R$, and as in the proof of @lem:rcfm-maximal-cone they are the elements $\geq 0$ of an order. In this order each $a \geq 0$ has a square root $\sqrt{a} \geq 0$.

First, each $z = a + bi$ in $R(i)$ is a square. Let $r = \sqrt{a^2 + b^2}$. Then $r \geq \lvert a \rvert$, so $(r + a)/2$ and $(r - a)/2$ are $\geq 0$. Let $x = \sqrt{(r + a)/2}$ and $y = \pm \sqrt{(r - a)/2}$. Then $x^2 - y^2 = a$ and $(2xy)^2 = r^2 - a^2 = b^2$, so we can choose the sign of $y$ with $2xy = b$. Then $(x + yi)^2 = z$. With square roots each quadratic equation over $R(i)$ has a root, since the characteristic is $0$. So $R(i)$ has no extension of degree $2$.

Now let $f \in R(i)[x]$ be a polynomial that is not constant, and let $\alpha$ be a root of $f$ in an algebraic closure of $R(i)$ (@thm:aclo-existence). Then $\alpha$ is algebraic over $R$. Let $L$ be the splitting field over $R$ of $(x^2 + 1) g$, where $g$ is the minimal polynomial of $\alpha$ over $R$. In characteristic $0$ each polynomial is separable (@thm:sepn-perfect-fields), so $L$ is a finite Galois extension of $R$, and it contains $R(i)$ and $\alpha$. Let $G$ be its Galois group, of order $2^k m$ with $m$ odd. A Sylow $2$-subgroup $H$ (@thm:syl-first) has index $m$, so its fixed field $F$ has degree $m$ over $R$ (@thm:ftgt-fundamental). By the primitive element theorem (@thm:sepn-primitive-element) we have $F = R(\beta)$, and the minimal polynomial of $\beta$ is irreducible of odd degree $m$. By 2 it has a root in $R$, so $m = 1$. Thus $G$ has order $2^k$, and $\operatorname{Gal}(L / R(i))$ has order $2^{k-1}$. If $k \geq 2$, this group has a subgroup of index $2$ (@exr:syl-wielandt-general, part 4), and its fixed field is an extension of $R(i)$ of degree $2$. This is impossible, so $L = R(i)$, and $\alpha \in R(i)$.

$3 \Rightarrow 1$. Let $\sigma(u + vi) = u - vi$, an automorphism of $R(i)$ over $R$, and let $N(z) = z \, \sigma(z)$. Then $N(u + vi) = u^2 + v^2$ and $N(zw) = N(z) N(w)$. Let $a, b \in R$. By 3 there is $z = x + yi$ with $z^2 = a + bi$, and so $a^2 + b^2 = N(z^2) = (x^2 + y^2)^2$. By induction each sum of squares in $R$ is a square. Since $-1$ is not a square, $R$ is formally real.

Let $L$ be a formally real algebraic extension of $R$. Then $-1$ is not a square in $L$, and $L(i) = L[x]/(x^2 + 1)$ contains a copy of $R(i)$. It is algebraic over $R(i)$, and an algebraically closed field has no proper algebraic extension. So $L(i)$ has degree $2$ over $R$. Since $L(i)$ has degree $2$ over $L$, we get $L = R$.

$3 \Rightarrow 4$. We know from the step before that $R$ is formally real and that sums of squares are squares. If $a \in R$, then $a = (x + yi)^2$ for some $x, y \in R$, so $2xy = 0$, and $a = x^2$ or $a = -y^2$. As in $2 \Rightarrow 3$ the squares are the elements $\geq 0$ of an order. Let $q \in R[x]$ be irreducible and $z$ a root of $q$ in $R(i)$. Then $R(z) \subseteq R(i)$, so $q$ has degree $1$ or $2$. If $q = x^2 + bx + c$, then $q = (x + b/2)^2 + (c - b^2/4)$, and $c - b^2/4$ is not of the form $-w^2$, since otherwise $q = (x + b/2 - w)(x + b/2 + w)$. So $c - b^2/4$ is a square $\neq 0$, and it is $> 0$, and $q(t) > 0$ for all $t$. Hence
$$ p = \kappa \, (x - c_1) \cdots (x - c_r) \, q_1 \cdots q_s $$
with $\kappa \in R$, $c_j \in R$, and $q_k$ quadratic with only positive values. If $p(a) < 0 < p(b)$, then some factor $t - c_j$ has different signs at $t = a$ and $t = b$. So $a < c_j < b$, and $p(c_j) = 0$.

$4 \Rightarrow 2$. An ordered field is formally real. Let $a > 0$. Then $x^2 - a$ is $-a < 0$ at $0$ and $a^2 + a + 1 > 0$ at $a + 1$, so it has a root, and $a$ is a square. If $a < 0$, then $-a$ is a square. A polynomial of odd degree has, after division by its leading coefficient, the form of @lem:rcfm-root-bound. Its values at $-M$ and $M$ have the signs of $(-M)^n < 0$ and $M^n > 0$, so it has a root.
:::

So $\mathbb{R}$ is real closed: it satisfies 4 by the intermediate value theorem (@thm:intermediate-value). The field $\mathbb{R}(t)$ of @ex:rcfm-infinite is not real closed, since neither $t$ nor $-t$ is a square. Condition 2 is the definition in Mathlib, the class `IsRealClosed` [@mathlib2026].

## The order and the intermediate values

::: corollary cor:rcfm-intermediate (The order of a real closed field)
Let $R$ be real closed.

1. $R$ has exactly one order. In it $x \geq 0$ if and only if $x$ is a square. Each isomorphism of fields between real closed fields preserves the order.
2. If $p \in R[x]$, $a < b$, and $p(a)$ and $p(b)$ have opposite signs, then $p$ has a root in $(a, b)$.
3. If $p \in R[x]$ has no root in an interval $I$, then $p$ has the same sign at all points of $I$.
:::

::: proof
A square is $\geq 0$ in each order. By condition 2 of @thm:rcfm-equivalents, for each $x$ one of $x$ and $-x$ is a square. So in each order $x \geq 0$ holds exactly for the squares. A field isomorphism maps squares to squares, so it preserves this order. Part 2 was shown in $3 \Rightarrow 4$ for the order of the squares, which is the only order. For the case $p(a) > 0 > p(b)$ use $-p$. Part 3 follows from part 2.
:::

Part 1 means that the field $R$ and the ordered field $R$ have the same automorphisms. The order is definable: $x \leq y$ holds if and only if $\exists z \, (y - x = z^2)$. We often say "the real closed field $R$" and use its order without naming it.

::: check chk:rcfm-closed

1. Why is $\mathbb{Q}$ not real closed? Give two reasons, one for condition 2 and one for condition 4.
2. Find a square root of $3 + 4i$ in $\mathbb{R}(i) = \mathbb{C}$ by the formula in the proof of $2 \Rightarrow 3$.
3. Let $R$ be real closed. Show that the irreducible polynomials of $R[x]$ are those of degree $1$ and the quadratics $x^2 + bx + c$ with $b^2 < 4c$.
:::
