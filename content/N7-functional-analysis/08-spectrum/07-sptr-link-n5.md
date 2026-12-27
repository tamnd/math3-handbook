---
title: "Link: the shift on the Hardy space"
---

This section uses N5 twice. Liouville's theorem gives a short proof that the spectrum is not empty, and the Blaschke products of N5 describe the invariant subspaces of the shift. The later chapters do not depend on this section.

## Liouville's theorem and the resolvent {#sec:sptr-liouville link=N5}

Section 8.4 showed that the resolvent has a complex derivative $- R(w)^2$ at each point $w$ of the resolvent set. So for $x \in X$ and $f \in X^*$, the function $g(z) = f(R(z) x)$ is holomorphic on the resolvent set, with the derivative $- f(R(z)^2 x)$.

Here is the second proof of @thm:sptr-nonempty. Suppose that $\sigma(T)$ is empty. Then $g$ is entire. For $|z| \ge 2 \lVert T \rVert$, @eq:sptr-neumann gives $|g(z)| \le 2 \lVert f \rVert \lVert x \rVert / |z|$, which tends to $0$. On the compact disc $|z| \le 2 \lVert T \rVert$ the continuous function $g$ is bounded. By Liouville's theorem (@thm:cif-liouville), $g$ is constant, and its limit at infinity shows that $g = 0$. So $f(T^{-1} x) = - g(0) = 0$ for all $f$ and $x$, and the end of the first proof gives a contradiction.

N5 proves Liouville's theorem with contour integrals, and Section 8.4 replaces them by Green's theorem. Mathlib takes the route of this section, with Liouville's theorem for functions with values in a Banach space.

## The Hardy space {#sec:sptr-hardy link=N5}

For $x \in \ell^2$, let
$$ F_x(z) = \sum_{k=1}^{\infty} x_k z^{k-1} , \qquad z \in \mathbb{D} . $$
By the Cauchy-Schwarz inequality, $|F_x(z)| \le \lVert x \rVert (1 - |z|^2)^{-1/2}$, so the power series converges on $\mathbb{D}$. A power series determines its coefficients. So the functions $F_x$ form a Hilbert space $H^2$, the Hardy space of the disc, with the inner product $\langle F_x, F_y \rangle = \langle x, y \rangle$. The map $x \mapsto F_x$ is unitary from $\ell^2$ onto $H^2$.

On $H^2$ the two shifts are operations on functions. Since $S x = (0, x_1, x_2, \ldots)$, $S$ is the multiplication by $z$:
$$ (S F)(z) = z F(z) , \qquad (S^* F)(z) = \frac{F(z) - F(0)}{z} . $$
The left shift removes the constant term and divides by $z$. For $w \in \mathbb{D}$, the vector $(1, w, w^2, \ldots)$ of @prop:sptr-left-shift becomes the function $1/(1 - w z)$, and indeed
$$ S^* \frac{1}{1 - w z} = \frac{1}{z} \Big( \frac{1}{1 - w z} - 1 \Big) = \frac{w}{1 - w z} . $$
@fig:sptr-hardy shows the modulus of this eigenvector for $w = \frac12$. It has a pole at $1/w$, outside the closed disc.

::: figure fig:sptr-hardy {fig=n7-sptr-hardy width=0.6}
The modulus of the eigenvector $1/(1 - w z)$ of the left shift for $w = \frac12$, on the closed unit disc, with its level curves for the values $0.8$, $1$, $1.25$, $1.5$ and $1.75$. The cross marks the pole $1/w = 2$.
:::

The same vector gives the values of functions. Let $k_w = (1, \overline{w}, \overline{w}^2, \ldots)$. Then $\langle k_w, x \rangle = \sum_k w^{k-1} x_k = F_x(w)$. So the map $F \mapsto F(w)$ is a bounded functional on $H^2$, and its kernel $E_w = \{ F \in H^2 : F(w) = 0 \}$ is a closed subspace. Since $(z F)(w) = w F(w)$, the shift $S$ maps $E_w$ into itself.

A closed subspace $E$ with $S(E) \subseteq E$ is called invariant under $S$. Beurling described all of them [@beurling1949]. We state his theorem without proof. A bounded holomorphic function $u$ on $\mathbb{D}$ is called inner if $|u| \le 1$ and the radial limits of $u$ have modulus $1$ at almost every point of the circle.

::: theorem thm:sptr-beurling (Beurling's theorem) {lean="none: Mathlib has no Hardy space and no inner functions, and the book states the theorem without a proof"}
Let $E \ne \{0\}$ be a closed subspace of $H^2$ with $S(E) \subseteq E$. Then $E = u H^2 = \{ u F : F \in H^2 \}$ for an inner function $u$, which is unique up to a factor of modulus $1$.
:::

For $E = E_w$, the function $u$ is the factor $\frac{z - w}{1 - \overline{w} z}$ of @def:ent-blaschke. In general, $u = u \cdot 1$ lies in $E$, and each $u F$ vanishes where $u$ vanishes. So the zeros of $u$ are the common zeros of the functions in $E$. The next result splits $u$ into a Blaschke product with these zeros and a factor with no zeros.

## Bounded functions and Blaschke products

N5 outlined the proof that the zeros $a_n$ of a bounded holomorphic function $h$ on $\mathbb{D}$ satisfy $\sum_n (1 - |a_n|) < \infty$, and that the Blaschke product with these zeros converges (@thm:ent-blaschke-condition). Dividing by it keeps $h$ bounded.

::: proposition prop:sptr-blaschke-factorization (Blaschke factorization) {lean="none: Mathlib has no infinite Blaschke products and no Hardy space"}
Let $h$ be holomorphic and bounded on $\mathbb{D}$, not $0$ everywhere, and let $c = \sup_{\mathbb{D}} |h|$. Let $B$ be the Blaschke product @eq:ent-blaschke-infinite with the zeros of $h$, repeated by their orders. Then $h = B u$, where $u$ is holomorphic on $\mathbb{D}$, has no zeros, and $\sup_{\mathbb{D}} |u| = c$.
:::

::: proof
Let $m$ be the order of $h$ at $0$, and let $a_1, a_2, \dots$ be the other zeros. By @thm:ent-blaschke-condition, $B$ converges locally uniformly on $\mathbb{D}$, and its zeros are those of $h$, with the same orders. Let $B_N$ be the product of $z^m$ and the first $N$ factors.

The quotient $h/B_N$ has removable singularities at the zeros of $B_N$, by @prop:cif-factor. The finite product $B_N$ is continuous on $\overline{\mathbb{D}}$ and has modulus $1$ on the circle. So $\delta_r = \min_{|z| = r} |B_N(z)| \to 1$ as $r \to 1$. For $r$ close to $1$, on the circle $|z| = r$ we have $|h/B_N| \le c/\delta_r$, and by the maximum modulus principle (@cor:cif-maximum-boundary) the same bound holds on the disc $|z| \le r$. Let $r \to 1$. Then $|h/B_N| \le c$ on $\mathbb{D}$.

Let $N \to \infty$. Off the zeros of $B$, $h/B_N \to h/B$, so $|h/B| \le c$ there. Near a zero $a$ of order $k$, @prop:cif-factor writes $h = (z - a)^k h_1$ and $B = (z - a)^k B_1$ with $h_1(a) \ne 0$ and $B_1(a) \ne 0$. So $u = h/B$ extends to a holomorphic function on $\mathbb{D}$ with no zeros, and $|u| \le c$ by continuity. Finally, $|h| = |B| |u| \le |u|$, since $|B| \le 1$ on $\mathbb{D}$, with $B = 1$ when $h$ has no zeros. So $\sup |u| \ge c$.
:::

This keeps the promise of N5, Section 11.8: the Blaschke product carries the zeros of $h$, and the factor $u$ has no zeros and the same bound. For an inner function $u$ of @thm:sptr-beurling, the factor $u/B$ is bounded and has no zeros.

::: check chk:sptr-link-n5
1. Find the function $F_x$ for $x = (0, 1, \frac12, \frac14, \ldots)$, and compute $S^* F_x$ in two ways.
2. Let $E$ be the set of the $F \in H^2$ with $F(0) = F'(0) = 0$. Show that $S(E) \subseteq E$, and find an inner function $u$ with $E = u H^2$.
3. Apply @prop:sptr-blaschke-factorization to $h(z) = z (z - \frac12)$, and find $B$, $u$ and $c$.
:::
