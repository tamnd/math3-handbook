---
title: The boundary point
---

## Hopf's lemma

Let $u$ be harmonic on $U$ and not constant, and let it have its maximum over $\bar U$ at a boundary point $z$. When we move from $z$ into $U$, the function decreases. So its derivative in the direction of $\nu$ is at least $0$. Hopf's lemma says more: it is positive.

::: theorem thm:plp-hopf (Hopf's boundary point lemma) {lean="none: Mathlib has no Hopf boundary point lemma and no interior ball condition"}
Let $B = B(c, R)$, let $z \in \partial B$ and $\nu = (z - c)/R$. Let $u$ be of class $C^2$ on $B$ and continuous on $B \cup \{z\}$, with $\Delta u \ge 0$ on $B$ and
$$ u(x) < u(z) \quad \text{for all } x \in B . $$
Then
$$ \liminf_{t \to 0^+} \frac{u(z) - u(z - t\nu)}{t} > 0 . $$ {#eq:plp-hopf}
In particular, if $u$ has the derivative $\partial_\nu u(z)$ from inside, it is positive.
:::

::: proof
The plan has three steps. Make the ball smaller, so that $u$ is continuous up to the whole sphere. Build a function $v$ on a ring that is $0$ on the outer sphere, has $\Delta v > 0$ and decreases outward with a positive rate. Then compare $u - u(z)$ with a multiple of $-v$.

*Step 1.* The ball with center $\frac12(c + z)$ and radius $\frac{R}{2}$ has $z$ on its boundary, with the same $\nu$. Its closure lies in $B \cup \{z\}$. So we can replace $B$ by this ball. Then $u$ is continuous on $\bar B$, and $u < u(z)$ on $\bar B$ except at $z$. We write $R$ again for the new radius and move the center to $0$.

*Step 2.* Let $A = \{ x : \frac{R}{2} < |x| < R \}$, and for $\alpha > 0$ let
$$ v(x) = e^{-\alpha |x|^2} - e^{-\alpha R^2} . $$ {#eq:plp-barrier}
Then $v = 0$ for $|x| = R$ and $v > 0$ in $A$. From $\partial v/\partial x_j = -2\alpha x_j e^{-\alpha |x|^2}$ we get
$$ \Delta v = e^{-\alpha |x|^2} \big( 4\alpha^2 |x|^2 - 2n\alpha \big) . $$
On $A$ we have $4\alpha^2 |x|^2 \ge \alpha^2 R^2$. So with $\alpha = 4n/R^2$ the bracket is at least $\alpha (\alpha R^2 - 2n) = 2n\alpha > 0$, and $\Delta v > 0$ on $A$.

*Step 3.* The sphere $|x| = \frac{R}{2}$ is compact, and $u < u(z)$ on it. So there is an $m > 0$ with $u \le u(z) - m$ there. Choose $\eta > 0$ so small that $\eta v \le m$ on this sphere, and let
$$ w = u - u(z) + \eta v $$
on $\bar A$. On the inner sphere $w \le -m + m = 0$. On the outer sphere $v = 0$ and $w = u - u(z) \le 0$. Further $\Delta w \ge \eta \Delta v > 0$ on $A$. By @lem:plp-weak-maximum, $w \le 0$ on $A$. For small $t > 0$ this gives at the point $z - t\nu \in A$
$$ \frac{u(z) - u(z - t\nu)}{t} \ge \eta \, \frac{v(z - t\nu)}{t} \longrightarrow -\eta \, \partial_\nu v(z) = 2\eta \alpha R e^{-\alpha R^2} > 0 \qquad (t \to 0^+) . $$
So the lower limit is at least $2 \eta \alpha R e^{-\alpha R^2}$.
:::

This is **Hopf's boundary point lemma**, and @fig:plp-hopf shows its proof. A function such as $v$, which controls another one near a boundary point, is called a barrier. Chapter 4 uses barriers again. The ring matters: at the center of the ball $\Delta v = -2n\alpha < 0$.

::: figure fig:plp-hopf {fig=n9-plp-hopf width=0.95}
The proof of Hopf's lemma. (a) The ring $A$ between the spheres of radius $\frac{R}{2}$ and $R$, and the boundary point $z$ with the normal $\nu$. (b) Along the radius to $z$, for $u = x_1$ in the plane with $R = 1$: the graph of $u - u(z)$ stays below $-\eta v$, which arrives at $z$ with a positive slope. Here $\alpha = 4.5$ and $\eta = 1.59$. Each $\alpha > 4$ makes $\Delta v > 0$ on this ring, so this smaller value also works.
:::

::: example ex:plp-hopf-hypotheses (What the hypotheses do)
For $u = x_1$ on the unit ball, $z = (1, 0, \dots, 0)$ is the maximum point, and $\partial_\nu u(z) = 1$. For the function $u = -(1 - x_1)^2$ on the same ball the derivative at $z$ is $0$, although $u < u(z)$ inside. The lemma does not apply, since $\Delta u = -2 < 0$. At a corner of $U$ there is no ball in $U$ that touches the corner. There a harmonic function can have a maximum with the derivative $0$ (@exr:plp-corner).
:::

## The Neumann problem

::: definition def:plp-neumann (Neumann problem)
Let $U$ be bounded and open with a boundary of class $C^1$. The **Neumann problem for the Laplace equation** with the data $f$ on $U$ and $h$ on $\partial U$ is to find $u$ with
$$ -\Delta u = f \ \text{ on } U , \qquad \partial_\nu u = h \ \text{ on } \partial U . $$ {#eq:plp-neumann}
Here $u$ is of class $C^2$ on $U$ and of class $C^1$ up to the boundary: $u$ and its first derivatives extend continuously to $\bar U$. The derivative $\partial_\nu u$ is $\nabla u \cdot \nu$ with the extended gradient.
:::

::: lean def:plp-neumann
:::

For a steady temperature, $h = 0$ means a boundary that lets no heat through. If $u$ is a solution, $u + C$ is a solution for each constant $C$. And the data must fit. If $\partial U$ is smooth and $u$ is smooth up to it, the divergence theorem gives $\int_{\partial U} h \, dS = -\int_U f \, dx$ (@ex:pcl-neumann has the case $f = 0$). Are there solutions that differ by more than a constant?

We say that $U$ has an interior ball at $z \in \partial U$ if there is a ball $B \subseteq U$ with $z \in \partial B$. If $\partial U$ is of class $C^1$, the tangent planes of $\partial B$ and $\partial U$ at $z$ agree. So the outward normals of $B$ and $U$ at $z$ agree too. A boundary of class $C^2$ has an interior ball at each point [@gilbargtrudinger2001, Section 3.2].

::: corollary cor:plp-neumann (Uniqueness up to a constant) {lean="none: needs the Green identities on a domain with a normal derivative, which Mathlib does not have"}
Let $U$ be bounded, open and connected, with a boundary of class $C^1$ and an interior ball at each boundary point. Let $u_1$ and $u_2$ solve the Neumann problem @eq:plp-neumann with the same data $f$ and $h$. Then $u_1 - u_2$ is constant.
:::

::: proof
The function $w = u_1 - u_2$ is harmonic on $U$ and of class $C^1$ up to the boundary, with $\partial_\nu w = 0$. Suppose that $w$ is not constant. It has a maximum on the compact set $\bar U$, and by part 1 of @thm:plp-strong-maximum no point of $U$ is a maximum point. So there is a maximum point $z \in \partial U$, and $w(x) < w(z)$ for all $x \in U$.

Let $B \subseteq U$ be an interior ball at $z$. By @thm:plp-hopf the lower limit of $\frac1t \big( w(z) - w(z - t\nu) \big)$ is positive. But this quotient has the limit $\partial_\nu w(z)$. Indeed
$$ \frac{w(z) - w(z - t\nu)}{t} = \frac1t \int_0^t \nabla w(z - s\nu) \cdot \nu \, ds , $$
and $\nabla w$ is continuous on $\bar U$. So $\partial_\nu w(z) > 0$, which is a contradiction.
:::

If $U$ is not connected, one gets a constant on each component, and the constants can differ.

For smooth data that fit and a smooth connected $U$ there is a solution. The methods of Chapter 8 lead to the proof.

::: check chk:plp-hopf
1. Let $u$ be harmonic near the closed unit ball and not constant, with a minimum over the ball at the boundary point $z$. What is the sign of $\partial_\nu u(z)$?
2. For which $f = \text{const}$ can the problem $-\Delta u = f$ on the unit ball of $\mathbb{R}^n$, $\partial_\nu u = 1$, have a solution? Find one.
3. Why does the proof of @thm:plp-hopf not use $v$ on the whole ball?
:::
