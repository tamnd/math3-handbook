---
title: Operators with a domain
---

The derivative $u \mapsto u'$ is not defined on all of $L^2(0, 1)$, and there are many reasonable subspaces on which to define it. On smooth functions with compact support in $(0, 1)$ it is one operator; on functions with $u(0) = 0$ it is another; on functions with $u(0) = u(1)$ it is a third. Section 1.5 shows that these operators have different spectra: one has no spectrum at all, one has the spectrum $2\pi i \mathbb{Z}$, and one has the whole plane. So the subspace must be part of the definition.

::: definition def:ubd-operator (Operator with a domain)
An **unbounded operator** $A$ in $\mathcal{H}$ is a subspace $D(A)$ of $\mathcal{H}$, its domain, together with a linear map $A \colon D(A) \to \mathcal{H}$. Two operators are equal when they have the same domain and agree on it. The operator is a **densely defined operator** if $D(A)$ is dense in $\mathcal{H}$.

The range is $\operatorname{ran} A = \{ A x : x \in D(A) \}$, the kernel is $\ker A = \{ x \in D(A) : A x = 0 \}$, and the graph is
$$ \Gamma(A) = \{ (x, A x) : x \in D(A) \} \subseteq \mathcal{H} \oplus \mathcal{H} . $$
An operator $B$ extends $A$, written $A \subset B$, if $D(A) \subseteq D(B)$ and $B x = A x$ for $x \in D(A)$.
:::

The word "unbounded" means "not necessarily bounded": a bounded operator on all of $\mathcal{H}$ is an unbounded operator in this sense, with $D(A) = \mathcal{H}$. From now on "operator" means an operator with a domain, and a bounded operator on all of $\mathcal{H}$ is written $T$, as in N7. The graph is that of @def:omap-closed-operator, written $\Gamma(A)$ instead of $\Gamma_A$. The space $\mathcal{H} \oplus \mathcal{H}$ is a Hilbert space with $\langle (x, y), (x', y') \rangle = \langle x, x' \rangle + \langle y, y' \rangle$. Its norm is equivalent to the norm $\lVert x \rVert + \lVert y \rVert$ of N7, so both give the same closed sets. A subspace $\Gamma \subseteq \mathcal{H} \oplus \mathcal{H}$ is the graph of an operator exactly when $(0, y) \in \Gamma$ forces $y = 0$.

## Sums, products and inverses

Operators combine on the largest subspace where the formula makes sense:
$$ D(A + B) = D(A) \cap D(B) , \qquad D(AB) = \{ x \in D(B) : B x \in D(A) \} , $$ {#eq:ubd-sum-product}
with $(A + B) x = A x + B x$ and $(AB) x = A(B x)$. For $z \in \mathbb{C}$, $z - A$ has the domain $D(A)$. If $A$ is injective, its inverse $A^{-1}$ has the domain $\operatorname{ran} A$, and $\Gamma(A^{-1})$ is $\Gamma(A)$ with the two coordinates exchanged.

The usual rules hold up to the domains. Sums are associative and commutative, and $(A + B) C = AC + BC$. But only $A(B + C) \supset AB + AC$ holds in general. For example, let $D(A) \ne \mathcal{H}$, and let $B = I$ and $C = -I$. Then $A(B + C) = A 0$ is the zero operator on all of $\mathcal{H}$, while $AB + AC$ is the zero operator on $D(A)$.

The domain of a product can be much smaller than either domain. @exr:ubd-square-domain builds a densely defined $A$ with $D(A^2) = \{0\}$. So a product of densely defined operators need not be densely defined, and Section 1.7 returns to products.

## Multiplication operators

Let $(X, \mu)$ be a measure space, and let $g \colon X \to \mathbb{C}$ be measurable. The multiplication operator $M_g$ in $L^2(X, \mu)$ is
$$ D(M_g) = \{ f \in L^2(X, \mu) : g f \in L^2(X, \mu) \} , \qquad M_g f = g f . $$ {#eq:ubd-multiplication}
For $g(x) = x$ on $\mathbb{R}$ this is the position operator, now on a larger domain than $\mathcal{S}(\mathbb{R})$. N7 treated $M_g$ for bounded $g$, defined on all of $L^2$.

::: proposition prop:ubd-multiplication-dense (Multiplication operators are densely defined)
Let $g \colon X \to \mathbb{C}$ be measurable.

1. $D(M_g)$ is dense in $L^2(X, \mu)$.
2. If $\mu$ is $\sigma$-finite, then $D(M_g) = L^2(X, \mu)$ if and only if $|g| \le C$ almost everywhere for some constant $C$.
:::

::: proof
Part 1. Let $X_n = \{ x : |g(x)| \le n \}$. For $f \in L^2$ let $f_n = f \mathbf{1}_{X_n}$. Then $|g f_n| \le n |f|$, so $f_n \in D(M_g)$. The sets $X_n$ increase to $X$, because $g$ takes finite values. So $|f - f_n|^2 = |f|^2 \mathbf{1}_{X \setminus X_n}$ tends to $0$ at every point and is at most $|f|^2$. By dominated convergence (@thm:mct-dominated), $\lVert f - f_n \rVert_2 \to 0$.

Part 2. If $|g| \le C$ almost everywhere, then $\lVert g f \rVert_2 \le C \lVert f \rVert_2$ for every $f$, and $D(M_g) = L^2$. Suppose that there is no such $C$. Then $\mu \{ |g| > n \} > 0$ for every $n$, so the sets $E_n = \{ n \le |g| < n + 1 \}$ have positive measure for infinitely many $n$, say $n_1 < n_2 < \cdots$. Since $\mu$ is $\sigma$-finite, each $E_{n_k}$ contains a set $F_k$ with $0 < \mu(F_k) < \infty$. Let
$$ f = \sum_{k=1}^{\infty} \frac{1}{k} \frac{\mathbf{1}_{F_k}}{\mu(F_k)^{1/2}} . $$
The sets $F_k$ are disjoint, so $\lVert f \rVert_2^2 = \sum_k k^{-2} < \infty$, while $\lVert g f \rVert_2^2 \ge \sum_k n_k^2 k^{-2} \ge \sum_k 1 = \infty$. So $f \notin D(M_g)$.
:::

For $g(x) = x$ on $\mathbb{R}$, $D(M_x)$ contains $\mathcal{S}(\mathbb{R})$ and also functions such as $(1 + x^2)^{-1}$, but not $(1 + x^2)^{-1/2}$.

## The derivative on four domains

We need a space of functions on $[0, 1]$ with a derivative in $L^2$. Absolutely continuous functions (@def:ldiff-absolutely-continuous) are the right class. A complex function is absolutely continuous when its real and imaginary parts are.

::: example ex:ubd-sobolev-interval
The Sobolev space $H^1(0, 1)$ is the set of $u \in L^2(0, 1)$ that agree almost everywhere with an absolutely continuous function, again called $u$, whose derivative $u'$ lies in $L^2(0, 1)$. The continuous representative is unique, so $u(0)$ and $u(1)$ have a meaning. By @thm:ldiff-ftc,
$$ u(x) = u(0) + \int_0^x u'(t) \, dt \qquad (0 \le x \le 1) . $$ {#eq:ubd-ftc}
Conversely, for every $v \in L^2(0, 1)$ and $c \in \mathbb{C}$ the function $c + \int_0^x v$ lies in $H^1(0, 1)$ with derivative $v$.
:::

On $L^2(0, 1)$ define four operators, all with $A u = u'$:
$$ \begin{aligned} D(A_c) &= C_c^\infty(0, 1) , & D(A_0) &= \{ u \in H^1(0, 1) : u(0) = 0 \} , \\ D(A_{per}) &= \{ u \in H^1(0, 1) : u(0) = u(1) \} , & D(A_{max}) &= H^1(0, 1) . \end{aligned} $$ {#eq:ubd-four-domains}
Here $C_c^\infty(0, 1)$ is the space of smooth functions whose support is a compact subset of $(0, 1)$. Then $A_c \subset A_0 \subset A_{max}$ and $A_c \subset A_{per} \subset A_{max}$, and no other inclusion holds (@fig:ubd-domains).

::: figure fig:ubd-domains {fig=n12-ubd-domains width=0.85}
The four domains of the derivative in $L^2(0, 1)$. $H^1(0, 1)$ contains the two subspaces given by $u(0) = 0$ and by $u(0) = u(1)$, and both contain $C_c^\infty(0, 1)$, where $u$ vanishes near both ends. Each region shows a typical function of the domain.
:::

::: example ex:ubd-dense-domains
All four operators are densely defined. It is enough to show that $C_c^\infty(0, 1)$ is dense in $L^2(0, 1)$. Let $f \in L^2(0, 1)$ and $\varepsilon > 0$. By dominated convergence there is $\delta > 0$ with $\lVert f - f \mathbf{1}_{[\delta, 1 - \delta]} \rVert_2 < \varepsilon$. Let $\tilde f = f \mathbf{1}_{[\delta, 1 - \delta]}$, extended by $0$ to $\mathbb{R}$. By @prop:ftr-schwartz-dense there is $\varphi \in C_c^\infty(\mathbb{R})$ with $\lVert \varphi - \tilde f \rVert_2 < \varepsilon$. Let $\chi \in C_c^\infty(0, 1)$ satisfy $0 \le \chi \le 1$ and $\chi = 1$ on $[\delta, 1 - \delta]$. Then $\chi \varphi \in C_c^\infty(0, 1)$ and $\chi \tilde f = \tilde f$, so
$$ \lVert \chi \varphi - f \rVert_2 \le \lVert \chi (\varphi - \tilde f) \rVert_2 + \lVert \tilde f - f \rVert_2 < 2 \varepsilon . $$
:::

The four operators have the same formula and different properties. $A_{max}$ has a large kernel, the constants, and so does $A_{per}$; $A_0$ and $A_c$ are injective, because a function with $u' = 0$ and $u(0) = 0$ vanishes. The range of $A_0$ is all of $L^2(0, 1)$: given $f$, the function $u(x) = \int_0^x f$ lies in $D(A_0)$ and $u' = f$. The range of $A_c$ is not: by @eq:ubd-ftc every $u' \in \operatorname{ran} A_c$ has $\int_0^1 u' = u(1) - u(0) = 0$.

::: pitfall
"The operator $d/dx$" is not an operator until the domain is given. A statement such as "$d/dx$ is injective" is true for $A_0$ and false for $A_{max}$. Each example in this book names its domain.
:::

::: check chk:ubd-domains
1. Let $A$ and $B$ be operators. Show that $\Gamma(A) \subseteq \Gamma(B)$ if and only if $A \subset B$.
2. For which real $s$ is $(1 + x^2)^{-s}$ in $D(M_x)$ on $L^2(\mathbb{R})$?
3. Is $u(x) = \sqrt{x}$ in $H^1(0, 1)$? Is $x^{3/4}$?
:::
