---
title: Codes for sets
---

Chapter 1 added imaginary elements, the classes of definable equivalence relations, to each structure (@def:mstr-eq). A structure eliminates imaginaries if each class has a code, a real tuple that determines it and that it determines (@def:mstr-elimination-imaginaries). @ex:mstr-codes-field coded a pair $\{a, b\}$ of field elements by $(a + b, ab)$. This section codes each finite set of points, and then each imaginary element of an algebraically closed field.

## Finite sets

For $x \in K^n$ and new variables $u = (u_1, \dots, u_n)$ write $x \cdot u = x_1 u_1 + \dots + x_n u_n$. For a finite set $F \subseteq K^n$ with $k$ elements let
$$ G_F(t, u) = \prod_{a \in F} (t - a \cdot u) \in K[t, u_1, \dots, u_n] . $$
This polynomial is homogeneous of degree $k$, and it is monic of degree $k$ in $t$. Fix a list of the monomials of degree $k$ in $t, u_1, \dots, u_n$ other than $t^k$. Let $d_F$ be the tuple of the coefficients of $G_F$ at these monomials. For a tuple $w$ of the same length let $W_w$ be $t^k$ plus the sum of the monomials of the list with the coefficients $w$.

Let $\psi_{n, k}(x, w)$ say that $W_w(x \cdot u, u) = 0$ as a polynomial in $u$. When we expand $W_w(x \cdot u, u)$, each coefficient is an integer polynomial in $x$ and $w$. So $\psi_{n, k}$ is a conjunction of equations without parameters.

::: lemma lem:acfm-finite-sets (Codes for finite sets)
Let $K$ be a field, and let $F \subseteq K^n$ have $k$ elements.

1. For each $w$ the set $\psi_{n, k}(K, w)$ has at most $k$ elements.
2. $\psi_{n, k}(K, d_F) = F$, and $d_F$ is the only $w$ with $\psi_{n, k}(K, w) \supseteq F$.
3. Let $E$ relate two $k$-tuples of points of $K^n$ if they have the same set of entries and both have $k$ different entries, or if neither has $k$ different entries. Then $d_F$ is a code of the class of each list of the points of $F$.
:::

::: proof
By the factor theorem over the ring $K[u]$ (@prop:pring-factor-theorem), $\psi_{n, k}(x, w)$ holds if and only if $t - x \cdot u$ divides $W_w$ in $K[u][t]$. The ring $K[u]$ is a domain (@prop:pring-several-domain), and $x \cdot u \neq y \cdot u$ for $x \neq y$.

Let $y_1, \dots, y_j$ be different points of $\psi_{n, k}(K, w)$. We show by induction on $i \leq j$ that $W_w = (t - y_1 \cdot u) \cdots (t - y_i \cdot u) V_i$ for a polynomial $V_i$ that is monic of degree $k - i$ in $t$. For $i = 0$ take $V_0 = W_w$. Let $W_w = (t - y_1 \cdot u) \cdots (t - y_i \cdot u) V_i$ and put $t = y_{i + 1} \cdot u$. The left side becomes $0$, and the first $i$ factors become nonzero elements of $K[u]$. So $V_i(y_{i + 1} \cdot u, u) = 0$, and $t - y_{i + 1} \cdot u$ divides $V_i$ with a monic quotient $V_{i + 1}$.

1. A monic polynomial in $t$ has a degree $k - j \geq 0$, so $j \leq k$.
2. For $a \in F$ the polynomial $t - a \cdot u$ divides $W_{d_F} = G_F$. For $x \notin F$, $G_F(x \cdot u, u) = \prod_{a \in F} (x - a) \cdot u \neq 0$, since each factor is nonzero in the domain $K[u]$. So $\psi_{n, k}(K, d_F) = F$. If $\psi_{n, k}(K, w) \supseteq F$, take the $y_i$ to be the $k$ points of $F$. Then $W_w = G_F V_k$ with $V_k$ monic of degree $0$ in $t$, so $V_k = 1$ and $w = d_F$.
3. The relation $E$ is an equivalence relation without parameters, and the class $X$ of a list of $F$ is the set of all $k$-tuples of different points of $F$. Let $\psi'(x_1, \dots, x_k, w)$ be $\bigwedge_i \psi_{n, k}(x_i, w) \wedge \bigwedge_{i < j} x_i \neq x_j$. By part 2, $\psi'(K, d_F) = X$. If $\psi'(K, w) = X$, then $\psi_{n, k}(K, w) \supseteq F$, so $w = d_F$. So $d_F$ is a code by @lem:mstr-codes.
:::

::: example ex:acfm-code (Codes of two and three points)
For $F = \{(0, 1), (1, 0)\}$ in $K^2$ we get $G_F = (t - u_2)(t - u_1) = t^2 - t u_1 - t u_2 + u_1 u_2$.

For $F = \{(0, 1), (1, 0), (1, 1)\}$ in $K^2$,
$$ G_F = t^3 - 2 t^2 u_1 - 2 t^2 u_2 + t u_1^2 + 3 t u_1 u_2 + t u_2^2 - u_1^2 u_2 - u_1 u_2^2 . $$
The code lists these coefficients, with $0$ at the monomials $u_1^3$ and $u_2^3$. For one variable the code of $\{a_1, \dots, a_k\}$ is the tuple of the coefficients of $\prod_i (t - a_i u_1)$. These are the values of the elementary symmetric polynomials, up to sign, so for $k = 2$ we get back $(a + b, ab)$ of @ex:mstr-codes-field.
:::

@fig:acfm-code shows the example.

::: figure fig:acfm-code {fig=f8-acfm-code width=0.95}
Left: the set of three points of @ex:acfm-code. Right: for each point $a$, the factor $t - a \cdot u$ is $0$ on a plane in the space of $(u_1, u_2, t)$; the picture shows its line at $u_2 = 1$, which is $t = a_1 u_1 + a_2$. The code is the polynomial that is $0$ on the three planes. The picture leaves out the other slices and the complex points.
:::

## All imaginaries

The step from finite sets to all imaginary elements needs one more lemma. In it, $\operatorname{acl}$ is the algebraic closure in $K^{\mathrm{eq}}$. The rules 2 and 4 of @prop:mstr-closure-rules hold in each structure, so they hold in $K^{\mathrm{eq}}$.

::: lemma lem:acfm-algebraic-point (A point over the algebraic closure)
Let $K$ be an algebraically closed field, let $B$ be a set of elements of $K^{\mathrm{eq}}$, and let $X \subseteq K^n$ be a nonempty set that is definable over $B$ in $K^{\mathrm{eq}}$. Then $X$ has a point with all entries in $\operatorname{acl}(B)$.
:::

::: proof
We use induction on $n$. Let $n = 1$. A formula over $B$ uses finitely many imaginary elements $\pi_{E_i}(c_i)$. By @prop:mstr-eq-formulas, $X$ is definable in $K$ with the real tuples $c_i$ as parameters. So $X$ is finite or cofinite by @cor:acfm-line. If $X$ is finite, all its points are in $\operatorname{acl}(B)$. If $X$ is cofinite, we use the set $Q$ of the elements of $K$ that are algebraic over the prime field. It is an algebraically closed field (@prop:aclo-qbar-closed), so it is infinite by Section 5.2. By @thm:acfm-closure, $Q = \operatorname{acl}^{K}(\emptyset)$. An $\mathcal{L}$-formula with its quantifiers restricted to $P$ defines in $K^{\mathrm{eq}}$ the same set as in $K$, so $Q \subseteq \operatorname{acl}(\emptyset) \subseteq \operatorname{acl}(B)$ by rule 2. The cofinite set $X$ meets the infinite set $Q$.

Let $n \geq 2$. The set $X_1$ of the first entries of the points of $X$ is nonempty and definable over $B$. By the case $n = 1$ it contains some $a_1 \in \operatorname{acl}(B)$. The set $\{ y \in K^{n - 1} : (a_1, y) \in X \}$ is nonempty and definable over $B \cup \{a_1\}$. By induction it has a point $y$ with entries in $\operatorname{acl}(B \cup \{a_1\})$. By rules 2 and 4 this set is contained in $\operatorname{acl}(\operatorname{acl}(B)) = \operatorname{acl}(B)$. So $(a_1, y)$ is the point we need.
:::

::: theorem thm:acfm-imaginaries (Elimination of imaginaries)
The theory $\operatorname{ACF}$ has elimination of imaginaries.
:::

::: proof
Let $K \models \operatorname{ACF}$, and let $e = a / E$ be an imaginary element, with $E$ on $n$-tuples. The class $X$ of $a$ is defined over $e$ by $\pi_E(x) = e$. By @lem:acfm-algebraic-point there is $b \in X$ with all entries in $\operatorname{acl}(e)$. For each $j$ choose a finite set $S_j \subseteq K$ that is definable over $e$ and contains $b_j$. Then $F = (S_1 \times \dots \times S_n) \cap X$ is finite, contains $b$, and is defined over $e$ by a formula $\chi(x, e)$. Let $k = \lvert F \rvert$ and $d = d_F$.

By part 2 of @lem:acfm-finite-sets, $d$ is the only real tuple $w$ such that $\psi_{n, k}(x, w) \leftrightarrow \chi(x, e)$ for all real $x$. So each entry of $d$ is in $\operatorname{dcl}(e)$. Since $\emptyset \neq F \subseteq X$, the element $e$ is the only $z$ with $\exists x \, (\psi_{n, k}(x, d) \wedge \pi_E(x) = z)$. So $e \in \operatorname{dcl}(d)$, and $d$ is a code of $e$.
:::

The proof does not code $X$ itself, which can be infinite. It finds a finite set over $e$ inside $X$, and $e$ is the class of each of its points. Elimination enters through @cor:acfm-line. The inclusion $Q \subseteq \operatorname{acl}(\emptyset)$ only counts roots.

::: example ex:acfm-imaginary-square (A class with no point over its code)
Let the characteristic of $K$ be other than $2$, and let $x \mathrel{E} y$ say $x^2 = y^2$. For $a \neq 0$ the class of $a$ is $\{a, -a\}$, and the proof gives $G_F = t^2 - a^2 u_1^2$ with the code $(0, -a^2)$. In $\mathbb{C}$ with $a = i$ the code is $(0, 1)$, which is in $\operatorname{dcl}(\emptyset)$, and $\pm i$ are not. So the class need not have a point in $\operatorname{dcl}(e)$, and the proof must use $\operatorname{acl}(e)$.
:::

::: check chk:acfm-imaginaries
1. Compute $d_F$ for $F = \{(1, 2), (3, 4)\}$ in $K^2$, with the monomials $t u_1, t u_2, u_1^2, u_1 u_2, u_2^2$.
2. In $\mathbb{C}$ let $(x_1, x_2) \mathrel{E} (y_1, y_2)$ say $x_1 - x_2 = y_1 - y_2$. Give a code of the class of $(a_1, a_2)$ without the general proof.
3. Where does the proof of @lem:acfm-algebraic-point use that $K$ is algebraically closed?
:::
