---
title: Cores and invariant domains
---

A self-adjoint operator is often known first on a small space of nice functions. The group gives a simple test of whether that space is a core (@def:ubd-core).

::: theorem thm:ston-core (Invariant domains are cores)
Let $A$ be self-adjoint and let $D \subset D(A)$ be a dense subspace with $e^{itA} D \subset D$ for every real $t$. Then $D$ is a core for $A$.
:::

::: proof
Let $U(t) = e^{itA}$ and $B = A|_D$, a densely defined symmetric operator. Let $y \perp \operatorname{ran}(B + i)$. For $x \in D$ let $g(t) = \langle y, U(t) x \rangle$. By part 3 of @prop:ston-exp, $g$ is differentiable with $g'(t) = \langle y, i A U(t) x \rangle$. Since $U(t) x \in D$, $\langle y, (A + i) U(t) x \rangle = 0$, so $\langle y, A U(t) x \rangle = -i g(t)$ and $g'(t) = g(t)$. Hence $g(t) = e^t g(0)$, and since $|g(t)| \le \lVert y \rVert \lVert x \rVert$ for all $t$, $g(0) = \langle y, x \rangle = 0$. As $D$ is dense, $y = 0$. In the same way $y \perp \operatorname{ran}(B - i)$ gives $g' = -g$, $g(t) = e^{-t} g(0)$, and again $y = 0$ by letting $t \to -\infty$.

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
So $\operatorname{ran}(B \pm i)$ is dense, and by @cor:sadj-essential-criterion $B$ is essentially self-adjoint. Its closure $\overline B$ is self-adjoint and $\overline B \subset A$, so $A = A^* \subset \overline B^* = \overline B$. Hence $\overline B = A$.
:::

The invariance is the point: without it a dense subspace of $D(A)$ need not be a core, as for $C_c^\infty(0, 1)$ in the domain of the periodic operator $P_0$ of @ex:spub-periodic, whose closure there is the operator with $u(0) = u(1) = 0$.

::: example ex:ston-cores-free (Cores for the momentum and the Laplacian)
The translations $T(s)$ of @ex:ston-translations map $C_c^\infty(\mathbb{R})$ into itself, and $C_c^\infty(\mathbb{R})$ is dense in $L^2$ and lies in $H^1(\mathbb{R})$. So $C_c^\infty(\mathbb{R})$ is a core for $P = -i \, d/dx$, and so is $\mathcal{S}(\mathbb{R})$. For $H = -\Delta$ on $H^2(\mathbb{R}^n)$, part 2 of @thm:fpde-schrodinger says that $e^{-itH}$ maps $\mathcal{S}(\mathbb{R}^n)$ onto itself, and $\mathcal{S}(\mathbb{R}^n) \subset H^2(\mathbb{R}^n)$ is dense (@prop:ftr-schwartz-dense). So $\mathcal{S}(\mathbb{R}^n)$ is a core for $-\Delta$, with no cut-off as in @prop:ubd-laplacian-core.
:::

## Dilations

A dilation stretches a function and keeps its norm. Under it the Laplacian and the Coulomb potential scale by powers of the factor, which gives the virial theorem of Chapter 10.

::: proposition prop:ston-dilation (The dilation group)
On $L^2(\mathbb{R}^n)$ let $(U(\theta) f)(x) = e^{n\theta/2} f(e^\theta x)$ for real $\theta$.

1. $U$ is a strongly continuous unitary group.
2. Its generator $D$ has $\mathcal{S}(\mathbb{R}^n)$ as a core, and $D f = -i (x \cdot \nabla f + \frac n2 f)$ for $f \in \mathcal{S}(\mathbb{R}^n)$.
3. $\mathcal{F} U(\theta) = U(-\theta) \mathcal{F}$, and $U(\theta) (-\Delta) U(\theta)^{-1} = e^{-2\theta} (-\Delta)$. If $V$ is a Borel function on $\mathbb{R}^n$ with $V(rx) = r^{-\beta} V(x)$ for $r > 0$, then $U(\theta) M_V U(\theta)^{-1} = e^{-\beta\theta} M_V$.
:::

::: proof
*Part 1.* Each $U(\theta)$ is unitary and $U(\theta + \varphi) = U(\theta) U(\varphi)$ by @exr:ston-dilation-unitary. For $f \in C_c(\mathbb{R}^n)$ with support in $|x| \le r$, the $U(\theta) f$ with $|\theta| \le 1$ have support in $|x| \le e r$ and tend to $f$ uniformly, so in $L^2$. A $3\varepsilon$ argument extends this to every $f$.

*Part 2.* Dilations map $\mathcal{S}(\mathbb{R}^n)$ onto itself. For $f \in \mathcal{S}(\mathbb{R}^n)$ the chain rule gives
$$ \frac{\partial}{\partial\theta} (U(\theta) f)(x) = e^{n\theta/2} \Big( \frac n2 f(e^\theta x) + e^\theta x \cdot \nabla f(e^\theta x) \Big) = (U(\theta) g)(x) , \qquad g = x \cdot \nabla f + \frac n2 f \in \mathcal{S} . $$
So $U(\theta) f - f = \int_0^\theta U(\varphi) g \, d\varphi$ pointwise, and also in $L^2$, since both pair with each $y \in C_c(\mathbb{R}^n)$ to $\int_0^\theta \langle y, U(\varphi) g \rangle \, d\varphi$ (by @thm:fub-fubini for the first). Hence $(U(\theta) f - f)/\theta = \frac1\theta \int_0^\theta U(\varphi) g \, d\varphi \to g$ in $L^2$, so $f \in D(D)$ with $i D f = g$. The space $\mathcal{S}(\mathbb{R}^n)$ is dense and invariant, so it is a core by @thm:ston-core.

*Part 3.* The substitution $x \mapsto e^{-\theta} x$ in the transform gives $\widehat{U(\theta) f}(\xi) = e^{-n\theta/2} \hat f(e^{-\theta} \xi) = (U(-\theta) \hat f)(\xi)$. Then $\mathcal{F} U(\theta) (-\Delta) U(-\theta) \mathcal{F}^{-1} = U(-\theta) M_{4\pi^2 |\xi|^2} U(\theta)$, which multiplies by $4\pi^2 |e^{-\theta} \xi|^2 = e^{-2\theta} 4\pi^2 |\xi|^2$, on the domain $\{ \hat f : |\xi|^2 \hat f \in L^2 \}$ that the dilations keep. Finally $(U(\theta) M_V U(-\theta) f)(x) = e^{n\theta/2} V(e^\theta x) e^{-n\theta/2} f(x) = e^{-\beta\theta} V(x) f(x)$.
:::

So $U(\theta)$ turns $H = -\Delta + V$, with $V$ homogeneous of degree $-\beta$ (for Coulomb, $\beta = 1$), into $e^{-2\theta}(-\Delta) + e^{-\beta\theta} V$. For an eigenvector $\psi$ the $\theta$-derivative of $\langle U(\theta) \psi, H U(\theta) \psi \rangle$ at $0$ should vanish, which gives $2 \langle \psi, -\Delta \psi \rangle = \beta \langle \psi, -V \psi \rangle$; Chapter 10 proves this virial theorem. @fig:ston-dilation shows dilations of a bump.

::: figure fig:ston-dilation {fig=n12-ston-dilation width=0.95}
(a) The bump $f(x) = (1 - x^2)^2$ and $U(\theta) f$ for $\theta = \pm 0.5$. (b) The densities $|U(\theta) f|^2$, all of area $\frac{256}{315}$.
:::

::: check chk:ston-cores
1. Let $f \in \mathcal{S}(\mathbb{R})$ be real. Show that $\langle f, D f \rangle = 0$, with $D$ as in @prop:ston-dilation.
2. Show that $C_c^\infty(0, \infty)$, as a subspace of $L^2(\mathbb{R})$, is invariant under the dilations but not under the translations.
:::
