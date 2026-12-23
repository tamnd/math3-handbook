---
title: The duals of $L^1$ and $L^\infty$
---

For $p = 1$ the conjugate exponent is $q = \infty$. The dual of $L^1$ is $L^\infty$ when the measure is $\sigma$-finite. The dual of $L^\infty$ is larger than $L^1$, already on $[0, 1]$.

::: theorem thm:refl-l1-dual (The dual of $L^1$)
Let $\mu$ be a $\sigma$-finite measure. For each $\varphi \in L^1(\mu)^*$ there is exactly one $g \in L^\infty(\mu)$ with $\varphi = \varphi_g$, and $\lVert g \rVert_\infty = \lVert \varphi \rVert$. So $g \mapsto \varphi_g$ is an isometric isomorphism of $L^\infty(\mu)$ onto $L^1(\mu)^*$.
:::

::: lean thm:refl-l1-dual
:::

The proof is that of @thm:refl-lp-dual with one step changed, and @exr:refl-l1-dual carries it out on $[0, 1]$. The signed measure $\nu(A) = \varphi(\mathbf{1}_A)$ and its density $g$ are found as before. The bound on $g$ comes from a test function of a new kind. If $\mu\{ |g| > c \} > 0$, then a subset $B$ of finite positive measure gives $f = \mu(B)^{-1} \mathbf{1}_B \operatorname{sgn} g$, as in the proof of @prop:refl-holder-norm. Then $c \le \varphi(f) \le \lVert \varphi \rVert$. A $\sigma$-finite measure then needs Step 2 of the earlier proof, word for word.

Step 3 does not extend. @ex:refl-infinite-atom has $L^1(\mu)^* = \{ 0 \}$ and $L^\infty(\mu) = \mathbb{R}$, so $g \mapsto \varphi_g$ is not one to one there.

## The dual of $L^\infty[0, 1]$ is larger

On $L^\infty$ the set function $A \mapsto \varphi(\mathbf{1}_A)$ is still additive, but it need not be countably additive. A Banach limit (@def:hahn-banach-limit) gives an example.

For $f \in L^\infty[0, 1]$ and $n \ge 1$, let
$$ a_n(f) = n \int_0^{1/n} f(t) \, dt , $$
the mean of $f$ over $[0, \frac1n]$. Then $|a_n(f)| \le \lVert f \rVert_\infty$, so the sequence $a(f) = (a_n(f))$ lies in $\ell^\infty$. Let $L$ be a Banach limit, and let
$$ \Lambda(f) = L \big( a(f) \big) . $$
Then $\Lambda$ is linear. By @thm:hahn-banach-limit-exists, $|\Lambda(f)| \le \lVert a(f) \rVert_\infty \le \lVert f \rVert_\infty$, and $\Lambda(f) = \lim_n a_n(f)$ whenever the limit exists. If $f$ is continuous at $0$, then $\Lambda(f) = f(0)$. So $\Lambda$ looks like the value at $0$, but it is defined on classes of functions, which have no value at a point.

::: proposition prop:refl-linfty-dual (The dual of $L^\infty[0, 1]$ is larger than $L^1$)
The functional $\Lambda$ is bounded on $L^\infty[0, 1]$, with $\lVert \Lambda \rVert = 1$. It is not $\varphi_h$ for any $h \in L^1[0, 1]$. So $h \mapsto \varphi_h$ maps $L^1[0, 1]$ onto a proper closed subspace of $L^\infty[0, 1]^*$.
:::

::: proof
We have $\lVert \Lambda \rVert \le 1$, and $\Lambda(\mathbf{1}) = 1$. Suppose $\Lambda = \varphi_h$ with $h \in L^1$. Let $0 < c < 1$. For $n > 1/c$ the interval $[0, \frac1n]$ misses $[c, 1]$, so $a_n(\mathbf{1}_{[c, 1]}) = 0$, and $\Lambda(\mathbf{1}_{[c, 1]}) = 0$. Hence $\int_c^1 h = 0$ for each $c \in (0, 1)$. As $c \to 0$, dominated convergence gives $\int_0^1 h = 0$. But $\int_0^1 h = \varphi_h(\mathbf{1}) = \Lambda(\mathbf{1}) = 1$, a contradiction. The image of $L^1$ is closed, since $h \mapsto \varphi_h$ keeps norms and $L^1$ is complete.
:::

::: lean prop:refl-linfty-dual
:::

@exr:refl-linfty-dual-hb proves the last claim again, by the Hahn-Banach theorem and without a Banach limit, and it finds the distance from $\Lambda$ to the image of $L^1$.

## Finitely additive measures

Let $\rho(A) = \Lambda(\mathbf{1}_A)$ for each Lebesgue measurable $A \subseteq [0, 1]$. Then $\rho \ge 0$, $\rho([0, 1]) = 1$, and $\rho$ is additive on disjoint sets. It vanishes on the null sets and on each set $[c, 1]$ with $c > 0$. But $[0, 1]$ is the union of $\{ 0 \}$ and the intervals $(\frac1{k + 1}, \frac1k]$ for $k \ge 1$, and each of these sets has $\rho = 0$. So $\rho$ is not countably additive.

Each functional on $L^\infty$ comes from such a set function. Let $\operatorname{ba}(\mu)$ be the space of the bounded and additive set functions $\lambda \colon \mathcal{A} \to \mathbb{R}$ that vanish on the $\mu$-null sets. Its norm is the total variation, the supremum of $\sum_i |\lambda(A_i)|$ over the finite partitions of $\Omega$ into sets of $\mathcal{A}$. For a simple function $s = \sum_i c_i \mathbf{1}_{A_i}$, let $\int s \, d\lambda = \sum_i c_i \lambda(A_i)$. This integral extends to $L^\infty$ by uniform limits. Hildebrandt and also Fichtenholz and Kantorovich found the following theorem in 1934, and Yosida and Hewitt studied it further. We state it without a proof [@hildebrandt1934; @fichtenholzkantorovich1934; @yosidahewitt1952].

::: theorem thm:refl-ba (The dual of $L^\infty$)
Let $\mu$ be a measure. The map $\lambda \mapsto \big( f \mapsto \int f \, d\lambda \big)$ is an isometric isomorphism of $\operatorname{ba}(\mu)$ onto $L^\infty(\mu)^*$. If $\mu$ is $\sigma$-finite, the functional is $\varphi_h$ for an $h \in L^1(\mu)$ exactly when $\lambda$ is countably additive.
:::

::: lean thm:refl-ba
:::

The last part follows from @thm:radn-radon-nikodym, since a countably additive $\lambda$ is a signed measure with $\lambda \ll \mu$. For the counting measure on $\mathbb{N}$, the space $L^\infty$ is $\ell^\infty$. Its dual consists of the bounded additive functions on the subsets of $\mathbb{N}$, and $\ell^1$ gives the countably additive ones. A Banach limit gives an additive function that vanishes on each finite set.

::: check chk:refl-l1-dual
1. Find $\Lambda(f)$ for $f(t) = t$, for $f = \mathbf{1}_{[0, 1/2]}$ and for $f = \mathbf{1}_{\mathbb{Q} \cap [0, 1]}$.
2. Let $\mu$ be the counting measure on $\mathbb{N}$. What do @thm:refl-lp-dual and @thm:refl-l1-dual say about $\ell^p$ and $\ell^1$?
3. Let $f = g$ almost everywhere on $[0, c]$ for some $c > 0$. Show that $\Lambda(f) = \Lambda(g)$.
:::
