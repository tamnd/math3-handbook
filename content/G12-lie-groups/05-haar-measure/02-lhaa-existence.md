---
title: Left Haar measure
---

In this chapter $G$ is a Lie group of dimension $n$ with the Lie algebra $\mathfrak{g}$. It has a countable base, as each manifold in G4, but it may have infinitely many components. Each open set of $G$ is a countable union of compact sets. So a Borel measure on $G$ that is finite on compact sets is a [[radon-measure|Radon measure]] by @thm:rmk-regular, and it is σ-finite. We can use Fubini's theorem for such measures.

For $g \in G$ and $A \subseteq G$ let $gA = \{ ga : a \in A \}$ and $Ag = \{ ag : a \in A \}$.

::: definition def:lhaa-left-haar (Left and right Haar measure)
A **left Haar measure** on $G$ is a Radon measure $\mu \ne 0$ on $G$ with $\mu(gA) = \mu(A)$ for all $g \in G$ and all Borel sets $A$. A right Haar measure has $\mu(Ag) = \mu(A)$ instead.
:::

This is the [[haar-measure|Haar measure]] of N6 for a Lie group. For a function this means $\int_G f(gx) \, d\mu(x) = \int_G f(x) \, d\mu(x)$ for each Borel function $f \ge 0$ and each $g \in G$. In $\mathbb{R}^n$ the group is commutative, and Lebesgue measure is an example.

::: example ex:lhaa-axb (The maps $ax + b$)
Let $G$ be the group of the maps $x \mapsto ax + b$ with $a > 0$, written $(a, b)$, with $(c, d)(a, b) = (ca, cb + d)$. Left multiplication by $(c, d)$ is an affine map of the half-plane with the determinant $c^2$, and it multiplies $a^2$ by $c^2$. So by @thm:cvar-change-of-variables the measure $\frac{da \, db}{a^2}$ is a left Haar measure. Right multiplication by $(c, d)$ is $(a, b) \mapsto (ac, ad + b)$, with the determinant $c$, and it multiplies $a$ by $c$. So $\frac{da \, db}{a}$ is a right Haar measure. No multiple of one is the other.

Let $Q$ be the box $1 \le a \le 2$, $0 \le b \le 1$. Its left measure is $\int_1^2 a^{-2} \, da = \frac12$. The left translates $(2^k, 2^k m) \, Q$ with $k, m \in \mathbb{Z}$ are the boxes $2^k \le a \le 2^{k+1}$, $2^km \le b \le 2^k(m + 1)$. They cover the half-plane, and all have the left measure $\frac12$ (@fig:lhaa-axb).
:::

::: figure fig:lhaa-axb {fig=g12-lhaa-axb width=0.9}
Left translates of the box $Q$ in the half-plane of the maps $ax + b$. Each box has the left Haar measure $\frac12$. Near the line $a = 0$ the boxes are small in the picture, because the density $a^{-2}$ is large there.
:::

## The measure of a form

A form of degree $n$ without zeros gives a positive measure, on an oriented manifold and also on one without an orientation.

::: lemma lem:lhaa-density (The measure of a form)
Let $M$ be a manifold of dimension $n$, and let $\omega$ be an $n$-form on $M$ that is nowhere $0$.

1. There is exactly one Borel measure $|\omega|$ on $M$ such that for each chart $x \colon U \to \mathbb{R}^n$ with $\omega = h \, dx^1 \wedge \dots \wedge dx^n$ and each Borel set $A \subseteq U$
$$ |\omega|(A) = \int_{x(A)} |h \circ x^{-1}| \, dm . $$ {#eq:lhaa-density}
It is a Radon measure, and each nonempty open set has a positive measure.
2. Let $F \colon M \to M$ be a diffeomorphism with $F^*\omega = u\,\omega$ for a function $u$. Then $|\omega|(F(A)) = \int_A |u| \, d|\omega|$ for all Borel sets $A$.
:::

::: proof
1\. If $y$ is another chart on $U$, then $h$ changes by the factor $\det D(x \circ y^{-1})$. By @thm:cvar-change-of-variables with the absolute value of this determinant, the integral is the same. So @eq:lhaa-density defines a measure on each chart domain, and two of them agree on the intersection. Cover $M$ by chart domains $U_1, U_2, \dots$ with compact closures in larger charts. The sets $V_i = U_i \setminus (U_1 \cup \dots \cup U_{i-1})$ are disjoint and cover $M$. So $|\omega|(A) = \sum_i |\omega|(A \cap V_i)$ is the only possible definition, and it is a measure with @eq:lhaa-density. Each $U_i$ has a finite measure, and a compact set is covered by finitely many $U_i$. A nonempty open set contains an open set in a chart, where the integral of $|h \circ x^{-1}| > 0$ is positive.

2\. Both sides are measures in $A$. So it is enough to take $A$ in a chart $(U, x)$ such that $F(U)$ lies in a chart $(V, y)$, with $\omega = h \, dx^1 \wedge \cdots$ and $\omega = k \, dy^1 \wedge \cdots$. Let $\varphi = y \circ F \circ x^{-1}$. Then $F^*\omega = u\omega$ says that $(k \circ F \circ x^{-1})\det D\varphi = (uh) \circ x^{-1}$. The change of variables $\varphi$ gives the claim.
:::

If $M$ is oriented and $\omega$ is a positive volume form, then $\int_M f \, d|\omega| = \int_M f\omega$ for continuous $f$ with compact support (@def:stk-integral).

## Existence and uniqueness

::: theorem thm:lhaa-haar (Haar measure of a Lie group)
Let $G$ be a Lie group of dimension $n$.

1. Let $\omega$ be a left-invariant $n$-form on $G$ with $\omega \ne 0$. Then $|\omega|$ is a left Haar measure.
2. If $\mu$ and $\nu$ are left Haar measures on $G$, then $\nu = c\mu$ with a number $c > 0$.
3. A left Haar measure is positive on nonempty open sets. It has a finite total mass exactly if $G$ is compact.
:::

::: proof
1\. Such a form exists. It has any value $\omega_e \ne 0$ at $e$, and $\omega_g = (L_{g^{-1}})^*\omega_e$. It is smooth and nowhere $0$. By @lem:lhaa-density with $F = L_g$ and $u = 1$ the measure is left-invariant.

3\. Let $\mu$ be a left Haar measure and $U$ a nonempty open set with $\mu(U) = 0$. Finitely many translates $gU$ cover a given compact set, so each compact set has the measure $0$. As $G$ is a countable union of compact sets, $\mu = 0$, a contradiction. If $G$ is compact, then $\mu(G) < \infty$. If not, take a compact neighborhood $U$ of $e$ and choose $g_1, g_2, \dots$ such that $g_{k+1}$ is not in the compact set $\bigcup_{i \le k} g_iUU^{-1}$. Then the sets $g_iU$ are disjoint, and they have the same positive measure. So $\mu(G) = \infty$.

2\. *Plan.* We write the integral of $f$ by $\mu$ as a product of an integral of a fixed function by $\mu$ and a number that contains only $\nu$. Let $f$ and $\varphi$ be continuous functions on $G$ with compact support and values in $[0, \infty)$, and let $\varphi \ne 0$. Let
$$ D(x) = \int_G \varphi(yx) \, d\nu(y) . $$
The function $y \mapsto \varphi(yx)$ is continuous with compact support and is positive on a nonempty open set. So $0 < D(x) < \infty$ by part 3. By @thm:fub-tonelli $D$ is a Borel function. The function $h(x, y) = f(x)\varphi(yx)/D(x)$ is a Borel function on $G \times G$ with values in $[0, \infty)$, and
$$ \int_G\!\int_G h(x, y) \, d\nu(y) \, d\mu(x) = \int_G f(x) \, d\mu(x) . $$
Now we change the left side in four steps. Exchange the integrals by @thm:fub-tonelli. Replace $x$ by $y^{-1}x$ in the integral by $\mu$. Exchange again. Replace $y$ by $xy$ in the integral by $\nu$. The left side becomes
$$ \int_G\!\int_G h\big( (xy)^{-1}x, \, xy \big) \, d\nu(y) \, d\mu(x) = \int_G\!\int_G h(y^{-1}, xy) \, d\nu(y) \, d\mu(x) . $$
Here $h(y^{-1}, xy) = f(y^{-1})\varphi(x)/D(y^{-1})$. We get
$$ \int_G f \, d\mu = \int_G \varphi \, d\mu \cdot \int_G \frac{f(y^{-1})}{D(y^{-1})} \, d\nu(y) . $$ {#eq:lhaa-ratio}
The last factor does not contain $\mu$. The same formula holds with $\nu$ in place of $\mu$. Since $\int\varphi \, d\mu > 0$ and $\int\varphi \, d\nu > 0$, we have $\int f \, d\nu = c\int f \, d\mu$ with $c = \int\varphi \, d\nu/\int\varphi \, d\mu$ for all $f$. So $\nu = c\mu$ by the uniqueness in @thm:rmk-riesz.
:::

The proof of part 2 uses Fubini's theorem for two different measures, and the left invariance of each once. N6 states the same theorem for all locally compact groups (@thm:rmk-haar). For them the existence needs another construction, because there are no forms.

Why did no sign appear? The form is left-invariant, so the maps $L_g$ preserve the orientation that it defines. A right translation can reverse this orientation. In $O(2)$ the right translation by a reflection does it. But $|\omega|$ contains only absolute values, so such a map can only change the measure by a positive factor. Section 5.3 finds this factor.

From now on $\mu_G$ is a left Haar measure on $G$. If $G$ is compact, we choose the one with $\mu_G(G) = 1$. If $G$ is discrete and infinite, we take the number of the elements. In an integral over $G$ we also write $dg$ for $d\mu_G(g)$.

::: check chk:lhaa-existence
1. Where does the proof of part 2 use that the measures are σ-finite?
2. Which left-invariant form gives the measure $da \, db/a^2$ of @ex:lhaa-axb? Express it by the forms $a^{-1}da$ and $a^{-1}db$.
3. Let $H$ be an open subgroup of $G$. Show that $\mu_G$, restricted to $H$, is a left Haar measure on $H$.
:::
