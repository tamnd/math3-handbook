---
title: Differentials with given singularities
---

The projection of a bump form gives more than harmonic differentials. Start with a form that has the wanted pole at a point and is cut off away from it. It is not harmonic where it is cut off. A projection finds the correction (@fig:hodg-bump).

::: figure fig:hodg-bump {fig=g6-hodg-bump width=0.95}
The construction for $n = 1$ on the square torus, along a horizontal line at the height $0.12$ above $p$. (a) The function $\operatorname{Re}(\chi / z)$, which is $\operatorname{Re}(1/z)$ near $p$ and $0$ away from $p$. (b) The correction $\operatorname{Re} u$, a smooth function. (c) The difference is harmonic on the torus without $p$.
:::

## Poles without residues

::: theorem thm:hodg-singularities (Differentials with given singularities) {lean="none: the proof needs the Hodge decomposition on a surface and the lemma on the logarithmic potential, which Mathlib does not have"}
Let $X$ be a Riemann surface, compact or not.

1. Let $p \in X$, let $z$ be a chart at $p$ with $z(p) = 0$, and let $n \ge 1$. There is a smooth function $v$ on $X \setminus \{ p \}$ such that $\tau = dv$ is a harmonic differential, $\tau - d(z^{-n})$ extends to a harmonic differential near $p$, and $\tau$ has finite norm outside each neighbourhood of $p$.
2. For $\tau$ as in part 1, $\sigma = \frac{1}{2}(\tau + i \star \tau)$ is a meromorphic differential on $X$. Its only pole is $p$, and near $p$ it is $d(z^{-n}) = - n \, dz / z^{n + 1}$ plus a holomorphic differential.
3. For points $p \ne q$ of $X$ there is a meromorphic differential on $X$ with simple poles at $p$ and $q$, with the residues $1$ and $-1$, and with no other pole.
:::

::: proof
1. Let $r > 0$ be so small that the closed disc $|z| \le r$ lies in the chart. Take $\chi \in C^\infty_c(X)$ with support in $|z| < r$ and $\chi = 1$ for $|z| \le r/2$. On $X \setminus \{ p \}$ put
$$ \theta = d(\chi z^{-n}) , \qquad \eta = \theta - i \star \theta , $$ {#eq:hodg-bump-form}
with $\chi z^{-n} = 0$ outside the disc. For $0 < |z| < r/2$ the form $\theta = - n z^{-n-1} \, dz$ has type $(1, 0)$, so $\star \theta = - i \theta$ and $\eta = 0$. So $\eta$, with the value $0$ at $p$, is in $A^1_c(X)$. By @thm:hodg-decomposition
$$ \eta = h + du + e^\star , \qquad u \text{ smooth on } X, \quad e^\star \in E^\star \text{ smooth} . $$
Put $v = \chi z^{-n} - u$ and $\tau = dv = \theta - du$. Then $d\tau = 0$. Since $\theta = i \star \theta + h + du + e^\star$, also $\tau = i \star \theta + h + e^\star$, and
$$ d \star \tau = - i \, d\theta + d \star h + d \star e^\star = 0 $$
by @prop:hodg-smooth-parts. So $\tau$ is harmonic. Near $p$, $\tau - d(z^{-n}) = - du$, and there $d \star du = d \star \eta = 0$ by the same proposition, since $\eta = 0$. So $-du$ is harmonic near $p$. Last, $\tau$ differs from $-du$, a form of finite norm, only on the disc $|z| < r$. On the compact set $\varepsilon \le |z| \le r$ it is smooth, so its norm outside $|z| < \varepsilon$ is finite.
2. By @prop:hodg-harmonic-split, $\sigma = \tau^{1, 0}$ is a holomorphic differential on $X \setminus \{ p \}$. Near $p$ it is the part of type $(1, 0)$ of $d(z^{-n}) - du$, that is, $d(z^{-n})$ minus the holomorphic differential $(du)^{1, 0}$.
3. First let $p$ and $q$ lie in one chart, in a disc $|z| < r'$ with $r' < r$ and $|z| \le r$ in the chart, with the values $z(p) = a$ and $z(q) = b$. For $r' < |z| \le r$ the function
$$ \ell(z) = \operatorname{Log} \Big( 1 - \frac{a}{z} \Big) - \operatorname{Log} \Big( 1 - \frac{b}{z} \Big) $$
is holomorphic, since $|a/z| < 1$ and $|b/z| < 1$, and $d\ell = \frac{dz}{z - a} - \frac{dz}{z - b}$. Let $\chi$ be a smooth function on $X$ that is $0$ outside $|z| < r$ and $1$ for $|z| \le r''$, with $r' < r'' < r$. Let $\theta = \frac{dz}{z - a} - \frac{dz}{z - b}$ for $|z| \le r''$, $\theta = d(\chi \ell)$ for $r' < |z| \le r$, and $\theta = 0$ elsewhere. This is a smooth closed form off $p$ and $q$, and $\eta = \theta - i \star \theta$ is $0$ for $|z| \le r''$. As in part 1, $\tau = \theta - du$ is a harmonic differential on $X \setminus \{ p, q \}$, and near $p$ and $q$ it is $\theta$ plus a harmonic differential. So $\tau^{1, 0}$ is as claimed.

For general $p$ and $q$, choose points $p = p_0, p_1, \dots, p_k = q$, all distinct, with $p_{i-1}$ and $p_i$ in one chart disc. They exist since $X$ is connected. Let $\sigma_i$ be a differential as above for $p_{i-1}$ and $p_i$. At $p_i$ with $0 < i < k$, the simple poles of $\sigma_i$ and $\sigma_{i+1}$ have the residues $-1$ and $1$, so they cancel in $\sigma_1 + \dots + \sigma_k$.
:::

The real part $\operatorname{Re} v$ in part 1 with $n = 1$ is a harmonic function on $X \setminus \{ p \}$ that behaves like $\operatorname{Re}(1/z)$ at $p$. It is called a *dipole*, after the potential of two close opposite charges. The function exists on every Riemann surface. Chapter 9 uses it on simply connected surfaces, where $\operatorname{Re} v$ is the real part of a holomorphic function off $p$. @fig:hodg-opening shows it on a surface of genus $2$.

::: definition def:hodg-second-kind (Differential of the second kind)
A **differential of the second kind** on a Riemann surface is a meromorphic differential that has at least one pole and whose residues are all $0$.
:::

::: lean def:hodg-second-kind
:::

::: definition def:hodg-third-kind (Differential of the third kind)
A **differential of the third kind** on a Riemann surface is a meromorphic differential with at least one residue that is not $0$.
:::

::: lean def:hodg-third-kind
:::

Holomorphic differentials are the first kind (@exr:sdf-three-kinds). The theorem gives, for each $p$ and $n \ge 1$, a differential of the second kind with the principal part $dz/z^{n+1}$ at $p$, namely $- \sigma / n$. On a compact surface two differentials with the same poles and principal parts differ by an element of $\Omega(X)$. So each of these differentials is unique up to $g$ parameters.

By @thm:sdf-residue-theorem the residues of a meromorphic differential on a compact surface have the sum $0$. This is the only condition: given distinct points $p_1, \dots, p_k$ and numbers $c_1, \dots, c_k$ with $c_1 + \dots + c_k = 0$, take a point $q$ not among them. The sum of $c_i$ times the differential with the residues $1$ at $p_i$ and $-1$ at $q$ has the residues $c_i$, and its residue at $q$ is $0$.

## Two examples

::: example ex:hodg-second-kind-torus (The dipole on the square torus)
Let $\Lambda = \mathbb{Z} + i \mathbb{Z}$, $n = 1$ and $p = 0$. The series

$$ \zeta(z) = \frac{1}{z} + \sum_{\lambda \in \Lambda, \; \lambda \ne 0} \Big( \frac{1}{z - \lambda} + \frac{1}{\lambda} + \frac{z}{\lambda^2} \Big) $$

converges uniformly on compact sets off $\Lambda$ and satisfies $\zeta' = - \wp$. Since $\wp$ is periodic, $\zeta(z + 1) - \zeta(z) = c_1$ and $\zeta(z + i) - \zeta(z) = c_2$ are constants. Integrate $\zeta$ round the unit square with centre $0$. The only pole inside is $0$, with the residue $1$, and the opposite sides give $c_1 i - c_2 = 2 \pi i$. The lattice is symmetric under multiplication by $i$, and $\zeta(iz) = - i \zeta(z)$ gives $c_2 = - i c_1$. So $c_1 = \pi$ and $c_2 = - i \pi$. Therefore

$$ v(z) = \zeta(z) - \pi \bar z $$

is invariant under $z \mapsto z + 1$ and $z \mapsto z + i$. It is a function on the torus without $0$, and $\tau = dv = - \wp(z) \, dz - \pi \, d\bar z$ is harmonic. Near $0$, $\tau - d(1/z)$ is harmonic. The holomorphic part is $\sigma = - \wp \, dz$, a differential of the second kind. It has the periods $c_1$ and $c_2$, and it is not $df$ for a function $f$ on the torus. @fig:hodg-second-kind shows the level curves of $\operatorname{Re} v$.
:::

::: figure fig:hodg-second-kind {fig=g6-hodg-second-kind width=0.55}
Level curves of the dipole function $\operatorname{Re} v = \operatorname{Re} \zeta(z) - \pi x$ on the square torus, on the unit square with centre $p$. Near $p$ they are close to the circles through $p$ on which $\operatorname{Re}(1/z)$ is constant. On the dashed lines the function is $0$.
:::

::: example ex:hodg-third-kind-sphere (The third kind on the sphere)
On $\mathbb{P}^1$ let $\sigma = \frac{dz}{z - p} - \frac{dz}{z - q}$ with $p, q \in \mathbb{C}$. In the chart $w = 1/z$ at $\infty$, $dz = - dw/w^2$ gives $\sigma = - \frac{(p - q) \, dw}{(1 - pw)(1 - qw)}$, so $\infty$ is not a pole. Locally $\sigma = d \log \frac{z - p}{z - q}$. The curves on which $\operatorname{Im} \log \frac{z-p}{z-q}$ is constant are the arcs of circles from $q$ to $p$ in @fig:hodg-third-kind. Along them the real part $\log |\frac{z-p}{z-q}|$ falls from $\infty$ at $q$ to $- \infty$ at $p$. This is the picture of a steady flow of a fluid from a source at $q$ to a sink at $p$, with minus the gradient of the real part as its velocity.
:::

::: figure fig:hodg-third-kind {fig=g6-hodg-third-kind width=0.72}
The flow lines of the differential $\frac{dz}{z - p} - \frac{dz}{z - q}$ of the third kind, from $q$ to $p$. They are arcs of circles through $p$ and $q$. The dashed curves are the circles on which $|z - p| / |z - q|$ is constant. They cross the flow lines at right angles.
:::

::: check chk:hodg-singularities
1. In part 1 of the proof, why is $\eta$ smooth at $p$ although $\theta$ is not?
2. Find the principal part at $0$ of the differential of @thm:hodg-singularities for $n = 2$, and a constant multiple with the principal part $dz/z^3$.
3. Find a differential of the third kind on $\mathbb{P}^1$ with the residues $1$, $1$ and $-2$ at $0$, $1$ and $\infty$.
:::
