---
title: Sturm's theorem
---

Section 6.1 counted the roots of $x^3 - 3x + 1$ by changes of sign. This section proves that the count is right in each real closed field. The proof uses division with remainder, the intermediate value property of @cor:rcfm-intermediate, and one computation at a root.

## The chain and the count

Let $K$ be a field of characteristic $0$, and let $p \in K[x]$ have degree $\geq 1$. The *Sturm chain* of $p$ is the list $p_0, p_1, \dots, p_k$ with
$$ p_0 = p , \qquad p_1 = p' , \qquad p_{i+1} = -(\text{the remainder of } p_{i-1} \text{ divided by } p_i) , $$
where $p_k \neq 0$ is the last member; the next remainder is $0$. The degrees go down, so the list is finite. Division with remainder uses only the field operations on the coefficients. So all $p_i$ have their coefficients in the subfield of $K$ that the coefficients of $p$ generate.

For $a$ in an ordered field that contains $K$, let $V(a)$ be the number of changes of sign in the list $p_0(a), \dots, p_k(a)$, after the members with the value $0$ are removed.

::: theorem thm:rcfm-sturm (Sturm's theorem)
Let $R$ be a real closed field, let $p \in R[x]$ have degree $\geq 1$, and let $a < b$ in $R$ with $p(a) \neq 0$ and $p(b) \neq 0$. Then the number of different roots of $p$ in the interval $(a, b)$ is $V(a) - V(b)$.
:::

This is **Sturm's theorem**. It counts each root once, whatever its multiplicity. Before the proof we look at the role of the last member.

::: example ex:rcfm-double-root (A double root)
Let $p = x^3 - x^2 - x + 1 = (x - 1)^2 (x + 1)$. The chain is
$$ p_0 = p , \qquad p_1 = 3x^2 - 2x - 1 , \qquad p_2 = \tfrac{8}{9} (x - 1) . $$
At $-2$ the values are $-9, 15, -8/3$, so $V(-2) = 2$. At $2$ they are $3, 7, 8/9$, so $V(2) = 0$. So $p$ has $2$ different roots in $(-2, 2)$, namely $-1$ and $1$. At the double root $1$ all three members are $0$. The last member $p_2$ is a greatest common divisor of $p$ and $p'$, and its root is the multiple root of $p$.
:::

## The proof

Let $g = p_k$. From $p_{i-1} = s_i p_i - p_{i+1}$ with polynomials $s_i$, the common divisors of $p_{i-1}$ and $p_i$ are those of $p_i$ and $p_{i+1}$. So $g$ is a greatest common divisor of $p$ and $p'$, and it divides each $p_i$. Put $q_i = p_i / g$. Then
$$ q_{i-1} = s_i q_i - q_{i+1} \quad (1 \leq i < k) , \qquad q_k = 1 . $$
Two neighbors $q_i$ and $q_{i+1}$ have no common root. Such a root would be a root of $q_{i+2}$ by the equation, and then of all later members, and $q_k = 1$ has no root.

Since $g$ divides $p$, we have $g(a) \neq 0$ and $g(b) \neq 0$. At such a point $c$ the list $p_i(c) = g(c) q_i(c)$ is the list $q_i(c)$ times one element $\neq 0$. So $V(c) = W(c)$, where $W(c)$ counts the changes of sign of the list $q_0(c), \dots, q_k(c)$ after the zeros are removed. We prove the theorem for $W$.

The roots of $q_0$ are the roots of $p$, and they are simple. Let $r$ be a root of $p$ of multiplicity $m \geq 1$, so $p = (x - r)^m u$ with $u(r) \neq 0$. Then
$$ p' = (x - r)^{m-1} \bigl( m u + (x - r) u' \bigr) , $$
and $m u(r) \neq 0$ in characteristic $0$. So $(x - r)^{m-1}$ divides $g$ and $(x - r)^m$ does not, and $g = (x - r)^{m-1} w$ with $w(r) \neq 0$. Put $v = u / w$, a polynomial since $g$ divides $p$. Then
$$ q_0 = (x - r) \, v , \qquad q_1 = \frac{m u + (x - r) u'}{w} , \qquad q_1(r) = m \, v(r) . \tag{*} $$
Since $u(r) \neq 0$ and $w(r) \neq 0$, also $v(r) \neq 0$, and $q_1(r)$ has the sign of $v(r)$, since $m > 0$. In words, $(x - r) p' / p = (x - r) q_1 / q_0$ has the value $m > 0$ at $r$.

Let $Z$ be the finite set of the roots in $[a, b]$ of all $q_i$, together with $a$ and $b$. By part 3 of @cor:rcfm-intermediate, each $q_i$ has a constant sign on each interval between two neighboring points of $Z$. So $W$ is constant there. We compare its value at a point $c \in Z$ with its values on the two neighboring intervals.

Let $0 < i < k$ with $q_i(c) = 0$. Then $q_{i-1}(c) \neq 0$ and $q_{i+1}(c) \neq 0$, and by the equation $q_{i-1}(c) = -q_{i+1}(c)$. On the neighboring intervals $q_{i-1}$ and $q_{i+1}$ keep these opposite signs. So the three members give exactly one change there, whatever the sign of $q_i$. At $c$ the zero is removed, and the two neighbors give one change as well. All other neighboring pairs are $\neq 0$ at $c$ and keep their signs. So these members do not change $W$.

It remains to look at $q_0$. If $q_0(c) \neq 0$, then $W$ has the same value at $c$ and on both sides. If $q_0(c) = 0$, then $c$ is a root $r$ of $p$, and $c \neq a, b$. By $(*)$ the sign of $q_0(x)$ is the sign of $(x - r) \, q_1(x)$ on both neighboring intervals, because $v$ and $q_1$ keep the sign of $v(r)$ there. So on the left $q_0, q_1$ give one change, and on the right none. Thus $W$ goes down by exactly $1$ at each root of $p$, and it is constant elsewhere. Hence $W(a) - W(b)$ is the number of roots of $p$ in $(a, b)$.

@fig:rcfm-sturm shows $V$ for $x^3 - 3x + 1$.

::: figure fig:rcfm-sturm {fig=f8-rcfm-sturm width=0.86}
The number $V(x)$ of changes of sign in the Sturm chain of $x^3 - 3x + 1$, for $x$ from $-2.5$ to $2.5$. It is $3$ on the left, $0$ on the right, and it goes down by one at each of the three roots, near $-1.88$, $0.35$ and $1.53$. A full point marks the value at a root. The picture leaves out the graph of the polynomial.
:::

## The whole line and subfields

For large $\lvert x \rvert$ each $p_i(x)$ has the sign of its leading term, by @lem:rcfm-root-bound. Let $V(+\infty)$ be the number of changes of sign in the list of the leading coefficients of $p_0, \dots, p_k$. For $V(-\infty)$ multiply the leading coefficient of each $p_i$ by $(-1)^{\deg p_i}$ first.

::: corollary cor:rcfm-sturm-line (All roots, and counting over a subfield)
Let $p \in R[x]$ have degree $\geq 1$, where $R$ is real closed.

1. The number of different roots of $p$ in $R$ is $V(-\infty) - V(+\infty)$.
2. Let $K \subseteq R$ be a subfield with the order of $R$, and let $p \in K[x]$. Let $R'$ be another real closed field that contains $K$ with the same order on $K$. For $a < b$ in $K$ with $p(a) p(b) \neq 0$, the number of roots of $p$ in $(a, b)$ is the same in $R$ and in $R'$. So is the number of all roots.
:::

::: proof
1. Take $M$ as in @lem:rcfm-root-bound for each $p_i$ after division by its leading coefficient, and the largest of these. For $x \geq M$ all $p_i(x)$ have the signs of their leading coefficients, and for $x \leq -M$ they have the signs used for $V(-\infty)$. So $V(M) = V(+\infty)$ and $V(-M) = V(-\infty)$, and all roots of $p$ lie in $(-M, M)$. Apply @thm:rcfm-sturm.

2. The chain of $p$ has its coefficients in $K$, and so do the numbers $p_i(a)$, $p_i(b)$ and the leading coefficients. Their signs are given by the order of $K$. So $V(a)$, $V(b)$, $V(\pm \infty)$ are the same in $R$ and in $R'$.
:::

Part 2 says that the count does not depend on the real closed field in which we look for the roots. Section 6.5 uses this to compare two real closures. For $x^3 - 3x + 1$, Section 6.1 found $V(-\infty) = 3$ and $V(+\infty) = 0$: three roots in each real closed field that contains $\mathbb{Q}$. Volume C1 has a count of the same kind for the eigenvalues of a symmetric tridiagonal matrix (@thm:evc-sturm-count).

::: check chk:rcfm-sturm

1. Find the Sturm chain of $x^2 + bx + c$ and use part 1 of @cor:rcfm-sturm-line to get the number of real roots in terms of $b^2 - 4c$.
2. Let $p = (x + 1)^2 (x - 1)$. Show that $V(-1) = 0$ for the chain of $p$, and that the count $V(-2) - V(-1)$ is not the number of roots in $(-2, -1]$.
3. Count the roots of $x^4 - 2$ in $(0, 2)$ with its chain.
:::
