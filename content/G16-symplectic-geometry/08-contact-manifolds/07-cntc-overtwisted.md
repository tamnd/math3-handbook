---
title: Two kinds of contact structures
---

By Darboux's theorem all contact structures look the same near a point. Do they look the same on all of $\mathbb{R}^3$? Bennequin's inequality, which is stated without proof, gives the answer no. We need a second structure for which the inequality fails.

In cylindrical coordinates the standard structure can be written as the kernel of $dz + r^2 \, d\theta$, by the coordinate $v$ in the proof of @prop:cntc-legendrian-approximation and a scaling. On the axis the plane is horizontal. Along a ray from the axis it turns about this ray, and at the distance $r$ it has turned by the angle $\arctan r$. So it never reaches a quarter turn. The new structure turns without end. It is the kernel of
$$ \eta = \cos r \, dz + r\sin r \, d\theta , $$ {#eq:cntc-overtwisted}
and at the distance $r$ its plane has turned by the angle $r$. @fig:cntc-overtwisted shows the planes along a ray. At $r = \pi$ the plane is horizontal again, upside down.

::: definition def:cntc-overtwisted (Overtwisted contact structure) {lean="none: Mathlib has no contact manifolds"}
Let $\xi$ be a contact structure on a manifold $N$ of dimension $3$. An **overtwisted disc** is an embedded closed disc $D \subset N$ with $T_xD = \xi_x$ at each point $x$ of its boundary circle. If there is such a disc, $\xi$ is called *overtwisted*, and otherwise *tight*.
:::

The boundary of an overtwisted disc is a Legendrian knot. Along this knot the planes do not turn at all against the disc.

::: proposition prop:cntc-overtwisted-disc (An overtwisted disc) {lean="none: Mathlib has no contact manifolds"}
1. The form $\eta$ is a contact form on $\mathbb{R}^3$, and $D = \{z = 0, \, r \le \pi\}$ is an overtwisted disc for $\ker\eta$.
2. If Bennequin's inequality @eq:cntc-bennequin is granted, there is no overtwisted disc for the standard structure $\ker\alpha_0$.

So, if the inequality is granted, there is no contactomorphism between the two structures.
:::

::: proof
*Part 1.* We have $r\sin r \, d\theta = \frac{\sin r}{r}(x \, dy - y \, dx)$, and $\cos r$ and $\frac{\sin r}{r}$ are smooth functions of $r^2$. So $\eta$ is smooth on $\mathbb{R}^3$. For $r > 0$
$$ \eta \wedge d\eta = (r + \sin r\cos r) \, dr \wedge d\theta \wedge dz = \Big(1 + \frac{\sin r\cos r}{r}\Big) \, dx \wedge dy \wedge dz . $$
Since $|\sin r\cos r| < r$, the factor is positive. At $r = 0$ its limit is $2$. So $\eta$ is a contact form. At $r = \pi$ we have $\eta = -dz$. So the plane there is horizontal, and it is the tangent plane of $D$.

*Part 2.* Let $D$ be an overtwisted disc for $\ker\alpha_0$ with the boundary $L$. Then $L$ is a Legendrian knot, and it bounds a disc, so $g = 0$. By @eq:cntc-bennequin $\operatorname{tb}(L) \le -1$. We show that $\operatorname{tb}(L) = 0$, a contradiction.

Along $L$ the tangent planes of $D$ are the planes $\xi_x$, and $\partial_z$ is transversal to them. So we can extend $D$ a little beyond $L$, and near $L$ the surface and its copies moved by small multiples of $\partial_z$ are disjoint. The rest of $D$ has a positive distance from $L$. So for small $\varepsilon > 0$ the knot $L' = L + \varepsilon\partial_z$ does not meet $D$. Let $j$ be an embedding of the unit disc onto $D$. The maps $\Gamma$ of @eq:cntc-linking for the curves $s \mapsto j(\tau e^{2\pi is})$ and $L'$ are defined for all $\tau \in [0, 1]$, because $L'$ does not meet $D$. This is a homotopy. At $\tau = 0$ the map does not depend on $s$. So it has no regular value in its image, and its degree is $0$ (@prop:drc-degree-count). So $\operatorname{tb}(L) = \operatorname{lk}(L, L') = 0$.
:::

::: figure fig:cntc-overtwisted {fig=g16-cntc-overtwisted width=0.95}
The structure $\ker\eta$. (a) The planes along a ray, seen from far out on the ray toward the axis, as lines at $r = 0, \frac\pi4, \dots, \pi$. Each arrow points to the side on which $\eta$ is positive. (b) The disc $r \le \pi$ in the plane $z = 0$. Along its boundary the planes of $\xi$ are tangent to the disc.
:::

Both kinds exist in great number on closed manifolds. The following facts are stated without proof.

- *Existence.* Martinet proved in 1971 that each closed orientable manifold of dimension $3$ has a contact structure [@martinet1971]. With a method of Lutz one finds a contact structure in each homotopy class of plane fields [@geiges2006].
- *Overtwisted structures.* In 1989 Eliashberg classified them on closed manifolds of dimension $3$ [@eliashberg1989]. Take a closed connected manifold with an orientation. Each homotopy class of oriented plane fields contains exactly one overtwisted structure with $\alpha \wedge d\alpha > 0$, up to isotopy. So these structures carry no more information than the topology of plane fields.
- *Higher dimensions.* Borman, Eliashberg and Murphy defined overtwisted structures in all odd dimensions and proved a theorem of the same kind [@bormaneliashbergmurphy2015]. As a result, a closed manifold of odd dimension has a contact structure as soon as it passes a condition of topology. Its tangent bundle must split into a trivial line bundle and a symplectic vector bundle.
- *Loose Legendrian submanifolds.* In dimension at least $5$ Murphy found a class of Legendrian submanifolds, called loose, whose isotopy classes are also determined by topology only [@murphy2012].

The common method is the h-principle, which the volume on homotopy principles treats: a condition on derivatives is first solved formally, and then the formal solution is deformed to a true one. This is the flexible side of the subject. Tight structures are the rigid side. To see that a structure is tight one needs a bound such as Bennequin's, and the later proofs use holomorphic curves.

::: check chk:cntc-overtwisted
1. Compute $d\eta$ and verify the formula for $\eta \wedge d\eta$.
2. Are the circles $z = 0$, $r = 2\pi$ and $z = 0$, $r = \frac\pi2$ Legendrian for $\eta$?
3. Show that there is no overtwisted disc for $\ker\eta$ in the region $r < \frac\pi2$. Compare $r\tan r \, d\theta$ with $\rho^2 \, d\theta$.
:::
