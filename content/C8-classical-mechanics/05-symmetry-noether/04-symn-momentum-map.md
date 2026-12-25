---
title: Momentum maps
---

The rotations of space have three independent axes, so they give three integrals. A [[lie-group|Lie group]] $G$ of dimension $d$ gives $d$ integrals. They are the components of one map with values in a vector space of dimension $d$ [@marsdenratiu1999, Chapters 11 and 12; @arnold1989, Appendix 5].

## The definition

Let $G$ act smoothly on $Q$ from the left. For $\xi$ in the [[lie-algebra-of-group|Lie algebra]] $\mathfrak{g}$ let $\xi_Q$ be the infinitesimal generator
$$ \xi_Q(p) = \frac{d}{ds}\Big|_{s=0} \exp(s\xi) \cdot p , $$ {#eq:symn-xi-q}
which G4 writes $V_\xi$ (@eq:lgp-generator). It is the image of $\xi$ under the derivative at $e$ of the map $g \mapsto g \cdot p$, so it is linear in $\xi$. We say that $G$ keeps $L$ if each map $p \mapsto g \cdot p$ is a symmetry of $(Q, L)$.

::: definition def:symn-momentum-map (Momentum map)
The **momentum map** of the action is the map $J \colon TQ \to \mathfrak{g}^*$ into the [[dual-space|dual space]] of $\mathfrak{g}$ with
$$ \langle J(p, v), \xi\rangle = \Bigl\langle\frac{\partial L}{\partial v}(p, v), \xi_Q(p)\Bigr\rangle , \qquad \xi \in \mathfrak{g} . $$ {#eq:symn-momentum-map}
:::

::: lean def:symn-momentum-map
:::

For each $\xi$ the number $\langle J, \xi\rangle$ is the function $I_{\xi_Q}$ of @def:symn-noether-integral. The definition does not need that $G$ keeps $L$. The next theorem does.

::: theorem thm:symn-momentum-map (The momentum map is constant on motions)
Let $G$ act on $Q$ and keep $L$. Then $J$ is constant along each motion of $(Q, L)$. If $L$ does not depend on $t$ and $W$ is invertible on $TQ$, each component of $J$ in a basis of $\mathfrak{g}^*$ is a first integral.
:::

::: proof
Fix $\xi \in \mathfrak{g}$. By @thm:lgp-exponential, $s \mapsto \exp(s\xi)$ is a one-parameter subgroup of $G$. So $h_s(p) = \exp(s\xi) \cdot p$ is a one-parameter group of symmetries with the generator $\xi_Q$. By @thm:symn-noether, $\langle J, \xi\rangle$ is constant along each motion. This holds for all $\xi$ in a basis of $\mathfrak{g}$, and these numbers determine $J$.
:::

::: lean thm:symn-momentum-map
:::

::: example ex:symn-so2 (Rotations of the plane)
Let $G = SO(2)$ act on $Q = \mathbb{R}^2$ by rotations, and let $L = \frac12m\lvert\mathbf{v}\rvert^2 - U(\lvert\mathbf{x}\rvert)$ with $U(\lvert\mathbf{x}\rvert)$ smooth. The Lie algebra has dimension $1$. Its element $\xi$ is the rotation at the rate $\xi$, so $\exp(s\xi)$ is the rotation by the angle $s\xi$ and
$$ \xi_Q(\mathbf{x}) = \xi\,(-x_2, x_1) . $$
With $\partial L/\partial\mathbf{v} = m\mathbf{v}$, the momentum map is
$$ \langle J(\mathbf{x}, \mathbf{v}), \xi\rangle = \xi\,m(x_1v_2 - x_2v_1) . $$ {#eq:symn-so2}
So $J$ is the angular momentum, when we identify $\mathfrak{g}^*$ with $\mathbb{R}$. At the origin every $\xi_Q$ is $0$, and $J = 0$ there. The polar angle has no value at the origin, but $J$ is defined on all of $TQ$.
:::

## How J changes under the group

If you turn a motion, its angular momentum turns with it. For a general group the statement needs the action of $G$ on its own Lie algebra. For $g \in G$ let $\mathrm{Ad}_g \colon \mathfrak{g} \to \mathfrak{g}$ be the derivative at $e$ of $h \mapsto ghg^{-1}$. For a matrix group, $\mathrm{Ad}_g\xi = g\xi g^{-1}$. The group acts on $\mathfrak{g}^*$ from the left by $(g \cdot \mu)(\xi) = \mu(\mathrm{Ad}_{g^{-1}}\xi)$. The inverse is needed to get a left action.

::: proposition prop:symn-equivariance (The momentum map follows the action)
Let $G$ act on $Q$ and keep $L$, and let $g \cdot (p, v)$ be the tangent lift of $p \mapsto g \cdot p$. Then
$$ \langle J(g \cdot (p, v)), \xi\rangle = \langle J(p, v), \mathrm{Ad}_{g^{-1}}\xi\rangle , \qquad g \in G , \ \xi \in \mathfrak{g} . $$ {#eq:symn-equivariance}
:::

::: lean prop:symn-equivariance
:::

In plain words: first act on the state with $g$ and then take $J$, or first take $J$ and then act with $g$ on $\mathfrak{g}^*$. The result is the same. You prove this in @exr:symn-equivariance. For a commutative group $\mathrm{Ad}_g$ is the identity, and $J$ does not change at all. This is the case in @ex:symn-so2.

::: proposition prop:symn-so3 (The momentum map of the rotations is the angular momentum)
Let $Q$ be an open set of $(\mathbb{R}^3)^N$ that is kept by $R \cdot (\mathbf{x}_1, \dots, \mathbf{x}_N) = (R\mathbf{x}_1, \dots, R\mathbf{x}_N)$, $R \in SO(3)$. Let $L = \frac12\sum_i m_i\lvert\mathbf{v}_i\rvert^2 - U(\mathbf{x})$. Identify $\mathfrak{so}(3)$ with $\mathbb{R}^3$ by $\mathbf{w} \mapsto \hat{\mathbf{w}}$, and its dual with $\mathbb{R}^3$ by the dot product. Then
$$ J(\mathbf{x}, \mathbf{v}) = \mathbf{M} = \sum_i m_i\,\mathbf{x}_i \times \mathbf{v}_i , \qquad \mathbf{M}(R\mathbf{x}, R\mathbf{v}) = R\,\mathbf{M}(\mathbf{x}, \mathbf{v}) . $$ {#eq:symn-so3}
If $U(R\mathbf{x}) = U(\mathbf{x})$ for all $R$, then $\mathbf{M}$ is constant along each motion.
:::

::: proof
By @prop:lgp-so3-cross, $\mathbf{w} \mapsto \hat{\mathbf{w}}$ with $\hat{\mathbf{w}}\mathbf{x} = \mathbf{w} \times \mathbf{x}$ is an isomorphism of $\mathbb{R}^3$ onto $\mathfrak{so}(3)$. So the generator of $\xi = \hat{\mathbf{w}}$ is $\xi_Q(\mathbf{x}) = (\mathbf{w} \times \mathbf{x}_i)_i$. The covector $\partial L/\partial v$ is $(m_i\mathbf{v}_i)_i$. As in @ex:symn-shift-rotation,
$$ \langle J, \hat{\mathbf{w}}\rangle = \sum_i m_i\mathbf{v}_i \cdot (\mathbf{w} \times \mathbf{x}_i) = \mathbf{w} \cdot \mathbf{M} . $$
This is the first formula. The second one holds since $(R\mathbf{a}) \times (R\mathbf{b}) = R(\mathbf{a} \times \mathbf{b})$ for $R \in SO(3)$. If $U$ is invariant, $SO(3)$ keeps $L$, and @thm:symn-momentum-map gives the last statement.
:::

::: lean prop:symn-so3
:::

The second formula agrees with @eq:symn-equivariance. For matrices $R^{-1}\hat{\mathbf{w}}R$ is the hat of $R^{-1}\mathbf{w}$, and $\mathbf{M} \cdot R^{-1}\mathbf{w} = R\mathbf{M} \cdot \mathbf{w}$. The proposition also explains why an angular momentum is a vector only in dimension $3$. In $\mathbb{R}^n$ it is an element of the dual of $\mathfrak{so}(n)$, which has the dimension $n(n-1)/2$.

## The ten integrals

Now take the whole Galilean group. It has dimension $10$ (@eq:nwtn-galilean): three shifts, three rotations, one shift of time and three uniform motions.

::: proposition prop:symn-ten-integrals (Ten integrals of $N$ points)
Let $Q \subseteq (\mathbb{R}^3)^N$ be the set of positions without collisions. Let $U \colon Q \to \mathbb{R}$ be smooth and let the forces be $\mathbf{F}_i = -\partial U/\partial\mathbf{x}_i$.

1. If the law is Galilean invariant (@prop:nwtn-galilean-invariance), then $U(R\mathbf{x}_1 + \mathbf{b}, \dots, R\mathbf{x}_N + \mathbf{b}) = U(\mathbf{x}_1, \dots, \mathbf{x}_N)$ for all $R \in SO(3)$ and $\mathbf{b} \in \mathbb{R}^3$.
2. If $U$ has this property, then the components of $\mathbf{P}$ and $\mathbf{M}$ and the energy $E = T + U$ are constant along each motion. They are seven functions on $TQ$.
3. The three components of $\mathbf{K} = m\mathbf{X} - t\mathbf{P}$ are also constant along each motion, where $m = \sum_i m_i$ and $\mathbf{X}$ is the center of mass. They depend on $t$, and $\mathbf{K} = m\mathbf{X}(0)$.
:::

::: lean prop:symn-ten-integrals
:::

You prove this in @exr:symn-ten-integrals. The boosts give $\mathbf{K}$, as @prop:symn-boost will show. The hypothesis is a potential. For forces without a potential we still have parts of the result. If the forces come in pairs $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$, then $\mathbf{P}$ and $\mathbf{K}$ are constant (@prop:nwtn-momentum). If each $\mathbf{F}_{ij}$ also points along the line through the two points, then $\mathbf{M}$ is constant, since the torques of a pair add to $(\mathbf{x}_i - \mathbf{x}_j) \times \mathbf{F}_{ij} = \mathbf{0}$. The energy needs more: friction between two points along their line keeps $\mathbf{P}$, $\mathbf{K}$ and $\mathbf{M}$, but $E$ falls.

::: algorithm alg:symn-integrals (The ten integrals of $N$ points)
1. input: masses $m_i > 0$, distinct positions $\mathbf{x}_i$, velocities $\mathbf{v}_i$, the time $t$, and the potential energy $u_{ij}(r)$ of each pair, defined for $r > 0$
2. set $\mathbf{P} = \mathbf{M} = \mathbf{K} = \mathbf{0}$ and $E = 0$
3. for $i = 1, \dots, N$:
4. $\quad$ set $\mathbf{q} = m_i\mathbf{v}_i$
5. $\quad$ add $\mathbf{q}$ to $\mathbf{P}$, $\mathbf{x}_i \times \mathbf{q}$ to $\mathbf{M}$, $m_i\mathbf{x}_i$ to $\mathbf{K}$ and $\frac12\mathbf{q} \cdot \mathbf{v}_i$ to $E$
6. $\quad$ for each $j < i$ add $u_{ij}(\lvert\mathbf{x}_i - \mathbf{x}_j\rvert)$ to $E$
7. return $\mathbf{P}$, $\mathbf{M}$, $\mathbf{K} - t\mathbf{P}$ and $E$
:::

The Go package `examples/C8/noether` has this algorithm. In the code `l` is $\mathbf{M}$, `k` is $\mathbf{K}$, and `u` is the pair potential.

```go file=examples/C8/noether/noether.go region=integrals
for i := range m {
    q := v[i].Scale(m[i])
    p = p.Add(q)
    l = l.Add(x[i].Cross(q))
    k = k.Add(x[i].Scale(m[i]))
    e += q.Dot(v[i]) / 2
    for j := 0; j < i; j++ {
        e += u(i, j, x[i].Add(x[j].Scale(-1)).Norm())
    }
}
return p, l, k.Add(p.Scale(-t)), e
```

::: example ex:symn-three-bodies (The ten integrals of three bodies)
Three bodies attract each other with $u_{ij} = -m_im_j/r$. At $t = 0$ let

| Body | $m_i$ | $\mathbf{x}_i$ | $\mathbf{v}_i$ |
| --- | --- | --- | --- |
| 1 | $3$ | $(0, 0, 0)$ | $(0, 0, 0)$ |
| 2 | $2$ | $(2, 1, 0)$ | $(-1, 1, 0)$ |
| 3 | $1$ | $(-1, 2, 1)$ | $(-1, 0, 1)$ |

Then $\mathbf{P} = (-2, 2, 0) + (-1, 0, 1) = (-3, 2, 1)$ and $\mathbf{M} = (0, 0, 6) + (2, 0, 2) = (2, 0, 8)$. Next $\mathbf{K} = (4, 2, 0) + (-1, 2, 1) = (3, 4, 1)$. The energy is
$$ E = 3 - \frac{6}{\sqrt5} - \frac{3}{\sqrt6} - \frac{2}{\sqrt{11}} = -1.51105 . $$
The center of mass moves on the line $\mathbf{X}(t) = \frac16(3, 4, 1) + \frac t6(-3, 2, 1)$. @fig:symn-three-body shows the motion up to $t = 5$, computed with the Runge-Kutta method. The total momentum is constant to rounding.
:::

::: figure fig:symn-three-body {fig=c8-symn-three-body width=0.85}
The three bodies of @ex:symn-three-bodies, seen along the $z$ axis, for $0 \le t \le 5$. The paths curve around each other. Their center of mass (dashed) moves on a line, and the ticks on it are at equal times.
:::

Why is the momentum exact and the energy not? Each stage of a Runge-Kutta method adds up velocities and forces, and the forces add to $\mathbf{0}$. So the method keeps every linear integral. Angular momentum and energy are not linear, and the method makes an error in them that you measure in @exr:symn-three-bodies.

::: check chk:symn-momentum-map
1. The group $\mathbb{R}^2$ acts on the plane by shifts. Find the momentum map for $L = \frac12m\lvert\mathbf{v}\rvert^2$.
2. Let $\mathbf{M} = (0, 0, 2)$ for a state. Turn the state by $90$ degrees about the $x$ axis, with $\mathbf{e}_2 \mapsto \mathbf{e}_3$. Find the new $\mathbf{M}$.
3. Three bodies move in the field of a fixed sun at the origin, and attract each other. Which of the ten quantities are still constant?
:::
