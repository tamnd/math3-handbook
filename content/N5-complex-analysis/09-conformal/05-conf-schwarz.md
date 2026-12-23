---
title: The Schwarz lemma
---

The maximum modulus principle bounds a function inside a region by its values on the boundary. For maps of the disc into itself with $0$ fixed, the bound has a sharp form. It is short to prove, and it has many uses.

::: theorem thm:conf-schwarz-lemma (Schwarz lemma)
Let $f \colon \mathbb{D} \to \mathbb{D}$ be holomorphic with $f(0) = 0$. Then
$$ |f(z)| \le |z| \quad \text{for } z \in \mathbb{D} , \qquad |f'(0)| \le 1 . $$ {#eq:conf-schwarz}
If $|f(z_0)| = |z_0|$ for one $z_0 \ne 0$, or if $|f'(0)| = 1$, then $f(z) = e^{i\theta} z$ for a real $\theta$.
:::

::: proof
By @thm:cif-analytic, $f(z) = \sum_{n \ge 1} c_n z^n$ on $\mathbb{D}$, with no constant term since $f(0) = 0$. So $g(z) = \sum_{n \ge 1} c_n z^{n-1}$ is holomorphic on $\mathbb{D}$, with $g(z) = \frac{f(z)}{z}$ for $z \ne 0$ and $g(0) = c_1 = f'(0)$. Let $0 < r < 1$. On the circle $|z| = r$ we have $|g(z)| < \frac{1}{r}$, since $|f| < 1$. By @cor:cif-maximum-boundary the same bound holds on the closed disc $|z| \le r$. Fix $z$ and let $r \to 1$: then $|g(z)| \le 1$, which is @eq:conf-schwarz.

If $|f(z_0)| = |z_0|$ with $z_0 \ne 0$, or $|f'(0)| = 1$, then $|g|$ takes its largest value $1$ at a point of $\mathbb{D}$. By the maximum modulus principle (@thm:cif-maximum-modulus) $g$ is a constant of modulus $1$, so $g = e^{i\theta}$ and $f(z) = e^{i\theta} z$.
:::

::: lean thm:conf-schwarz-lemma
:::

The name **Schwarz lemma** refers to @thm:conf-schwarz-lemma. @fig:conf-schwarz shows it for a map of the disc into itself: each circle $|z| = r$ goes to a curve inside the same circle.

::: figure fig:conf-schwarz {fig=n5-conf-schwarz width=0.45}
The circles $|z| = 0.3, 0.6, 0.9$ (dashed) and their images under $f(z) = z \frac{z + 0.5}{1 + 0.5 z}$, which maps $\mathbb{D}$ into $\mathbb{D}$ with $f(0) = 0$. The largest values of $|f|$ on the three circles are $0.209$, $0.508$ and $0.869$, at the points $r > 0$. Here $f'(0) = 0.5$.
:::

## The automorphisms of the disc

::: theorem thm:conf-disc-automorphisms (Automorphisms of the disc) {lean="none: needs the lemma of Schwarz for a map and for its inverse and the case of equality; the proof is long"}
The automorphisms of $\mathbb{D}$ are the maps
$$ f(z) = e^{i\theta} \frac{z - a}{1 - \bar a z} , \qquad a \in \mathbb{D}, \quad \theta \in \mathbb{R} . $$ {#eq:conf-disc-automorphisms}
In particular every automorphism of $\mathbb{D}$ is a Möbius map, and an automorphism that fixes $0$ is a turn.
:::

::: proof
These maps are automorphisms by @prop:conf-phi. Let $f$ be an automorphism of $\mathbb{D}$, and let $a = f^{-1}(0)$. Then $g = f \circ \varphi_{-a}$ is an automorphism with $g(0) = f(a) = 0$. The Schwarz lemma for $g$ and for $g^{-1}$ gives $|g(z)| \le |z|$ and $|z| = |g^{-1}(g(z))| \le |g(z)|$. So $|g(z)| = |z|$ for all $z$, and $g(z) = e^{i\theta} z$ by the case of equality. Then $f = g \circ \varphi_a = e^{i\theta} \varphi_a$.
:::

The proof shows how the lemma is used in general: first move a point to $0$ with a map $\varphi_a$, then apply the lemma. The same steps give a form of the lemma with no fixed point.

## The Schwarz-Pick lemma

::: theorem thm:conf-schwarz-pick (Schwarz-Pick lemma)
Let $f \colon \mathbb{D} \to \mathbb{D}$ be holomorphic. For all $z, w \in \mathbb{D}$,
$$ \left| \frac{f(z) - f(w)}{1 - \overline{f(w)} f(z)} \right| \le \left| \frac{z - w}{1 - \bar w z} \right| , \qquad \frac{|f'(z)|}{1 - |f(z)|^2} \le \frac{1}{1 - |z|^2} . $$ {#eq:conf-schwarz-pick}
If equality holds in the first inequality for one pair $z \ne w$, or in the second one for one $z$, then $f$ is an automorphism of $\mathbb{D}$, and equality holds everywhere.
:::

::: proof
Fix $w$ and let $g = \varphi_{f(w)} \circ f \circ \varphi_{-w}$. It maps $\mathbb{D}$ into $\mathbb{D}$, and $g(0) = \varphi_{f(w)}(f(w)) = 0$. By the Schwarz lemma, $|g(\zeta)| \le |\zeta|$. Put $\zeta = \varphi_w(z)$. Then $g(\zeta) = \varphi_{f(w)}(f(z))$, and the inequality reads $|\varphi_{f(w)}(f(z))| \le |\varphi_w(z)|$, which is the first part of @eq:conf-schwarz-pick. For the second part use $|g'(0)| \le 1$ and the chain rule with @eq:conf-phi-derivative:
$$ g'(0) = \varphi_{f(w)}'(f(w)) \, f'(w) \, \varphi_{-w}'(0) = \frac{f'(w) (1 - |w|^2)}{1 - |f(w)|^2} . $$
In the case of equality $g$ is a turn by the Schwarz lemma, so $f = \varphi_{-f(w)} \circ g \circ \varphi_w$ is an automorphism.
:::

::: lean thm:conf-schwarz-pick
:::

The **Schwarz-Pick lemma** says that the quantity $\rho(z, w) = \big| \frac{z - w}{1 - \bar w z} \big|$ does not grow under holomorphic maps of the disc into itself, and that the automorphisms keep it. The second form measures lengths: a short curve at $z$ of Euclidean length $\ell$ has the "size" $\frac{2 \ell}{1 - |z|^2}$, and holomorphic maps do not increase it. The factor $2$ is a convention that makes the curvature of the geometry equal to $-1$.

## The hyperbolic distance

::: definition def:conf-hyperbolic-distance (Hyperbolic distance)
The **hyperbolic distance** on $\mathbb{D}$ is
$$ d(z, w) = \log \frac{1 + \rho(z, w)}{1 - \rho(z, w)} = 2 \operatorname{artanh} \rho(z, w) , \qquad \rho(z, w) = \left| \frac{z - w}{1 - \bar w z} \right| . $$ {#eq:conf-hyperbolic-distance}
:::

::: lean def:conf-hyperbolic-distance
:::

For $0 \le r < 1$ we get $d(0, r) = \log \frac{1 + r}{1 - r}$, which tends to $\infty$ as $r \to 1$. So the unit circle is infinitely far from each point of the disc. The same number is the integral $\int_0^r \frac{2 \, dt}{1 - t^2}$, the hyperbolic length of the segment $[0, r]$. One can show that $d(z, w)$ is the smallest hyperbolic length $\int_\gamma \frac{2 |dz|}{1 - |z|^2}$ of a curve from $z$ to $w$, and that $d$ is a [[metric]] on $\mathbb{D}$. We use these facts without proof.

::: corollary cor:conf-hyperbolic-contraction (Holomorphic maps do not increase distances)
Let $f \colon \mathbb{D} \to \mathbb{D}$ be holomorphic. Then $d(f(z), f(w)) \le d(z, w)$ for all $z, w \in \mathbb{D}$. The automorphisms of $\mathbb{D}$ keep $d$, so they are isometries of $(\mathbb{D}, d)$.
:::

::: proof
The function $t \mapsto 2 \operatorname{artanh} t$ increases on $[0, 1)$, so the first claim is @thm:conf-schwarz-pick. An automorphism $f$ and its inverse both do not increase $d$, so $f$ keeps $d$.
:::

::: lean cor:conf-hyperbolic-contraction
:::

With this distance the disc becomes a model of the hyperbolic plane of non-Euclidean geometry. The geodesics are the diameters and the arcs of circles that meet the unit circle at right angles, such as the images of the radii in @fig:conf-disc-automorphism. G2 treats this geometry, and here we use only the distance.

::: check chk:conf-schwarz
1. Let $f \colon \mathbb{D} \to \mathbb{D}$ be holomorphic with $f(0) = 0$ and $f(\frac12) = \frac12$. Find $f$.
2. Let $f \colon \mathbb{D} \to \mathbb{D}$ be holomorphic with $f(0) = \frac12$. How large can $|f'(0)|$ be?
3. Compute $d(0, \frac12)$ and $d(\frac12, -\frac12)$.
:::
