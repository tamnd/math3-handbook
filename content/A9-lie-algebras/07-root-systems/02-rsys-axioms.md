---
title: The axioms
---

Let $E$ be a Euclidean space. We first describe the mirrors with a formula, and then the sets that they preserve.

## Reflections

Let $\alpha \in E$ with $\alpha \neq 0$. The reflection in the hyperplane orthogonal to $\alpha$ is the map
$$ s_\alpha(v) = v - \langle v, \alpha \rangle\alpha = v - \frac{2(v, \alpha)}{(\alpha, \alpha)}\alpha . $$ {#eq:rsys-reflection}
In an orthonormal basis of $E$ its matrix is the Householder reflection with the normal $\alpha$ (@def:householder-reflection). So by @prop:orth-householder $s_\alpha$ is linear, $s_\alpha^2 = 1$, $s_\alpha(\alpha) = -\alpha$, and $s_\alpha(v) = v$ for $v$ orthogonal to $\alpha$. It keeps the inner product: $(s_\alpha v, s_\alpha w) = (v, w)$. Also $s_{c\alpha} = s_\alpha$ for every real $c \neq 0$.

## Root systems

::: definition def:rsys-root-system (Root system)
A **root system** in a Euclidean space $E$ is a subset $\Phi$ of $E$ with the following properties. Its elements are called roots.

- (R1) $\Phi$ is finite and not empty, it spans $E$, and it does not contain $0$.
- (R2) If $\alpha \in \Phi$ and $c\alpha \in \Phi$ with $c \in \mathbb{R}$, then $c = \pm1$.
- (R3) If $\alpha \in \Phi$, then $s_\alpha(\Phi) = \Phi$.
- (R4) If $\alpha, \beta \in \Phi$, then $\langle\beta, \alpha\rangle \in \mathbb{Z}$.
:::

::: lean def:rsys-root-system
:::

By (R3), $-\alpha = s_\alpha(\alpha)$ is a root when $\alpha$ is one. So the multiples of $\alpha$ in $\Phi$ are exactly $\alpha$ and $-\alpha$. For (R3) it is enough to check $s_\alpha(\Phi) \subseteq \Phi$, since $s_\alpha$ is injective and $\Phi$ is finite.

::: definition def:rsys-rank (Rank)
The **rank of a root system** $\Phi$ in $E$ is the dimension of $E$.
:::

::: lean def:rsys-rank
:::

In rank $1$ a root system is $\{\alpha, -\alpha\}$ for some $\alpha \neq 0$, by (R2), and each such set is a root system. It has the name $A_1$.

Three of the axioms exclude something that a geometer may want to keep.

- If $\Phi$ does not span $E$, we can replace $E$ by the span of $\Phi$. So the first axiom makes the rank meaningful and costs nothing.
- (R2) is the *reduced* condition. Without it one more family of irreducible systems appears (we do not prove that there is no other): the vectors $\pm\varepsilon_i$, $\pm2\varepsilon_i$ and $\pm\varepsilon_i \pm \varepsilon_j$ in $\mathbb{R}^n$, which books call $BC_n$. It satisfies the other axioms. For $n = 1$ it is $\pm\varepsilon_1, \pm2\varepsilon_1$.
- (R4) is the *crystallographic* condition. Without it the vectors to the corners of every regular $2m$-gon with $m \geq 2$ would be allowed, and the decagon of Section 7.1 with them.

We say in the proofs where (R2) and (R4) enter.

::: example ex:rsys-four (The four pictures satisfy the axioms)
For $m \in \{2, 3, 4, 6\}$ let $R_m \subseteq \mathbb{R}^2$ be the set of the $2m$ vectors $\beta_k$, $k = 0, \dots, 2m - 1$, where $\beta_k$ has the direction $k \cdot 180^\circ/m$. For $m = 2$ and $m = 3$ all lengths are $1$. For $m = 4$ and $m = 6$ the length of $\beta_k$ is $1$ for even $k$, and for odd $k$ it is $\sqrt2$ when $m = 4$ and $\sqrt3$ when $m = 6$. These are the pictures (a), (b), (c), (d).

(R1) and (R2) are clear from the directions. For (R3), the reflection $s_\alpha$ with $\alpha$ of direction $\psi$ sends the direction $\varphi$ to $2\psi - \varphi + 180^\circ$. So $s_{\beta_k}$ sends the direction of $\beta_j$ to that of $\beta_i$ with $i = 2k - j + m$, up to a multiple of $2m$. If $m$ is even, then $i$ and $j$ are both even or both odd, so the lengths agree. If $m = 3$, all lengths are equal. So $s_{\beta_k}(\beta_j) = \beta_i$.

For (R4), $\langle\beta, \alpha\rangle = 2\cos\theta$ times the length of $\beta$ over that of $\alpha$. Vectors of equal length have angles that are multiples of $90^\circ$ for $m = 2, 4$ and of $60^\circ$ for $m = 3, 6$, and $2\cos\theta$ is an integer. For $m = 4$ and different lengths, $2\cos\theta = \pm\sqrt2$, and the integers are $\pm\sqrt2 \cdot \sqrt2 = \pm2$ and $\pm\sqrt2/\sqrt2 = \pm1$. For $m = 6$ and different lengths, $2\cos\theta$ is $0$ or $\pm\sqrt3$, and the integers are $0$, $\pm3$ and $\pm1$.
:::

In $\mathbb{R}^2$ the set $R_4$ is also $\{\pm\varepsilon_1, \pm\varepsilon_2, \pm\varepsilon_1 \pm \varepsilon_2\}$. @fig:rsys-b2 shows it with its four mirrors.

::: figure fig:rsys-b2 {fig=a9-rsys-b2 width=0.5}
The root system $B_2$. The four short roots point to the middles of the sides of a square, and the four long roots to its corners. Each of the four mirror lines, dashed, contains two roots.
:::

## Isomorphisms

::: definition def:rsys-isomorphism (Isomorphism of root systems)
Let $\Phi$ and $\Phi'$ be root systems in $E$ and $E'$. An isomorphism from $\Phi$ to $\Phi'$ is a linear isomorphism $f \colon E \to E'$ with $f(\Phi) = \Phi'$ and $\langle f(\beta), f(\alpha) \rangle = \langle\beta, \alpha\rangle$ for all $\alpha, \beta \in \Phi$.
:::

::: lean def:rsys-isomorphism
:::

The map $f$ keeps the integers, and it need not keep lengths. For example, $v \mapsto 2v$ is an isomorphism from $\Phi$ to $2\Phi$. In $A_1 \times A_1$ we can even scale the two lines by different numbers. An isomorphism respects the reflections: $f(s_\alpha(\beta)) = f(\beta) - \langle\beta, \alpha\rangle f(\alpha) = s_{f(\alpha)}(f(\beta))$ for roots $\beta$, and so $f \circ s_\alpha = s_{f(\alpha)} \circ f$ on $E$, since the roots span $E$.

## The roots of a Lie algebra

::: theorem thm:rsys-from-lie (Root systems from Lie algebras)
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$ with a maximal toral subalgebra $H$, and let $\Phi$ be its set of roots. Let $E \subseteq H^*$ be the real span of $\Phi$ with the inner product of @thm:rtsp-euclidean. Then $\Phi$ is a root system in $E$, of rank $\dim_{\mathbb{C}} H$.
:::

::: proof
The set $\Phi$ is finite, since $L$ has finite dimension. It is not empty, since otherwise $L = H$ would be abelian, and a semisimple algebra is not abelian. It does not contain $0$ by the definition of a root (@def:rtsp-root), and it spans $E$ by the definition of $E$. This is (R1). For (R2), @thm:rtsp-dim-one says that $c\alpha \in \Phi$ with $c \in \mathbb{C}$ is possible only for $c = \pm1$. Part 3 of @thm:rtsp-euclidean says that $\langle\beta, \alpha\rangle \in \mathbb{Z}$ and $s_\alpha(\beta) \in \Phi$ for all $\alpha, \beta \in \Phi$. This is (R4) and (R3). By part 1 of the same theorem, $\dim_{\mathbb{R}} E = \dim_{\mathbb{C}} H$.
:::

::: lean thm:rsys-from-lie
:::

By @eq:rtsp-cartan-integer the integer $\langle\beta, \alpha\rangle$ is $\beta(h_\alpha)$. The subalgebra $H$ is not unique. By @thm:rtsp-conjugacy, which we stated without proof, an automorphism of $L$ carries one choice of $H$ to any other. An automorphism keeps the Killing form, so the root systems of two choices are isomorphic. We do not use this fact.

## The dual root system

::: definition def:rsys-dual (Dual root system)
Let $\Phi$ be a root system. The coroot of $\alpha \in \Phi$ is the vector $\alpha^\vee = 2\alpha/(\alpha, \alpha)$. The set $\Phi^\vee = \{\alpha^\vee : \alpha \in \Phi\}$ is the **dual root system** of $\Phi$.
:::

::: lean def:rsys-dual
:::

So $\langle v, \alpha\rangle = (v, \alpha^\vee)$. In the case of a Lie algebra, the coroot in Chapter 6 was the element $h_\alpha = 2t_\alpha/(\alpha, \alpha)$ of $H$. The isomorphism $\lambda \mapsto t_\lambda$ from $H^*$ to $H$ sends $\alpha^\vee$ to $h_\alpha$, so the two meanings agree.

::: proposition prop:rsys-dual (The dual is a root system)
Let $\Phi$ be a root system in $E$. Then $\Phi^\vee$ is a root system in $E$ of the same rank, with $s_{\alpha^\vee} = s_\alpha$ and
$$ \langle\beta^\vee, \alpha^\vee\rangle = \langle\alpha, \beta\rangle \qquad \text{for } \alpha, \beta \in \Phi . $$ {#eq:rsys-dual-pairing}
Moreover, $(\alpha^\vee)^\vee = \alpha$, so $(\Phi^\vee)^\vee = \Phi$.
:::

::: proof
The coroot $\alpha^\vee$ is a nonzero multiple of $\alpha$, so $s_{\alpha^\vee} = s_\alpha$, and $\Phi^\vee$ is finite, spans $E$ and does not contain $0$. If $\beta^\vee = c\alpha^\vee$, then $\beta$ is a multiple of $\alpha$, so $\beta = \pm\alpha$ and $c = \pm1$. This gives (R1) and (R2). The reflection $s_\alpha$ keeps lengths, so
$$ s_\alpha(\beta^\vee) = \frac{2s_\alpha(\beta)}{(\beta, \beta)} = \frac{2s_\alpha(\beta)}{(s_\alpha\beta, s_\alpha\beta)} = (s_\alpha\beta)^\vee \in \Phi^\vee, $$
and (R3) holds. From $(\alpha^\vee, \alpha^\vee) = 4/(\alpha, \alpha)$ we get
$$ \langle\beta^\vee, \alpha^\vee\rangle = \frac{2(\beta^\vee, \alpha^\vee)}{(\alpha^\vee, \alpha^\vee)} = 2 \cdot \frac{4(\beta, \alpha)}{(\beta, \beta)(\alpha, \alpha)} \cdot \frac{(\alpha, \alpha)}{4} = \frac{2(\alpha, \beta)}{(\beta, \beta)} = \langle\alpha, \beta\rangle, $$
which is an integer. Finally $(\alpha^\vee)^\vee = \tfrac{(\alpha, \alpha)}{4} \cdot 2\alpha^\vee = \alpha$.
:::

::: lean prop:rsys-dual
:::

A long root has a short coroot. For $B_2$ the coroots are $\pm2\varepsilon_i$ and $\pm\varepsilon_1 \pm \varepsilon_2$, so the four roots on the axes are now the long ones. These are the roots of $\mathfrak{sp}_4$ (@ex:rtsp-sp4). The map $\alpha \mapsto \alpha^\vee$ is not linear: $\varepsilon_1 + \varepsilon_2$ is the sum of $\varepsilon_1$ and $\varepsilon_2$, and its coroot is not the sum of theirs.

::: check chk:rsys-axioms
1. Which axioms does the set $\{\pm\varepsilon_1, \pm2\varepsilon_1\}$ in $\mathbb{R}^1$ satisfy? Answer the same question for $\{\pm\varepsilon_1, \pm\varepsilon_2, \pm\tfrac12(\varepsilon_1 + \varepsilon_2)\}$ in $\mathbb{R}^2$.
2. Is every isomorphism of $A_2$ with itself a map that keeps lengths?
3. Let $\Phi$ be a root system in which all roots have the length $\sqrt2$. What is $\Phi^\vee$?
:::
