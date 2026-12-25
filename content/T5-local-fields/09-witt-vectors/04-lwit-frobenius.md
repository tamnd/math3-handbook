---
title: Frobenius and Verschiebung
---

The ghost components of $x$ form a sequence. What happens if we shift it by one place? A shift to the right and a shift to the left both come from operations on $W(A)$.

::: definition def:lwit-verschiebung (Verschiebung)
The **Verschiebung** is the map
$$ V: W(A) \to W(A) , \qquad V(x_0, x_1, x_2, \ldots) = (0, x_0, x_1, \ldots) . $$ {#eq:lwit-verschiebung}
:::

::: lean def:lwit-verschiebung
:::

The word is German for "shift". We have
$$ w_0(Vx) = 0 , \qquad w_n(Vx) = \sum_{i = 1}^{n} p^ix_{i - 1}^{p^{n - i}} = p\,w_{n - 1}(x) \quad (n \geq 1) . $$ {#eq:lwit-ghost-v}
For the shift to the left we need polynomials $f_n$ with $w_n(f_0, \dots, f_n) = w_{n + 1}(X_0, \dots, X_{n + 1})$.

::: lemma lem:lwit-frobenius (The polynomials of Frobenius) {lean="none: Mathlib has the Frobenius polynomials, but not their uniqueness and their first terms"}
There is exactly one sequence of polynomials $f_n \in \mathbb{Z}[X_0, \dots, X_{n + 1}]$, $n \geq 0$, with
$$ w_n(f_0, \dots, f_n) = w_{n + 1}(X_0, \dots, X_{n + 1}) \qquad \text{for all } n \geq 0 . $$ {#eq:lwit-frobenius-polynomials}
We have $f_0 = X_0^p + pX_1$, and $f_n \equiv X_n^p \pmod p$ for all $n$.
:::

::: proof
Let $R = \mathbb{Z}[X_0, X_1, \ldots]$ with the homomorphism $\varphi$, $\varphi(X_i) = X_i^p$. For $u_n = w_{n + 1}(X_0, \dots, X_{n + 1})$ the recursion @eq:lwit-recursion gives $u_n \equiv \varphi(u_{n - 1})$ modulo $p^{n + 1}$, so also modulo $p^n$. Hence @lem:lwit-dwork gives the $f_n$. As in @thm:lwit-integral only $X_0, \dots, X_{n + 1}$ occur in $f_n$.

By @eq:lwit-recursion, $w_n(f_0, \dots, f_n) = w_{n + 1}(X_0, \dots, X_{n + 1}) \equiv w_n(X_0^p, \dots, X_n^p)$ modulo $p^{n + 1}$. Suppose that $f_i \equiv X_i^p$ modulo $p$ for $i < n$. Then $p^if_i^{p^{n - i}} \equiv p^i(X_i^p)^{p^{n - i}}$ modulo $p^{n + 1}$ for $i < n$ by @lem:lwit-congruence. The remaining terms give $p^nf_n \equiv p^nX_n^p$ modulo $p^{n + 1}$, and so $f_n \equiv X_n^p$ modulo $p$.
:::

The map $F: W(A) \to W(A)$ with $F(x) = (f_0(x), f_1(x), \ldots)$ is called the *Frobenius* of $W(A)$. So $w_n(Fx) = w_{n + 1}(x)$. For $a \in A$ we write
$$ [a] = (a, 0, 0, \ldots) \in W(A) , \qquad w_n([a]) = a^{p^n} . $$ {#eq:lwit-teichmuller}
Later we will see that for $W(\mathbb{F}_p) = \mathbb{Z}_p$ this is the Teichmüller representative.

::: proposition prop:lwit-frobenius (Rules for F, V and [a]) {lean="none: this library has stated only two of the rules in part 2"}
Let $A$ be a ring, $x, y \in W(A)$ and $a, b \in A$.

1. $F$ is a ring homomorphism, and $V$ is a homomorphism of additive groups. Both commute with $W(h)$ for each homomorphism $h$ of rings.
2. $F(Vx) = px$, and $V(F(x)y) = x\,V(y)$, and $V(x)V(y) = p\,V(xy)$.
3. $[ab] = [a][b]$ and $F([a]) = [a^p]$, and $[a]\,(x_0, x_1, x_2, \ldots) = (ax_0, \, a^px_1, \, a^{p^2}x_2, \ldots)$.
4. For each $n \geq 1$ we have $x = (x_0, \dots, x_{n - 1}, 0, 0, \ldots) + V^n(x_n, x_{n + 1}, \ldots)$, and
$$ x = [x_0] + V[x_1] + \dots + V^{n - 1}[x_{n - 1}] + V^n(x_n, x_{n + 1}, \ldots) . $$ {#eq:lwit-expansion}
5. Let $pA = 0$. Then $F(x) = (x_0^p, x_1^p, x_2^p, \ldots)$, and $FV = VF = p$. So
$$ px = (0, x_0^p, x_1^p, x_2^p, \ldots) . $$ {#eq:lwit-times-p}
:::

::: proof
The maps $F$ and $V$ are given by polynomials with whole coefficients in the components, so they commute with $W(h)$. As in the proof of @thm:lwit-ring it is enough to prove parts 1 to 4 for a polynomial ring $A$ over $\mathbb{Z}$, where the components of $x$ and $y$ and the elements $a, b$ are variables. There $w$ is injective, and we compare the ghost components of both sides.

For $F$ we have $w_n(Fx) = w_{n + 1}(x)$, and $w_{n + 1}$ is a homomorphism. For $V$ see @eq:lwit-ghost-v: the right side is additive in $x$. This gives part 1.

In part 2, $w_n(FVx) = w_{n + 1}(Vx) = p\,w_n(x)$. The ghost components of $V(F(x)y)$ and of $x\,V(y)$ are $0$ for $n = 0$, and for $n \geq 1$ both are $p\,w_n(x)w_{n - 1}(y)$. With $Vx$ in place of $x$ we obtain $V(x)V(y) = V(F(Vx)y) = V(pxy) = p\,V(xy)$.

In part 3, $w_n([a][b]) = a^{p^n}b^{p^n}$ and $w_n(F[a]) = a^{p^{n + 1}}$. The last formula holds since
$$ a^{p^n}\sum_{i = 0}^{n} p^ix_i^{p^{n - i}} = \sum_{i = 0}^{n} p^i\big(a^{p^i}x_i\big)^{p^{n - i}} . $$

In part 4 let $x'$ be the first and $V^nx''$ the second vector. For $m < n$ we have $w_m(x') = w_m(x)$ and $w_m(V^nx'') = 0$. For $m \geq n$ we have $w_m(x') = \sum_{i < n} p^ix_i^{p^{m - i}}$ and $w_m(V^nx'') = p^nw_{m - n}(x'') = \sum_{i = n}^{m} p^ix_i^{p^{m - i}}$. The sum is $w_m(x)$. We apply this with $n = 1$ again and again and obtain @eq:lwit-expansion.

In part 5 the formula for $F$ follows from $f_n \equiv X_n^p$ modulo $p$. The vectors $F(Vx)$ and $V(Fx)$ both have the components $0, x_0^p, x_1^p, \ldots$, and by part 2 they are $px$.
:::

@fig:lwit-frobenius shows the two maps on the components in characteristic $p$.

::: figure fig:lwit-frobenius {fig=t5-lwit-frobenius width=0.95}
The maps for a ring with $pA = 0$. Left: $V$ moves each component one place to the right and puts $0$ in the first place. Middle: $F$ raises each component to the $p$-th power and keeps its place. Right: both together, in any order, are the multiplication by $p$.
:::

::: example ex:lwit-two-minus-one (The vectors 2 and -1 over $\mathbb{F}_2$)
In $W(\mathbb{F}_2)$ the map $F$ is the identity, since $a^2 = a$ in $\mathbb{F}_2$. So @eq:lwit-times-p says that $2x = V(x)$. For $x = 1$ this is
$$ 2 = (0, 1, 0, 0, \ldots) . $$
Let $y = -1 = (y_0, y_1, \ldots)$. Then $y = 1 + 2y = [1] + V(y)$, and by part 4 of @prop:lwit-frobenius the right side is $(1, y_0, y_1, \ldots)$. We compare components: $y_0 = 1$ and $y_{i + 1} = y_i$. So
$$ -1 = (1, 1, 1, \ldots) . $$
This agrees with $-1 = 1 + 2 + 4 + \cdots$ in $\mathbb{Z}_2$. Note that $-1 \neq [-1]$ here, since $[-1] = [1] = 1$.
:::

::: pitfall pit:lwit-minus (The sign for p = 2)
For odd $p$ we have $-x = (-x_0, -x_1, \ldots)$ and $-[a] = [-a]$ in $W(A)$. For $p = 2$ both rules are false in general. In $W(\mathbb{Z})$ the ghost components of $[-1]$ are $-1, 1, 1, 1, \ldots$, and those of $-1$ are $-1, -1, -1, \ldots$
:::

::: pitfall pit:lwit-vf (When is VF = p?)
$FV = p$ holds for each ring $A$. But $VF = p$ holds only if $pA = 0$. Indeed $VF(1) = V(1) = (0, 1, 0, \ldots)$ has the first component $0$, and $p = p \cdot 1$ has the first component $w_0(p) = p$.
:::

## The ideals $V^nW(A)$

By @eq:lwit-expansion the vectors in $V^nW(A)$ are those with $x_0 = \dots = x_{n - 1} = 0$. This is the kernel of $W(A) \to W_n(A)$. So
$$ W(A) \supseteq VW(A) \supseteq V^2W(A) \supseteq \cdots , \qquad W(A)/V^nW(A) \cong W_n(A) $$ {#eq:lwit-ideals}
is a chain of ideals with intersection $0$. The quotient $V^nW(A)/V^{n + 1}W(A)$ is isomorphic to the additive group of $A$, by $V^nx \mapsto x_0$. @fig:lwit-ring shows the chain.

::: figure fig:lwit-ring {fig=t5-lwit-ring width=0.95}
The ideals $V^nW(A)$ as nested boxes for $n = 0, 1, 2, 3$. Each step has the quotient $A$ as an additive group. The brackets show the rings $W_1(A) = A$, $W_2(A)$ and $W_3(A)$ as quotients of $W(A)$.
:::

The product with $x \in W(A)$ on the quotient $V^nW(A)/V^{n + 1}W(A)$ is in general not the product with $x_0$. From $x\,V^n(y) = V^n(F^n(x)y)$ we see that it is the product with $w_n(x)$, which is $x_0^{p^n}$ if $pA = 0$.

In terms of @eq:lwit-expansion each vector is $x = \sum_{i \geq 0} V^i[x_i]$. The sum is infinite, and it means that $x$ and the partial sum up to $i = n - 1$ differ by an element of $V^nW(A)$ for each $n$.

::: check chk:lwit-frobenius
1. Compute $V(1)$, $V(1)^2$ and $pV(1)$ in $W(\mathbb{F}_p)$.
2. Let $p = 3$. Find the components of $3$ and of $9$ in $W(\mathbb{F}_3)$, and the first two components of $3$ in $W(\mathbb{Z})$.
3. Show that $V$ is injective for each $A$. When is $F$ injective if $pA = 0$?
:::
