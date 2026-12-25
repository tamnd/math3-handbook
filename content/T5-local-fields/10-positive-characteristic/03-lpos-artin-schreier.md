---
title: Extensions of degree p
---

In this section $K = \mathbb{F}_q((t))$ with $q = p^f$. For $n$ prime to $p$ there are finitely many extensions of degree $n$ in $\bar K$ (@thm:lunr-finitely-many). Now we take the degree $p$, where the theorem says nothing.

## The inseparable extension

::: proposition prop:lpos-inseparable (One inseparable extension) {lean="none: the proof is long and is left to a later pass"}
The field $K$ has exactly one inseparable extension of degree $p$ in $\bar K$. It is $K(\sqrt[p]t) = \mathbb{F}_q((\sqrt[p]t))$, and it consists of the $p$-th roots of all elements of $K$.
:::

::: proof
Let $L/K$ be inseparable of degree $p$. The separable elements of $L$ form a field $L_s$ whose degree divides $p$. It is not $L$, so $L_s = K$. For $y \in L$ some power $y^{p^m}$ is separable over $K$, so it is in $K$. If $m$ is the smallest such number, then $x^{p^m} - y^{p^m}$ is irreducible over $K$, and $p^m \leq p$. So $y^p \in K$ for all $y \in L$. Hence $L \subseteq K^{1/p}$, the field of all $p$-th roots of elements of $K$.

Each element of $\mathbb{F}_q$ is a $p$-th power. So $(\sum a_it^i)^{1/p} = \sum a_i^{1/p}(\sqrt[p]t)^i$, and $K^{1/p} = \mathbb{F}_q((\sqrt[p]t))$. This field has the degree $p$ over $K$, because $x^p - t$ is an Eisenstein polynomial. So $L = K^{1/p}$.
:::

A perfect field has no inseparable extension, and $K$ comes as near to this as an imperfect field can. The new field is again a field of Laurent series over $\mathbb{F}_q$.

## The cyclic extensions

For $y \in \bar K$ we write $\wp(y) = y^p - y$. In characteristic $p$ this is a homomorphism of additive groups with the kernel $\mathbb{F}_p$. By @prop:kumm-artin-schreier the cyclic extensions of $K$ of degree $p$ are the fields $K(y)$ with $\wp(y) = a$, where $a \in K$ is not in $\wp(K)$. The element $y + b$ with $b \in K$ generates the same field and belongs to $a + \wp(b)$. So we look for a simple representative in each class of $K/\wp(K)$.

We fix an element $c_0 \in \mathbb{F}_q$ with $\operatorname{Tr}_{\mathbb{F}_q/\mathbb{F}_p}(c_0) = 1$. For $q = p$ we take $c_0 = 1$. An element of $K$ is called *reduced* if it has the form
$$ a = jc_0 + \sum_{m > 0,\ p \nmid m} a_mt^{-m} , \qquad 0 \leq j < p , \quad a_m \in \mathbb{F}_q , $$ {#eq:lpos-reduced}
with finitely many $a_m \neq 0$.

::: theorem thm:lpos-artin-schreier (Cyclic extensions of degree $p$) {lean="none: Mathlib has no Artin-Schreier theory for Laurent series fields"}
Let $K = \mathbb{F}_q((t))$.

1. Each class of $K/\wp(K)$ contains exactly one reduced element.
2. For reduced elements $a, b \neq 0$ the equations $y^p - y = a$ and $y^p - y = b$ give the same field exactly if $b = ia$ for some $i \in \mathbb{F}_p^\times$.
3. Let $a \neq 0$ be reduced and $L = K(y)$ with $y^p - y = a$. If $a = jc_0$, then $L/K$ is unramified. If $a$ has a pole of order $m > 0$, then $L/K$ is totally ramified with the only break $m$, and
$$ d(L/K) = (p - 1)(m + 1) . $$ {#eq:lpos-different}
:::

::: proof
*Part 1, existence.* We remove terms of $a = \sum_{i \geq -N} a_it^i$ from left to right.

- Let $m > 0$ and $a_{-pm} \neq 0$. We choose $c \in \mathbb{F}_q$ with $c^p = a_{-pm}$. Then $a - \wp(ct^{-m})$ has the term $ct^{-m}$ in the place of $a_{-pm}t^{-pm}$. The other terms do not change. After finitely many steps no pole term has an order that is divisible by $p$.
- The part $b = \sum_{i > 0} a_it^i$ is in $\wp(K)$. For $z = -\sum_{n \geq 0} b^{p^n}$ converges, because $v_K(b^{p^n}) \geq p^n$, and $\wp(z) = -\sum_{n \geq 1} b^{p^n} + \sum_{n \geq 0} b^{p^n} = b$.
- Let $j$ be the trace of $a_0$. Then $a_0 - jc_0$ has the trace $0$. By the additive form of Hilbert's Theorem 90 (@thm:kumm-hilbert90) it is $z - z^p$ for some $z \in \mathbb{F}_q$, and so it is $\wp(-z)$.

*Part 1, uniqueness.* The difference of two reduced elements has the form $b = jc_0 + \sum b_mt^{-m}$ with $p \nmid m$, where $j$ is a whole number. Suppose that $b = \wp(y)$ with $y \in K$. If $v_K(y) < 0$, then $v_K(b) = p\,v_K(y)$ is negative and divisible by $p$. But $b$ has no pole of such an order. So $v_K(y) \geq 0$, and $b = jc_0$. Let $\bar y$ be the class of $y$ in $\mathbb{F}_q$. Then $jc_0 = \bar y^p - \bar y$ has the trace $0$. So $p \mid j$ and $b = 0$.

*Part 2.* By part 1 a reduced element $a \neq 0$ is not in $\wp(K)$, so $K(y)$ is cyclic of degree $p$ by @prop:kumm-artin-schreier. If $b = ia$, then $iy$ is a root of $x^p - x - b$. Now let $L = K(y) = K(z)$ with $\wp(y) = a$ and $\wp(z) = b$. Let $\sigma$ be the automorphism with $\sigma(y) = y + 1$. Then $\sigma(z) = z + i$ with $i \in \mathbb{F}_p$, and $i \neq 0$ because $z \notin K$. So $z - iy$ is fixed by $\sigma$ and lies in $K$, and $b - ia = \wp(z - iy)$. The element $ia$ is equivalent to a reduced element with the pole terms $ia_mt^{-m}$ and the constant $(ij \bmod p)c_0$. In characteristic $p$ this is $ia$ itself. By uniqueness $b = ia$.

*Part 3.* Let $a = jc_0$. Its trace is not $0$, so $x^p - x - a$ has no root in $\mathbb{F}_q$. By @prop:kumm-artin-schreier it is irreducible over $\mathbb{F}_q$. The class of $y$ is a root of it, and so the residue degree is $p$ with a separable residue extension.

Let $a$ have a pole of order $m > 0$, and let $e = e(L/K)$. Then $v_L(y) < 0$, and $p\,v_L(y) = v_L(a) = -em$. Since $p \nmid m$, we get $p \mid e$. So $e = p$ and $v_L(y) = -m$. There are whole numbers $r$ and $s$ with $-mr + ps = 1$, and $\Pi = y^rt^s$ is a uniformizer. Let $\sigma(y) = y + i$ with $i \in \mathbb{F}_p^\times$. Then
$$ \frac{\sigma(\Pi)}\Pi = \Bigl( 1 + \frac iy \Bigr)^r = 1 + \frac{ri}y + \cdots , $$ {#eq:lpos-break}
and the next terms are divisible by $y^{-2}$. Further $p \nmid r$, since $-mr \equiv 1 \pmod p$. So $\frac{\sigma(\Pi)}\Pi$ is in $U_L^{(m)}$ and not in $U_L^{(m + 1)}$. By part 6 of @prop:lrmg-lower each $\sigma \neq 1$ is in $G_m$ and not in $G_{m + 1}$. So $m$ is the only break. Hilbert's formula (@thm:ldif-hilbert) has $m + 1$ terms $p - 1$, and this is @eq:lpos-different.
:::

::: example ex:lpos-three-right-sides (Three right sides)
Let $K = \mathbb{F}_2((t))$. The elements $t^{-1}$ and $t^{-3}$ are reduced. So $y^2 + y = t^{-1}$ has the break $1$ and the exponent $2$, and $y^2 + y = t^{-3}$ has the break $3$ and the exponent $4$. The element $t^{-2}$ is not reduced. We have $\wp(t^{-1}) = t^{-2} + t^{-1}$, so $t^{-2}$ is equivalent to $t^{-1}$. The equation $y^2 + y = t^{-2}$ gives the first field again, with $y + t^{-1}$ in the place of $y$. A longer reduction is in @fig:lpos-reduction.
:::

::: figure fig:lpos-reduction {fig=t5-lpos-reduction width=0.95}
The reduction of $a = t^{-6} + t^{-4} + t^{-1} + 1$ over $\mathbb{F}_2$. In each step a pole term of even order moves to half its order. Two equal terms cancel. The result is $t^{-3} + 1$. So the break is $3$, although $a$ has a pole of order $6$.
:::

::: pitfall pit:lpos-break (The order of the pole is not the break)
The order of the pole of $a$ is the break only if it is prime to $p$. For $a = t^{-p^2}$ the reduced element is $t^{-1}$, and the break is $1$. Over a residue field that is not perfect, the coefficient $a_{-pm}$ may have no $p$-th root. Then the reduction stops earlier, and the theorem is false.
:::

::: corollary cor:lpos-infinitely-many (Infinitely many extensions) {lean="none: the proof needs the classification of Artin-Schreier extensions, which this library has not stated yet"}
The field $K$ has infinitely many cyclic extensions of degree $p$ in $\bar K$. For each $m \geq 1$ with $p \nmid m$ there is one with the break $m$.
:::

::: proof
The element $t^{-m}$ is reduced, and different $m$ give different breaks.
:::

Over a finite extension $K$ of $\mathbb{Q}_p$ this cannot happen. Let $L/K$ be totally ramified and cyclic of degree $p$ with the break $m$. By Hilbert's formula and the bound of @thm:ldif-exponent
$$ (p - 1)(m + 1) = d(L/K) \leq p - 1 + v_L(p) = p - 1 + pe_K , \qquad \text{so} \qquad m \leq \frac{p\,e_K}{p - 1} . $$ {#eq:lpos-break-bound}
For $K = \mathbb{Q}_p$ and odd $p$ only $m = 1$ is left, and for $K = \mathbb{Q}_2$ the breaks are $1$ and $2$. If $e_K$ grows, the bound goes to infinity. In characteristic $p$ we have $e_K = v_K(p) = \infty$, and there is no bound. In @fig:lpos-breaks both cases are side by side.

::: figure fig:lpos-breaks {fig=t5-lpos-breaks width=0.95}
The breaks of the totally ramified cyclic extensions of degree $p$, for $p = 2$, $3$ and $5$. The filled squares are the breaks over $\mathbb{Q}_p$, and the open circles the breaks over $\mathbb{F}_p((t))$. The circles go on without end and leave out the multiples of $p$. The break $2$ for $\mathbb{Q}_2$ is a multiple of $p$.
:::

The same equations over the global field $F = \mathbb{F}_q(t)$ also behave in a new way. The extension of $F$ by $y^p - y = t$ is unramified at each $P$, because modulo $P$ the polynomial $x^p - x - t$ has the derivative $-1$ and no double root. At $\infty$ the element $t = (1/t)^{-1}$ is reduced, and the break is $1$. So one place is enough for a ramified extension, and with $y^p - y = t^m$ and $p \nmid m$ there are infinitely many extensions of degree $p$ that are ramified only at $\infty$. For number fields @thm:ldif-finite excludes this.

::: check chk:lpos-artin-schreier
1. Bring $t^{-9} + t^{-3} + 2$ over $\mathbb{F}_3((t))$ into its reduced form. What are the break and the exponent of the different?
2. How many cyclic extensions of degree $3$ of $\mathbb{F}_3((t))$ have a break $m \leq 2$? Count the unramified one too.
3. Is the extension of $\mathbb{F}_p((t))$ by $y^p - y = t^{-1} + t$ equal to the one by $y^p - y = t^{-1}$?
:::
