---
title: Isotopies extend
---

A symplectic motion is often known only on a small piece $K$ of $M$. Can we move the whole manifold in such a way that $K$ moves as we want? For motions of smooth manifolds without a form the answer is yes, by a cutoff of the field. A cutoff destroys the property that $i_X\omega$ is closed. But we can cut off the function in place of the field.

::: theorem thm:hflw-extension (Extension of an isotopy) {lean="none: Mathlib has no flows on manifolds with compact support and no symplectic manifolds"}
Let $K$ be a compact subset of a symplectic manifold $(M, \omega)$, and let $U$ be an open neighborhood of $K$. Let $\varphi \colon [0, 1] \times U \to M$ be smooth, let each $\varphi_t$ be a symplectic embedding, and let $\varphi_0$ be the inclusion. Let $X_t$ be the field on $\varphi_t(U)$ with $\partial_t\varphi_t = X_t \circ \varphi_t$. If $i_{X_t}\omega$ is exact on $\varphi_t(U)$ for each $t$, then there is a Hamiltonian $H$ with compact support in $M$ and an open neighborhood $V \subseteq U$ of $K$ such that
$$ \varphi_H^t(x) = \varphi_t(x) \qquad (0 \le t \le 1,\; x \in V) . $$ {#eq:hflw-extension}
:::

::: proof
*The moving set.* Let $\Phi(t, x) = (t, \varphi_t(x))$. This map from $[0, 1] \times U$ to $[0, 1] \times M$ is one to one, and its differential is invertible at each point. So it is a diffeomorphism onto an open subset $W$ of $[0, 1] \times M$. The set $C = \Phi([0, 1] \times K)$ is compact.

*The function on the moving set.* The forms $\alpha_t = \varphi_t^*(i_{X_t}\omega)$ on $U$ are exact and smooth in $(t, x)$. By @lem:hflw-primitive there are functions $G_t$ on $U$ with $dG_t = \alpha_t$, smooth in $(t, x)$. Let $\tilde H(t, \varphi_t(x)) = G_t(x)$. This is a smooth function on $W$, and $d\tilde H_t = i_{X_t}\omega$ on $\varphi_t(U)$.

*The cutoff.* Choose an open set $W' \subseteq W$ that contains $C$ and has a compact closure in $W$. There is an open set $O$ in $\mathbb{R} \times M$ with a compact closure that contains the closure of $W'$ and meets $[0, 1] \times M$ in a set whose closure is in $W$. By @prop:pou-cutoff on the manifold $\mathbb{R} \times M$ there is a smooth function with values in $[0, 1]$ that is $1$ on the closure of $W'$ and has its support in $O$. Let $\chi$ be its restriction to $[0, 1] \times M$. It is $1$ on $W'$ and has a compact support in $W$. Let $H = \chi\tilde H$ on $W$ and $H = 0$ outside $W$. This function is smooth and has compact support.

*The flow.* The open set $\Phi^{-1}(W')$ contains $[0, 1] \times K$. The interval is compact, so there is an open set $V \supseteq K$ in $U$ with $[0, 1] \times V \subseteq \Phi^{-1}(W')$. For $x \in V$ the curve $t \mapsto \varphi_t(x)$ stays in the set where $\chi = 1$. There $X_{H_t} = X_t$, so the curve solves the equation $y' = X_{H_t}(y)$. The solution with the initial value $x$ is unique, and this is @eq:hflw-extension.
:::

The cutoff must live on the moving set $W \subseteq [0, 1] \times M$, because $\tilde H_t$ is defined only on $\varphi_t(U)$. @fig:hflw-cutoff shows an example in which one cutoff serves for all times. A disc in the plane moves by the translations $z \mapsto z + (3t, 0)$, with the function $3p$. The orbits of the function with cutoff follow the disc, turn, and come back outside. So the area that the disc pushes away flows around it.

::: figure fig:hflw-cutoff {fig=g16-hflw-cutoff width=0.95}
Extension of the translation of a disc $K$. The three discs are $\varphi_t(K)$ at $t = 0, \frac12, 1$. (a) The function $\chi$ is $1$ inside the inner curve and $0$ outside the outer curve. (b) Levels of $H = 3\chi p$ with the directions of the flow. Inside the inner curve the levels are horizontal lines.
:::

::: pitfall pit:hflw-exact (Exactness is needed)
Let $M = \mathbb{R}/\mathbb{Z} \times \mathbb{R}$ with $\omega = dq \wedge dp$, and let $K$ be the circle $p = 0$. The maps $\varphi_t(q, p) = (q, p + t)$ are symplectic, and $i_{X_t}\omega = -dq$ is closed but not exact. No Hamiltonian $H$ with compact support has $\varphi_H^1(K) = \{ p = 1 \}$. Indeed the integral of the form $p\,dq$ over $\varphi_H^t(K)$ has the derivative $-\int_K (\varphi_H^t)^*dH_t = 0$, but it is $0$ for $K$ and $1$ for the circle $p = 1$.
:::

If $U$ can be chosen with $H^1(U) = 0$, for example as a ball, then the condition always holds. This gives the following result.

::: corollary cor:hflw-ball-isotopy (Embedded balls in ℝ^{2n}) {lean="none: Mathlib has no flows on manifolds with compact support and no symplectic manifolds"}
Let $B \subset \mathbb{R}^{2n}$ be a closed ball with center $0$. Let $\varphi$ and $\psi$ be symplectic embeddings of a neighborhood of $B$ in $(\mathbb{R}^{2n}, \omega_0)$. Then there is a Hamiltonian $H$ with compact support such that $\varphi_H \circ \varphi = \psi$ on a neighborhood of $B$.
:::

::: proof
It is enough to find for each $\varphi$ a Hamiltonian $H$ with compact support such that $\varphi_H = \varphi$ near $B$. For then $\varphi_F = \psi$ near $B$ for some $F$, and $\varphi_F \circ \varphi_H^{-1}$ is the map that we want, by @prop:hflw-group-rules.

Let $\varphi$ be defined on an open ball $U$ with center $0$ that contains $B$. Let $a = \varphi(0)$ and $A = d\varphi_0 \in \operatorname{Sp}(2n)$, and let $\kappa(z) = A^{-1}(\varphi(z) - a)$. So $\kappa(0) = 0$ and $d\kappa_0 = I$. For $0 \le t \le 1$ and $z \in U$ let
$$ \kappa_t(z) = \int_0^1 d\kappa_{utz}(z)\,du . $$ {#eq:hflw-alexander}
This is smooth in $(t, z)$. For $t > 0$ it is $\frac1t\kappa(tz)$, by the fundamental theorem of calculus, and $\kappa_0 = \mathrm{id}$. For $t > 0$ the map $\kappa_t$ is one to one, and its differential at $z$ is $d\kappa_{tz} \in \operatorname{Sp}(2n)$. So each $\kappa_t$ is a symplectic embedding.

The group $\operatorname{Sp}(2n)$ is a connected manifold (@thm:slin-pi1), so there is a smooth path $A_t$ in it from $A_0 = I$ to $A_1 = A$. Now let
$$ \varphi_t(z) = ta + A_t\kappa_t(z) . $$
These are symplectic embeddings of $U$, with $\varphi_0(z) = z$ and $\varphi_1 = \varphi$. The set $\varphi_t(U)$ is diffeomorphic to a ball, so the closed form $i_{X_t}\omega_0$ is exact on it (@thm:drc-poincare-lemma). The theorem gives $H$.
:::

The formula $\frac1t\kappa(tz)$ looks at $\kappa$ through a lens, because near $0$ a smooth map looks linear. This step is often called the Alexander trick. @fig:hflw-alexander shows it for a map of the plane.

::: figure fig:hflw-alexander {fig=g16-hflw-alexander width=0.98}
The maps $\frac1t\varphi(tz)$ for $\varphi(q, p) = (q + \frac12P, P)$ with $P = p + \frac12q^2$, at four values of $t$. Each picture shows the image of the unit disc with its circles and rays. All four images have the area $\pi$. At $t = 0$ the map is the linear map $d\varphi_0$.
:::

::: example ex:hflw-computed-extension (An extension by a program)
For the map $\varphi$ of @fig:hflw-alexander there is a shorter path from the identity. It is $\varphi_t(q, p) = (q + \frac t2P, P)$ with $P = p + \frac t2q^2$. This is a product of the flows of $\frac14p^2$ and $-\frac16q^3$, so @prop:hflw-group-rules gives the function
$$ \tilde H_t(q, p) = \tfrac14p^2 - \tfrac16\bigl( q - \tfrac t2p \bigr)^3 . $$
The program multiplies it with a cutoff that is $1$ on $\varphi_t(\{ |z| \le 1.2 \})$ and $0$ outside $\varphi_t(\{ |z| \le 1.8 \})$.

```go file=examples/G16/flows/flows.go region=extension
// Extended is the function of the shears times a cutoff on the moving disc.
// The cutoff is 1 for |z| <= 1.2 and 0 for |z| >= 1.8, where phi_t(z) = w.
func Extended(t float64, w Point) float64 {
    q := w[0] - t*w[1]/2
    p := w[1] - t*q*q/2
    chi := Smooth((1.8 - math.Hypot(q, p)) / 0.6)
    return chi * (w[1]*w[1]/4 - q*q*q/6)
}
```

We follow the field of this function numerically for one unit of time. For the points with $|z| \le 1.15$ in the test the result is $\varphi(z)$ up to $10^{-8}$, and points far away do not move.
:::

So in $\mathbb{R}^{2n}$ all symplectic embeddings of one closed ball are the same up to a Hamiltonian flow with compact support. The corollary does not say which sets contain such a ball. A ball of radius $R$ has no symplectic embedding in the cylinder $\{ |z_1| < r \}$ if $r < R$, although the volume of the cylinder is infinite. This is Gromov's theorem, and Chapter 10 proves it.

::: check chk:hflw-extension
1. Let $K$ be the closed unit disc in $\mathbb{R}^2$, and let $\varphi_t$ be the counterclockwise rotation by the angle $2\pi t$. Find $H$ as in @thm:hflw-extension. Is $\varphi_H$ the identity?
2. Let $K$ be a finite set. Show that the condition on $i_{X_t}\omega$ holds if $U$ is a union of small disjoint balls.
3. In polar coordinates let $\psi$ send $(|z|^2, \theta)$ to $(5 - |z|^2, -\theta)$ on the ring $1 \le |z| \le 2$. Show that $\psi$ keeps the area, and that no Hamiltonian flow with compact support has $\varphi_H = \psi$ on the ring.
:::
