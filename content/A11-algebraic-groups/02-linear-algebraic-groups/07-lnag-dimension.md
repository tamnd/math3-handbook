---
title: Dimension
---

In Section 2.1 we found $\dim \mathrm{SL}_2 = 3$ as the sum of the dimension of an orbit and that of a stabilizer. For homomorphisms and for orbits this sum always holds, by the theorem on the dimension of fibres of G7 (@thm:vdim-fibres).

## Kernel and image

::: theorem thm:lnag-homomorphism-dimension (Dimension of kernel and image) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $\varphi \colon G \to H$ be a homomorphism of algebraic groups. Then
$$ \dim G = \dim \ker \varphi + \dim \varphi(G) , $$ {#eq:lnag-dimension}
and $\varphi(G^\circ) = \varphi(G)^\circ$.
:::

*Plan of the proof.* The image of $G^\circ$ is closed, irreducible and of finite index in $\varphi(G)$, so it is $\varphi(G)^\circ$. Each fibre of $\varphi$ on $G^\circ$ is a coset of $\ker \varphi \cap G^\circ$, so all fibres have the same dimension. Then @thm:vdim-fibres for $G^\circ \to \varphi(G^\circ)$ gives the sum.

::: proof
*The identity component.* By @prop:lnag-image, $\varphi(G)$ and $\varphi(G^\circ)$ are closed subgroups of $H$. The set $\varphi(G^\circ)$ is irreducible and contains $e$, so $\varphi(G^\circ) \subseteq \varphi(G)^\circ$. If $G = \bigcup_{i \le t} g_iG^\circ$, then $\varphi(G) = \bigcup_i \varphi(g_i)\varphi(G^\circ)$, so $\varphi(G^\circ)$ has finite index in $\varphi(G)$. By @thm:lnag-identity-component, part 4, it contains $\varphi(G)^\circ$.

*The fibres.* Let $N = \ker \varphi$ and $N' = N \cap G^\circ$. Then $N'$ is a closed subgroup of finite index in $N$, so it contains $N^\circ$ and $\dim N' = \dim N$. Let $\psi \colon G^\circ \to \varphi(G^\circ)$ be the restriction of $\varphi$. For $y = \varphi(g)$ with $g \in G^\circ$, the fibre $\psi^{-1}(y)$ is $gN'$, an isomorphic copy of $N'$. So each fibre of $\psi$ has pure dimension $\dim N$.

*The sum.* The morphism $\psi$ is onto, and $G^\circ$ and $\varphi(G^\circ)$ are irreducible. Let $r = \dim G^\circ = \dim G$ and $s = \dim \varphi(G^\circ) = \dim \varphi(G)$. By @thm:vdim-fibres, part 2, there is a nonempty open set over which the fibres have pure dimension $r - s$. So $\dim N = r - s$, which is @eq:lnag-dimension.
:::

::: example ex:lnag-det-dimension (The determinant)
The map $\det \colon \mathrm{GL}_n \to \mathbb{G}_m$ is onto, with the kernel $\mathrm{SL}_n$. So $n^2 = \dim \mathrm{SL}_n + 1$, and $\dim \mathrm{SL}_n = n^2 - 1$ again. On Lie algebras $d(\det) = \operatorname{tr}$, with the kernel $\mathfrak{sl}_n$, in agreement with @prop:lnag-centralizer-lie, part 3.
:::

::: example ex:lnag-ad-image (The image of $\operatorname{Ad}$)
Let $G = \mathrm{SL}_2$. If $\operatorname{Ad}(g) = 1$, then $g$ commutes with $e$ and $f$, so $g$ is upper and lower triangular with equal diagonal entries, and $g = \pm 1$. So $\ker \operatorname{Ad}$ is finite, and $\operatorname{Ad}(\mathrm{SL}_2)$ is a closed connected subgroup of dimension $3$ of $\mathrm{GL}(\mathfrak{sl}_2) \cong \mathrm{GL}_3$.
:::

## The dimension of an orbit

::: corollary cor:lnag-orbit-dimension (Dimension of an orbit) {lean="none: Mathlib has no actions of algebraic groups on varieties as sets of points"}
Let $G$ act on a variety $X$, and let $x \in X$. Then $\dim Gx = \dim G - \dim G_x$.
:::

::: proof
Let $Y = \overline{G^\circ x}$ and let $\psi \colon G^\circ \to Y$ be $g \mapsto gx$, a dominant morphism of irreducible varieties. By the proof of @prop:lnag-orbit, $\dim Gx = \dim Y$. For $y = gx$ with $g \in G^\circ$, the fibre $\psi^{-1}(y)$ is $g(G_x \cap G^\circ)$. As in the proof of @thm:lnag-homomorphism-dimension, it has pure dimension $\dim G_x$. By @thm:vdim-fibres, part 2, some fibre over a point of $G^\circ x$ has pure dimension $\dim G - \dim Y$. So $\dim G_x = \dim G - \dim Gx$.
:::

::: example ex:lnag-nilpotent-dimension (Nilpotent orbits of $\mathrm{GL}_3$)
Let $N$ be nilpotent of Jordan type $\lambda = (\lambda_1 \ge \lambda_2 \ge \dots)$. Its stabilizer in $\mathrm{GL}_n$ is the open subset $\det \neq 0$ of the linear space $\{ Y : YN = NY \}$, so it has the dimension of this space (@thm:vdim-trdeg). The package `examples/A11/lie` computes this dimension as the dimension of a kernel, over $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$. Its tests check that it is $\sum_j (\lambda'_j)^2$ for all partitions of $n \le 5$, where $\lambda'_j$ is the number of the $i$ with $\lambda_i \ge j$. For $n = 3$ we get $3$, $5$ and $9$ for $\lambda = (3)$, $(2, 1)$ and $(1, 1, 1)$. So the orbits have the dimensions $9 - 3 = 6$, $9 - 5 = 4$ and $0$, as @ex:lnag-nilpotent-orbits said.
:::

::: check chk:lnag-dimension
1. Find the dimension of the image of $\mathbb{G}_m \to \mathrm{GL}_2$, $t \mapsto \operatorname{diag}(t, t^{-1})$.
2. Let $n \ge 1$. Show that $t \mapsto t^n$ maps $\mathbb{G}_m$ onto $\mathbb{G}_m$.
3. Use @cor:lnag-orbit-dimension and the stabilizer of $e$ in Section 2.1 to find the dimension of the orbit of $e$.
:::
