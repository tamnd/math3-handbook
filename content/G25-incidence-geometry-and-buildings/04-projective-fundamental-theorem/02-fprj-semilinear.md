---
title: Semilinear maps
---

As in Chapter 2, a vector space over a division ring $D$ is a right space, and the rules for bases and dimension are those over a field (@sec:dsrg-plane). Vectors of $D^n$ are columns, and matrices act from the left. Then $A(x\alpha) = (Ax)\alpha$, so a matrix gives a linear map. For $x \ne 0$ we write $[x] = xD$ for the point of $\mathbf{P}(V)$.

::: definition def:fprj-semilinear (Semilinear map) {lean="none: Mathlib has semilinear maps as linear maps over a ring homomorphism; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Let $V$ be a vector space over $D$ and $V'$ a vector space over $D'$, and let $\sigma \colon D \to D'$ be an isomorphism of rings. A map $f \colon V \to V'$ is $\sigma$-semilinear if
$$ f(x + y) = f(x) + f(y) \quad \text{and} \quad f(x\alpha) = f(x)\sigma(\alpha) $$
for all $x, y \in V$ and $\alpha \in D$. A **semilinear map** is a map that is $\sigma$-semilinear for some $\sigma$.
:::

If $f \ne 0$, then $f$ determines $\sigma$: take $x$ with $f(x) \ne 0$, and compare $f(x)\sigma(\alpha)$ with $f(x)\tau(\alpha)$. A semilinear map sends each subspace $U$ to a subspace, since $f(x)\beta = f(x\sigma^{-1}(\beta))$. If $f$ is injective, then it keeps independence, and $\dim f(U) = \dim U$. So the map $\mathbf{P}(f) \colon [x] \mapsto [f(x)]$ is well defined, and it maps each line of $\mathbf{P}(V)$ onto a line. If $f$ is bijective, then $\mathbf{P}(f)$ is a collineation of $\mathbf{P}(V)$ onto $\mathbf{P}(V')$.

Let $\sigma$ be an automorphism of $D$. For a column $x \in D^n$ let $\sigma(x)$ be the column of the $\sigma(x_i)$. This map is $\sigma$-semilinear. If $f \colon D^n \to D^m$ is $\sigma$-semilinear and $A$ is the matrix with the columns $f(e_j)$, then
$$ f(x) = f\Bigl(\sum_j e_j x_j\Bigr) = \sum_j f(e_j)\sigma(x_j) = A\sigma(x) . $$ {#eq:fprj-coordinates}
The map of @ex:fprj-squares is $\mathbf{P}(\sigma)$ for the Frobenius automorphism $\sigma$ of $\mathbb{F}_4$.

::: example ex:fprj-scalar (A scalar that is not linear)
Let $c \in D^{\times}$, and let $\mu_c(x) = xc$. Then $\mu_c(x\alpha) = x\alpha c = (xc)(c^{-1}\alpha c)$. So $\mu_c$ is $\sigma$-semilinear for the inner automorphism $\sigma(\alpha) = c^{-1}\alpha c$. It is linear if and only if $c$ is in the centre $Z(D)$. Over the quaternions $\mu_i$ is not linear: $\mu_i(xj) = xji = -xk$, but $\mu_i(x)j = xij = xk$. In all cases $\mathbf{P}(\mu_c)$ is the identity, since $[xc] = [x]$.

In the same way, if $f$ is $\sigma$-semilinear, then $x \mapsto f(x)c$ is $\sigma'$-semilinear with $\sigma'(\alpha) = c^{-1}\sigma(\alpha)c$, and it gives the same map of points as $f$.
:::

So different semilinear maps can give one collineation, and the theorem says that nothing else happens.

::: theorem thm:fprj-fundamental (The fundamental theorem of projective geometry) {lean="none: Mathlib has Projectivization.map for an injective semilinear map, but not the converse; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Let $V$ be a vector space over $D$ and $V'$ a vector space over $D'$. The dimensions may be infinite.

1. Let $\dim V \ge 3$, and let $\varphi \colon \mathbf{P}(V) \to \mathbf{P}(V')$ be a bijection that maps each line of $\mathbf{P}(V)$ onto a line of $\mathbf{P}(V')$. Then there are an isomorphism $\sigma \colon D \to D'$ and a bijective $\sigma$-semilinear map $f \colon V \to V'$ with $\varphi = \mathbf{P}(f)$.
2. Let $\dim V \ge 2$. Let $f$ be $\sigma$-semilinear and $f'$ be $\sigma'$-semilinear, both injective, with $\mathbf{P}(f') = \mathbf{P}(f)$. Then there is $c \in D'^{\times}$ with $f'(x) = f(x)c$ for all $x$, and $\sigma'(\alpha) = c^{-1}\sigma(\alpha)c$ for all $\alpha$.
:::

This is the **fundamental theorem of projective geometry**. In the proof a fixed point $[a]$ chooses one vector $f(x)$ in each point $\varphi[x]$ off $[a]$. The lines of a plane then give the sums, and the lines through $[a]$ give $\sigma$.

::: proof
*Lines.* Since $\varphi$ is injective, distinct lines have distinct images. A line of $\mathbf{P}(V')$ through $\varphi(P) \ne \varphi(Q)$ is $\varphi(PQ)$. So $\varphi^{-1}$ also maps lines onto lines, and three points are on a line if and only if their images are. So $\varphi$ maps the points of three independent vectors to the points of three independent vectors.

*The vectors $f(x)$.* Fix $a \ne 0$ and $a'$ with $\varphi[a] = [a']$. Let $x \notin aD$ and $\varphi[x] = [x']$. The point $[x + a]$ is on the line $[x][a]$ and is neither $[x]$ nor $[a]$. So $\varphi[x + a] = [x'\beta + a'\gamma] = [x'\beta\gamma^{-1} + a']$ with $\beta, \gamma \ne 0$, and some vector $u \ne 0$ of $\varphi[x]$ has
$$ u + a' \in \varphi[x + a] . $$ {#eq:fprj-choice}
If $u'$ is another, then $u' + a' = (u + a')\lambda$, so $u' - u\lambda = a'(\lambda - 1)$ lies in $x'D' \cap a'D' = 0$. So $\lambda = 1$ and $u' = u$. Let $f(x)$ be this vector $u$.

*Sums in a plane.* Let $a, x, y$ be independent. Then $a', f(x), f(y)$ are independent. @fig:fprj-additive shows the two steps. The point $[x + y + a]$ is on the line through $[x + a]$ and $[y]$ and on the line through $[y + a]$ and $[x]$. So $\varphi[x + y + a]$ is on the line through $[f(x) + a']$ and $[f(y)]$ and on the line through $[f(y) + a']$ and $[f(x)]$. A vector $(f(x) + a')\lambda + f(y)\mu = (f(y) + a')\nu + f(x)\rho$ has $\lambda = \rho$, $\mu = \nu$ and $\lambda = \nu$. So $\varphi[x + y + a] = [f(x) + f(y) + a']$. Next, $[x + y]$ is on the line $[x][y]$ and on the line through $[a]$ and $[x + y + a]$. A vector $f(x)\lambda + f(y)\mu = a'\nu + (f(x) + f(y) + a')\rho$ has $\lambda = \mu = \rho$ and $\nu = -\rho$. So $\varphi[x + y] = [f(x) + f(y)]$. The vector $f(x) + f(y)$ of $\varphi[x + y]$ satisfies @eq:fprj-choice for $x + y \notin aD$. So
$$ f(x + y) = f(x) + f(y) \quad \text{if $a, x, y$ are independent.} $$ {#eq:fprj-sum-plane}

::: figure fig:fprj-additive {fig=g25-fprj-additive width=0.62}
The plane of $[a]$, $[x]$ and $[y]$. The point $[x + y + a]$ is where the lines through $[x + a]$ and $[y]$ and through $[y + a]$ and $[x]$ meet. The line from $[a]$ through it meets the line $[x][y]$ in $[x + y]$. A collineation keeps both steps, and so it keeps sums.
:::

*All sums off $aD$.* Let $x, y, x + y \notin aD$ with $a, x, y$ dependent. Choose $z \notin \langle a, x \rangle$, which is possible since $\dim V \ge 3$. Then $a, x, y + z$ and $a, y, z$ and $a, x + y, z$ are independent triples. By @eq:fprj-sum-plane
$$ f(x + y) + f(z) = f(x + y + z) = f(x) + f(y + z) = f(x) + f(y) + f(z) . $$
So $f(x + y) = f(x) + f(y)$ whenever $x$, $y$ and $x + y$ are not in $aD$.

*One map $\sigma$.* For $x \notin aD$ and $\alpha \ne 0$ we have $[x\alpha] = [x]$, so $f(x\alpha) = f(x)\sigma_x(\alpha)$ for one $\sigma_x(\alpha) \in D'^{\times}$. Let $\sigma_x(0) = 0$. If $a, x, y$ are independent, then so are $a, x\alpha, y\alpha$, and
$$ f(x)\sigma_x(\alpha) + f(y)\sigma_y(\alpha) = f(x\alpha + y\alpha) = f(x + y)\sigma_{x + y}(\alpha) = f(x)\sigma_{x+y}(\alpha) + f(y)\sigma_{x+y}(\alpha) . $$
Since $f(x)$ and $f(y)$ are independent, $\sigma_x = \sigma_y$. If $a, x, y$ are dependent, take $z \notin \langle a, x \rangle$, and then $\sigma_x = \sigma_z = \sigma_y$. So there is one map $\sigma \colon D \to D'$ with $f(x\alpha) = f(x)\sigma(\alpha)$ for all $x \notin aD$.

*$\sigma$ is an isomorphism.* We have $\sigma(1) = 1$ and $\sigma(\alpha\beta) = \sigma(\alpha)\sigma(\beta)$, from $f(x\alpha\beta) = f(x\alpha)\sigma(\beta)$. Fix $x \notin aD$ and $z \notin \langle a, x \rangle$. The sums $z = (z - x) + x$ and $z - x = z + x(-1)$ give
$$ f(z) = f(z - x) + f(x) = f(z) + f(x)\sigma(-1) + f(x) , $$
so $\sigma(-1) = -1$. If $\alpha, \beta, \alpha + \beta$ are not $0$, then $f(x\alpha + x\beta) = f(x\alpha) + f(x\beta)$ gives $\sigma(\alpha + \beta) = \sigma(\alpha) + \sigma(\beta)$. If one of them is $0$, this follows from $\sigma(0) = 0$ and $\sigma(-\alpha) = -\sigma(\alpha)$. So $\sigma$ is a homomorphism of rings, and it is injective. Let $\beta' \in D'^{\times}$. The point $[f(x)\beta' + a']$ of the line $\varphi[x]\varphi[a]$ is neither of these two points, so it is $\varphi[x\alpha + a]$ for some $\alpha \ne 0$. The vectors $f(x\alpha) = f(x)\sigma(\alpha)$ and $f(x)\beta'$ both satisfy @eq:fprj-choice for $x\alpha$. So $\sigma(\alpha) = \beta'$, and $\sigma$ is onto.

*The vectors of $aD$.* Let $x \notin aD$. By @eq:fprj-choice, $f(x + a) = (f(x) + a')\lambda$ for some $\lambda$. Take $z \notin \langle a, x \rangle$. Then $f(a + z) = (f(z) + a')\mu$, and
$$ (f(x) + a')\lambda + f(z) = f(x + a + z) = f(x) + (f(z) + a')\mu . $$
The vectors $f(x)$, $f(z)$ and $a'$ are independent, so $\lambda = 1$ and $\mu = 1$. So $f(x + a) = f(x) + a'$. Now let $f(a\alpha) = a'\sigma(\alpha)$. For $\alpha \ne 0$ we get $f(x + a\alpha) = f(x\alpha^{-1} + a)\sigma(\alpha) = f(x) + a'\sigma(\alpha)$.

*$f$ is semilinear.* The rule $f(x\alpha) = f(x)\sigma(\alpha)$ now holds for all $x$. We check $f(u + v) = f(u) + f(v)$. If $u, v \in aD$, this holds since $\sigma$ is additive. If exactly one of them is in $aD$, it is the formula above. If $u$, $v$ and $u + v$ are not in $aD$, it was shown above. If $u, v \notin aD$ and $u + v = a\alpha$, then $f(v) = f(-u + a\alpha) = -f(u) + a'\sigma(\alpha)$, so $f(u) + f(v) = f(a\alpha)$.

*$f$ is bijective, and $\mathbf{P}(f) = \varphi$.* By construction $f(x) \ne 0$ and $[f(x)] = \varphi[x]$ for $x \ne 0$, so $f$ is injective. The subspace $f(V)$ meets each point of $\mathbf{P}(V')$, since $\varphi$ is onto. So $f(V) = V'$.

*Part 2.* For each $x \ne 0$, $f'(x) = f(x)c_x$ with $c_x \in D'^{\times}$. For independent $x$ and $y$,
$$ f(x)c_x + f(y)c_y = f'(x + y) = f(x)c_{x+y} + f(y)c_{x+y} , $$
so $c_x = c_y$. If $x$ and $y$ are dependent, take $z$ independent of $x$, and then $c_x = c_z = c_y$. So all $c_x$ are one $c$. Then $f(x)\sigma(\alpha)c = f'(x\alpha) = f(x)c\sigma'(\alpha)$, so $\sigma'(\alpha) = c^{-1}\sigma(\alpha)c$.
:::

No step divides by $2$ or uses a basis, so the proof works over $\mathbb{F}_2$.

::: remark rem:fprj-real (The real case)
The only automorphism of $\mathbb{R}$ is the identity (@lem:afg-real-automorphism). So each collineation of $\mathbf{P}^n(\mathbb{R})$ with $n \ge 2$ is a projective transformation, as @thm:pmap-fundamental says for $n = 2$.
:::

::: check chk:fprj-semilinear
1. Over $\mathbb{C}$, is $x \mapsto \bar{x}$ on $\mathbb{C}^2$ semilinear? Which collineation does it give?
2. In the proof, why is $[x + a]$ different from $[x]$ and from $[a]$?
3. Let $f(x) = xi$ on $\mathbb{H}^3$ and $f'(x) = xj$. Find $c$ with $f'(x) = f(x)c$, and check $\sigma'(\alpha) = c^{-1}\sigma(\alpha)c$ for $\alpha = i$.
:::
