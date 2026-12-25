---
title: Square integrable forms
---

Let $X$ be a Riemann surface, compact or not. Write $A^1_c(X)$ for the complex vector space of the smooth $1$-forms on $X$ with compact support. It has the inner product $\langle \omega, \eta \rangle = \int_X \omega \wedge \star \bar\eta$ of @def:sdf-inner-product, which is linear in the first slot, and the norm $\| \omega \|$. In a chart, $\omega \wedge \star \bar\eta = (P \bar R + Q \bar S) \, dx \wedge dy$ for $\omega = P \, dx + Q \, dy$ and $\eta = R \, dx + S \, dy$ (@eq:sdf-pointwise). This space is not complete, so a sequence of forms whose energies tend to the infimum may have no limit in it. We add the limits.

## The completion

::: definition def:hodg-square-integrable (Square integrable 1-forms) {lean="none: Mathlib has no space of square integrable 1-forms on a surface"}
The space $L^2(X)$ is the completion of $A^1_c(X)$ in the metric $\| \omega - \eta \|$ (@def:cmpl-completion). Its elements are the **square integrable 1-forms** on $X$.
:::

The completion exists and is unique by @thm:cmpl-completion-exists. An element $\xi$ of it is a limit of forms $\omega_n \in A^1_c(X)$. Two Cauchy sequences have the same limit when their distance tends to $0$. The vector space operations and the inner product pass to the limit: for $\xi = \lim \omega_n$ and $\zeta = \lim \eta_n$ we put

$$ \xi + \zeta = \lim (\omega_n + \eta_n) , \qquad c \, \xi = \lim c \, \omega_n , \qquad \langle \xi, \zeta \rangle = \lim \langle \omega_n, \eta_n \rangle . $$

The last limit exists and does not depend on the sequences, since by the Cauchy-Schwarz inequality (@thm:cip-cauchy-schwarz)

$$ | \langle \omega_n, \eta_n \rangle - \langle \omega_m, \eta_m \rangle | \le \| \omega_n - \omega_m \| \, \| \eta_n \| + \| \omega_m \| \, \| \eta_n - \eta_m \| . $$ {#eq:hodg-pairing-limit}

The rules of an inner product pass to the limit, and $\langle \xi, \xi \rangle = \lim \| \omega_n \|^2$ is $0$ only for $\xi = 0$. So $L^2(X)$ is a complete inner product space over $\mathbb{C}$, and $A^1_c(X)$ is dense in it. In particular an element $\xi$ with $\langle \xi, \varphi \rangle = 0$ for all $\varphi \in A^1_c(X)$ is $0$. The star keeps the norm, so it extends to $L^2(X)$, with $\star \star = -1$ and $\langle \star \xi, \star \zeta \rangle = \langle \xi, \zeta \rangle$.

An element of $L^2(X)$ is so far only a class of Cauchy sequences. It has no value at a point, and it need not come from a smooth form. On the square torus let $h_n(x)$ be smooth functions of period $1$ with values in $[0, 1]$. Let them converge to $1$ on $(0, \frac{1}{2})$ and to $0$ on $(\frac{1}{2}, 1)$, with $h_n \ne h_m$ only on intervals of total length at most $4/n$ for $m > n$. Then $\| h_n \, dx - h_m \, dx \|^2 \le 4/n$, and the limit is a step, not a continuous form.

## Smooth forms as elements

On a compact surface every smooth form is an element of $L^2(X)$. On a general $X$ the forms of finite norm are. Let $\omega$ be a smooth $1$-form. The $2$-form $\omega \wedge \star \bar\omega$ is $(|P|^2 + |Q|^2) \, dx \wedge dy$ in a chart, so it is $\ge 0$. Put

$$ \| \omega \|^2 = \sup_\chi \int_X \chi \; \omega \wedge \star \bar\omega \in [0, \infty] , $$ {#eq:hodg-norm}

over all smooth $\chi \colon X \to [0, 1]$ with compact support. For $\omega \in A^1_c(X)$ this is the old norm.

::: lemma lem:hodg-embed (Smooth forms of finite norm) {lean="none: the statement uses the space of square integrable 1-forms on a surface, which Mathlib does not have"}
Let $\omega$ be a smooth $1$-form on $X$ with $\| \omega \| < \infty$. There is exactly one $\xi \in L^2(X)$ with

$$ \langle \xi, \varphi \rangle = \int_X \omega \wedge \star \bar\varphi \qquad \text{for all } \varphi \in A^1_c(X) . $$ {#eq:hodg-represents}

It has the norm $\| \xi \| = \| \omega \|$. The map $\omega \mapsto \xi$ is linear and injective.
:::

::: proof
Uniqueness holds since $A^1_c(X)$ is dense. For existence, take compact sets $K_1 \subseteq K_2 \subseteq \cdots$ with union $X$ and $K_n \subseteq \operatorname{int} K_{n+1}$ (@lem:pou-compact-exhaustion), and smooth functions $\chi_n \colon X \to [0, 1]$ with $\chi_n = 1$ on $K_n$ and support in $\operatorname{int} K_{n+1}$ (@prop:pou-cutoff). Let $I(\chi) = \int_X \chi \, \omega \wedge \star \bar\omega$. Then $\chi_n \le \chi_{n+1}$, so the numbers $I(\chi_n)$ increase, and they are at most $\| \omega \|^2$. Each $\chi$ in @eq:hodg-norm has its support in some $K_n$, so $I(\chi) \le I(\chi_n)$ and $I(\chi_n) \to \| \omega \|^2$.

For $m > n \ge 2$ the function $\chi_m - \chi_n$ is $0$ on $K_n$ and outside $K_{m+1}$. So $(\chi_m - \chi_n)^2 \le \chi_{m+1} - \chi_{n-1}$ at every point, and

$$ \| \chi_m \omega - \chi_n \omega \|^2 \le I(\chi_{m+1}) - I(\chi_{n-1}) \to 0 . $$

So $(\chi_n \omega)$ is a Cauchy sequence. Let $\xi$ be its limit. For $\varphi \in A^1_c(X)$ we have $\chi_n = 1$ on the support of $\varphi$ for all large $n$, so $\langle \xi, \varphi \rangle = \lim \langle \chi_n \omega, \varphi \rangle = \int_X \omega \wedge \star \bar\varphi$. Since $\chi_{n-1} \le \chi_n^2 \le \chi_n$, the norm $\| \chi_n \omega \|^2 = I(\chi_n^2)$ tends to $\| \omega \|^2$.

By @eq:hodg-represents the map is linear. If $\omega(p) \ne 0$, take a bump function $\psi$ at $p$. Then $\langle \xi, \psi \omega \rangle = I(\psi) > 0$, so $\xi \ne 0$.
:::

We write $\omega$ for the element $\xi$ too. More generally, let $U \subseteq X$ be open and $\omega$ a smooth form on $U$. We say that $\xi \in L^2(X)$ *is the form $\omega$ on $U$*, or that $\xi$ is smooth on $U$, if @eq:hodg-represents holds for all $\varphi \in A^1_c(X)$ with support in $U$. By the last step of the proof, $\omega$ is then unique. So if $\xi$ is smooth on each set of an open cover, the local forms agree on overlaps, and a partition of unity shows that $\xi$ is smooth on the union.

## Orthogonal projection

The central tool holds in every complete inner product space (@fig:hodg-projection). A subspace $K$ is closed if it contains the limit of each convergent sequence in $K$, and $K^\perp$ is the set of all $z$ with $\langle z, k \rangle = 0$ for all $k \in K$.

::: theorem thm:hodg-projection (Projection theorem)
Let $V$ be a complete inner product space over $\mathbb{R}$ or $\mathbb{C}$, and let $K$ be a closed subspace.

1. For each $x \in V$ there is exactly one $k \in K$ with $\| x - k \| \le \| x - k' \|$ for all $k' \in K$.
2. This $k$ is the only element of $K$ with $x - k \in K^\perp$. So $V = K \oplus K^\perp$.
:::

::: proof
1. Let $\delta = \inf_{k' \in K} \| x - k' \|$, and choose $k_n \in K$ with $\| x - k_n \| \to \delta$. In an inner product space, expanding both squares on the left gives the parallelogram law
$$ \| u + v \|^2 + \| u - v \|^2 = 2 \| u \|^2 + 2 \| v \|^2 . $$ {#eq:hodg-parallelogram}
Apply it to $u = x - k_n$ and $v = x - k_m$. Then $u + v = 2 (x - \frac{1}{2}(k_n + k_m))$ with $\frac{1}{2} (k_n + k_m) \in K$, so $\| u + v \|^2 \ge 4 \delta^2$ and
$$ \| k_n - k_m \|^2 \le 2 \| x - k_n \|^2 + 2 \| x - k_m \|^2 - 4 \delta^2 \to 0 . $$ {#eq:hodg-minimizing}
So $(k_n)$ is a Cauchy sequence. Since $V$ is complete, it has a limit $k$, and $k \in K$ since $K$ is closed. The norm is continuous, so $\| x - k \| = \delta$. If $k'$ is a second point at distance $\delta$, the same estimate for $k$ and $k'$ gives $\| k - k' \|^2 \le 0$.
2. Let $z = x - k$ and $k' \in K$ with $k' \ne 0$, and let $c = \langle z, k' \rangle / \| k' \|^2$. Then
$$ \delta^2 \le \| z - c k' \|^2 = \| z \|^2 - \frac{| \langle z, k' \rangle |^2}{\| k' \|^2} = \delta^2 - \frac{| \langle z, k' \rangle |^2}{\| k' \|^2} , $$
so $\langle z, k' \rangle = 0$. Thus $x = k + z$ with $z \in K^\perp$. If also $x = k_1 + z_1$ of this kind, then $k - k_1 = z_1 - z$ lies in $K$ and in $K^\perp$. So it is orthogonal to itself, and it is $0$.
:::

::: lean thm:hodg-projection
:::

::: figure fig:hodg-projection {fig=g6-hodg-projection width=0.9}
The proof of the projection theorem. (a) The nearest point $k$ of $K$ to $x$ is the foot of the perpendicular, and $k'$ is another point of $K$. (b) Two points $k_n$ and $k_m$ of $K$ that are almost nearest. The parallelogram with the sides $x - k_n$ and $x - k_m$ has the diagonals $2(x - b)$ and $k_n - k_m$, where $b$ is the midpoint of $k_n$ and $k_m$. Since $\| x - b \| \ge \delta$, the second diagonal is short.
:::

Completeness is used once, for the limit of $(k_n)$, the step that Riemann's argument lacked.

## Two orthogonal subspaces

Write $C^\infty_c(X)$ for the smooth functions $f \colon X \to \mathbb{C}$ with compact support.

::: definition def:hodg-exact-closure (The spaces E and E⋆) {lean="none: the definition uses the space of square integrable 1-forms on a surface, which Mathlib does not have"}
The space $E \subseteq L^2(X)$ is the closure of $\{ df : f \in C^\infty_c(X) \}$, and $E^\star$ is the closure of $\{ \star df : f \in C^\infty_c(X) \}$.
:::

Both are closed subspaces, and $\star E = E^\star$, $\star E^\star = E$. The next formulas say what it means for a smooth form to be orthogonal to them.

::: proposition prop:hodg-orthogonal (Orthogonality) {lean="none: the statement uses closures of spaces of exact forms among the square integrable 1-forms on a surface, which Mathlib does not have"}
1. $E$ and $E^\star$ are orthogonal.
2. Let $\omega$ be a smooth $1$-form on an open set $U \subseteq X$, and let $f \in C^\infty_c(U)$. Then
$$ \int_U \omega \wedge \star \overline{df} = - \int_U \bar f \, d \star \omega , \qquad \int_U \omega \wedge \star \overline{\star df} = - \int_U \bar f \, d\omega . $$ {#eq:hodg-by-parts}
3. A smooth $1$-form $\omega$ on $U$ is harmonic if and only if both integrals in @eq:hodg-by-parts are $0$ for all $f \in C^\infty_c(U)$.
:::

::: proof
*Part 2.* The product $\omega \wedge \star \eta$ is symmetric in $\omega$ and $\eta$, by the formula in a chart. So the first integrand is $d\bar f \wedge \star \omega = d(\bar f \star \omega) - \bar f \, d \star \omega$. The second is $- \omega \wedge d\bar f = d\bar f \wedge \omega = d(\bar f \omega) - \bar f \, d\omega$, since $\star \star = -1$. The forms $\bar f \star \omega$ and $\bar f \omega$ have compact support in $U$, so the integrals of $d(\bar f \star \omega)$ and $d(\bar f \omega)$ are $0$ by Stokes's theorem (@thm:stk-stokes).

*Part 1.* For $g, f \in C^\infty_c(X)$, the second formula with $\omega = dg$ gives $\langle dg, \star df \rangle = - \int_X \bar f \, d(dg) = 0$. By @eq:hodg-pairing-limit this passes to the closures.

*Part 3.* If $\omega$ is harmonic, both right sides are $0$. Conversely, let $d\omega = h \, dx \wedge dy$ near a point $p$ with $h(p) \ne 0$. For a bump function $\psi$ at $p$ with small support and $f = \psi h$, $\int \bar f \, d\omega = \int \psi |h|^2 \, dx \, dy > 0$. The same argument works for $d \star \omega$.
:::

The sum $E \oplus E^\star$ is closed. For if $e_n + e_n^\star$ converges, then $\| e_n - e_m \|^2 + \| e_n^\star - e_m^\star \|^2 = \| (e_n + e_n^\star) - (e_m + e_m^\star) \|^2 \to 0$, so both parts converge. Let $\mathcal{H}(X) = (E \oplus E^\star)^\perp$. By @thm:hodg-projection (@fig:hodg-three-spaces),

$$ L^2(X) = E \oplus E^\star \oplus \mathcal{H}(X) . $$ {#eq:hodg-three-spaces}

By @prop:hodg-orthogonal a smooth form of finite norm is in $\mathcal{H}(X)$ exactly when it is harmonic: if $\omega$ is orthogonal to all $df$ and $\star df$, it is orthogonal to the closures too. But an element of $\mathcal{H}(X)$ is a limit in an abstract space, and nothing yet says that it is a form.

::: figure fig:hodg-three-spaces {fig=g6-hodg-three-spaces width=0.62}
The splitting @eq:hodg-three-spaces, drawn as three orthogonal axes. A square integrable form $\omega$ is the sum of its projections $e$, $e^\star$ and $h$. A closed form lies in the plane of $E$ and $\mathcal{H}(X)$. In fact $E$ and $E^\star$ have infinite dimension, and on a compact surface $\mathcal{H}(X)$ has dimension $2g$.
:::

::: check chk:hodg-l2
1. Which of the forms $dx$, $dz/z$, $dz/z^2$ and $e^{-|z|^2} dz$ have finite norm on $\{ |z| > 1 \}$?
2. On the square torus, find the parts in $E$, $E^\star$ and $\mathcal{H}(X)$ of $\omega = (1 + \cos 2 \pi x + \cos 2 \pi y) \, dx$.
3. Where does the proof of @thm:hodg-projection use that $K$ is a subspace, and where that it is closed?
:::
