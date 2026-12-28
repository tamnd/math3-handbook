---
title: Flat families
---

## The criterion

A closed subscheme $X \subseteq \mathbb{P}^n_T$ is a family of closed subschemes $X_t \subseteq \mathbb{P}^n_{\kappa(t)}$, one for each point $t$ of $T$. In a flat family over a connected base all $X_t$ have the same Hilbert polynomial (@cor:cohb-hilbert). Over an integral base the converse holds. This is the statement of @thm:flt-hilbert-polynomial, which had no proof in A7.

Two examples show what the polynomial sees.

::: example ex:hpol-extra-line (A plane with an extra line)
Let $T = \mathbb{A}^2_k$ with the coordinates $t_1, t_2$, and let $X \subset \mathbb{P}^1_T$ be given by $t_1y_1 = t_2y_0$, where $y_0, y_1$ are the coordinates of $\mathbb{P}^1$. For $t \neq (0, 0)$ the fibre is the point $(t_1 : t_2)$, with the polynomial $1$. For $t = (0, 0)$ the equation is $0 = 0$, and the fibre is the whole line $\mathbb{P}^1$, with the polynomial $m + 1$. So $X$ is a plane in which the origin is replaced by a line. It is integral and maps onto $T$, but by @cor:cohb-hilbert it is not flat over $T$.
:::

::: example ex:hpol-two-points (Two points that come together)
Let $k$ be a field, $T = \mathbb{A}^1_k$ with the coordinate $a$, and let $(\alpha : \beta)$ be a $k$-point of $\mathbb{P}^1$. For $a \neq 0$ let $X_a \subset \mathbb{P}^2_k$ consist of the points $(0 : 0 : 1)$ and $(a\alpha : a\beta : 1)$. We take $\alpha = 1$; the case $\beta = 1$ is the same with $x$ and $y$ exchanged. Let $X \subset \mathbb{P}^2_T$ be defined by
$$ y - \beta x = 0 , \qquad x(x - az) = 0 . $$
For $a \neq 0$ these are the two points. For $a = 0$ we get $y = \beta x$, $x^2 = 0$. Every fibre is a scheme on a line, given there by one form of degree $2$, and it has the polynomial $2$. The theorem below shows that $X$ is flat. So the limit is a point of length $2$ on the line of direction $(1 : \beta)$. Its set of points does not depend on $\beta$, but the scheme does.
:::

::: theorem thm:hpol-flat (Flatness and Hilbert polynomials) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $T$ be an integral Noetherian scheme and $\mathcal{F}$ a coherent sheaf on $\mathbb{P}^n_T$. For $t \in T$ let $\mathcal{F}_t$ be the restriction of $\mathcal{F}$ to $\mathbb{P}^n_{\kappa(t)}$. Then $\mathcal{F}$ is flat over $T$ if and only if the Hilbert polynomial $P_{\mathcal{F}_t}$ is the same for all $t \in T$. In particular a closed subscheme $X \subseteq \mathbb{P}^n_T$ is flat over $T$ if and only if $P_{X_t}$ does not depend on $t$.
:::

The proof compares fibres with one module $H^0(\mathcal{F}(m))$ for large $m$. First we need that sections on a fibre lift, for every coherent sheaf.

::: lemma lem:hpol-fibre-sections (Sections on a closed fibre) {lean="none: the statement uses the cohomology of coherent sheaves on projective space, which this library has not stated yet"}
Let $A$ be a Noetherian ring, $\mathfrak{m}$ a maximal ideal with the residue field $\kappa$, and $\mathcal{F}$ a coherent sheaf on $\mathbb{P}^n_A$ with the restriction $\mathcal{F}_\kappa$ to $\mathbb{P}^n_\kappa$. For all large $m$ the natural map
$$ H^0(\mathbb{P}^n_A, \mathcal{F}(m)) \otimes_A \kappa \to H^0(\mathbb{P}^n_\kappa, \mathcal{F}_\kappa(m)) $$
is an isomorphism.
:::

::: proof
Let $a_1, \dots, a_s$ generate $\mathfrak{m}$. As a sheaf on $\mathbb{P}^n_A$ the restriction $\mathcal{F}_\kappa$ is $\mathcal{F}/\mathfrak{m}\mathcal{F}$. We have two exact sequences of coherent sheaves:
$$ 0 \to \mathfrak{m}\mathcal{F} \to \mathcal{F} \to \mathcal{F}_\kappa \to 0 , \qquad 0 \to \mathcal{K} \to \mathcal{F}^s \xrightarrow{(a_1, \dots, a_s)} \mathfrak{m}\mathcal{F} \to 0 . $$
By @thm:sfin-serre $H^1(\mathfrak{m}\mathcal{F}(m))$ and $H^1(\mathcal{K}(m))$ are $0$ for all large $m$. For these $m$ put $M = H^0(\mathcal{F}(m))$. Then $M \to H^0(\mathcal{F}_\kappa(m))$ is onto with the kernel $H^0(\mathfrak{m}\mathcal{F}(m))$. The map $(a_1, \dots, a_s) : M^s \to H^0(\mathfrak{m}\mathcal{F}(m))$ is onto. So the kernel is $\mathfrak{m}M$.
:::

::: proof {of=thm:hpol-flat}
If $\mathcal{F}$ is flat, then all $\chi(\mathcal{F}_t(m))$ are locally constant in $t$ by @cor:cohb-hilbert. The integral scheme $T$ is connected, so the polynomials agree.

Conversely let all polynomials be equal to $P$, and let $t \in T$. We show that $\mathcal{F}$ is flat over $T$ at the points over $t$. For this we may replace $T$ by $\operatorname{Spec} A$ with the local ring $A = \mathcal{O}_{T,t}$, a Noetherian domain. Its closed point is $t$, with the residue field $\kappa$, and its generic point has the field of fractions $K$ of $A$. The fibres are the old ones. Let $M_m = H^0(\mathbb{P}^n_A, \mathcal{F}(m))$. It is a finitely generated $A$-module (@thm:sfin-serre).

For large $m$ we have $\dim_\kappa M_m \otimes_A \kappa = h^0(\mathcal{F}_t(m)) = P(m)$ by @lem:hpol-fibre-sections and @thm:hpol-polynomial. Flat base change (@thm:cech-flat-base-change) gives $\dim_K M_m \otimes_A K = h^0(\mathcal{F}_K(m)) = P(m)$ for large $m$.

So the module $M_m$ is free: by Nakayama's lemma $P(m)$ elements generate it, and this gives a map $A^{P(m)} \to M_m$ onto. After the tensor product with $K$ both sides have the same dimension, so the map becomes an isomorphism. Its kernel is a submodule $N$ of $A^{P(m)}$ with $N \otimes_A K = 0$. Since $A$ is a domain, $N = 0$.

Let $m_0$ be such that $M_m$ is free for $m \geq m_0$. On the affine piece $U_i$ where $x_i \neq 0$ each section of $\mathcal{F}$ has the form $s/x_i^m$ with $s \in M_m$ and $m$ as large as we like. The section $s/x_i^m$ is $0$ if and only if a power of $x_i$ kills $s$ (@lem:qcoh-extend for $\mathcal{O}(1)$ and $x_i$). So $\Gamma(U_i, \mathcal{F})$ is the direct limit of the $M_m$, $m \geq m_0$, with the multiplications by $x_i$ as maps. A direct limit of flat modules is flat. So $\mathcal{F}$ is flat over $A$.
:::

The proof uses that $T$ is integral only for the free module $M_m$. If $T$ is only reduced, the same proof works. We take one $m$ that is large enough for the closed point of $\operatorname{Spec} A$ and for the finitely many minimal primes of $A$. Then the kernel $N$ is $0$ at each minimal prime, and so $N = 0$, because the reduced ring $A$ is contained in the product of its localizations at these primes. For a base with nilpotent functions the criterion is false: over $\operatorname{Spec} k[\varepsilon]/(\varepsilon^2)$ there is only one fibre and so only one polynomial (@exr:hpol-nonreduced).

## How to find a limit

Let $T$ be an integral Noetherian scheme that is regular of dimension $1$, and $o \in T$ a closed point. A closed subscheme of $\mathbb{P}^n_{T \setminus o}$ that is flat over $T \setminus o$ has exactly one closed extension to $\mathbb{P}^n_T$ that is flat over $T$ (@thm:flm-limit). Its fibre over $o$ is the [[flat-limit]]. The criterion gives a test that needs no ideal quotient.

::: corollary cor:hpol-limit (A test for limits) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $T$ and $o$ be as above, and let $X \subseteq \mathbb{P}^n_T$ be a closed subscheme that is flat over $T \setminus o$. If $X_o$ has the same Hilbert polynomial as the generic fibre, then $X$ is flat over $T$, and $X_o$ is the flat limit.
:::

::: proof
By @cor:cohb-hilbert all fibres over $T \setminus o$ have the polynomial of the generic fibre. So all fibres of $X$ have the same polynomial, and $X$ is flat by the theorem. Uniqueness in @thm:flm-limit gives the second claim.
:::

So we may collect equations that hold for $a \neq 0$, put $a = 0$, and count. If the count is too large, an equation is missing. If the polynomial is right, the list is complete.

::: example ex:hpol-cubic-limit (The limit of the twisted cubics)
Let $T = \mathbb{A}^1_k$ with the coordinate $a$, and let $X \subset \mathbb{P}^3_T$ be the closed subscheme of the four forms @eq:hpol-cubic-forms.

*The fibres with $a \neq 0$.* We use the rules $xz \mapsto ay^2$, $yz \mapsto axw$, $z^2 \mapsto a^2yw$ and $y^3 \mapsto x^2w$. Give $x, y, z, w$ the weights $3, 2, 3, 0$. The first three rules replace a monomial by one of smaller weight or by $0$. The rule for $y^3$ keeps the weight and lowers the exponent of $y$. So the process stops. Hence modulo the four forms every form of degree $m \geq 1$ is a combination of the monomials
$$ x^iy^jw^{m-i-j} \ (0 \leq j \leq 2) , \qquad zw^{m-1} . $$ {#eq:hpol-cubic-monomials}
For $j = 0, 1, 2$ there are $m + 1$, $m$ and $m - 1$ of the first kind. So their number is $3m + 1$. On the curve $C_a$ all four forms are $0$, and by Section 9.1 the restrictions of degree $m$ have dimension $3m + 1$. So the monomials are linearly independent on $C_a$. Hence the four forms generate the full ideal of $C_a$, and the fibre is $C_a$. The same count works over the field $k(a)$ of the generic point and over each extension of $k$. Over $T \setminus o$ the family is flat, since every fibre has the polynomial $3m + 1$.

*The fibre $X_0$.* Its ideal is $I_0 = (xz, yz, z^2, y^3 - x^2w)$. The rules now read $xz, yz, z^2 \mapsto 0$ and $y^3 \mapsto x^2w$, and the monomials @eq:hpol-cubic-monomials are a basis again: a form $G + czw^{m-1}$ with $G \in k[x, y, w]$ lies in $I_0$ only if $c = 0$ and $y^3 - x^2w$ divides $G$. So the polynomial is $3m + 1$. By @cor:hpol-limit $X$ is flat over $T$, and $X_0$ is the flat limit of the twisted cubics $C_a$.

*The embedded point.* We have
$$ I_0 = (z, \ y^3 - x^2w) \cap (x, y, z)^2 . $$ {#eq:hpol-cubic-primary}
The four generators lie in both ideals. Conversely an element of $(z, y^3 - x^2w)$ is modulo $I_0$ of the form $zc$ with $c \in k[w]$, and $zc \in (x, y, z)^2$ only for $c = 0$. The first ideal is prime, and it is the ideal of the plane cubic with its cusp. The second one is primary with the radical $(x, y, z)$, the ideal of the cusp $(0 : 0 : 0 : 1)$. So the limit has an embedded point at the cusp. In the chart $w = 1$ the class of $z$ is a nonzero function that $x$, $y$ and $z$ kill.
:::

This answers the opening. The plane cubic $C_0$ has the polynomial $3m$, and $0 \to \mathcal{N} \to \mathcal{O}_{X_0} \to \mathcal{O}_{C_0} \to 0$ with $\mathcal{N} = z\mathcal{O}_{X_0}$ of length $1$ gives the missing $1$. A twisted cubic can also become a nodal cubic. @ex:flm-cubic finds this limit with a basis over $k[a]$, and there the embedded point is at the node.

::: check chk:hpol-flat

1. The union of two lines in $\mathbb{P}^3$ moves, and the lines are skew for $a \neq 0$ and meet for $a = 0$. Why is the union of the two limit lines not the flat limit?
2. In @ex:hpol-cubic-limit leave out the form $y^3 - x^2w$. Which polynomial has the fibre at $a = 0$, and which one do the fibres with $a \neq 0$ have?
3. Where does the proof of @thm:hpol-flat use the hypothesis for the generic point of $T$?
:::
