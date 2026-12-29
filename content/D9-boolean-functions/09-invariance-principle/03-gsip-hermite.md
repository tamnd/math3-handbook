---
title: Hermite polynomials
---

On the cube the characters $\chi_S$ form an orthonormal basis, and $T_\rho \chi_S = \rho^{\lvert S \rvert} \chi_S$. In Gaussian space the same part goes to the Hermite polynomials. We define them by a generating function, since it makes all the proofs short.

::: definition def:gsip-hermite (Hermite polynomials) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
The Hermite polynomials $H_0, H_1, H_2, \dots$ are the coefficients in
$$ e^{t z - t^2/2} = \sum_{j = 0}^\infty H_j(z) \, \frac{t^j}{j!} \qquad (t, z \in \mathbb{R}) . $$ {#eq:gsip-generating}
The normalized Hermite polynomials are $h_j = H_j/\sqrt{j!}$. For a multi-index $\alpha = (\alpha_1, \dots, \alpha_n)$ of integers $\alpha_i \ge 0$, put $\lvert \alpha \rvert = \alpha_1 + \dots + \alpha_n$ and $h_\alpha(z) = h_{\alpha_1}(z_1) \cdots h_{\alpha_n}(z_n)$ on $\mathbb{R}^n$.
:::

Multiply the series $e^{t z} = \sum_a (t z)^a/a!$ and $e^{-t^2/2} = \sum_m (-t^2/2)^m/m!$, and collect the power $t^j$:
$$ H_j(z) = \sum_{0 \le m \le j/2} \frac{j!}{m! \, (j - 2m)!} \Big( - \frac{1}{2} \Big)^m z^{j - 2m} . $$ {#eq:gsip-hermite-formula}
So $H_j$ is a polynomial of degree $j$ with the leading coefficient $1$, and it has the parity of $j$: $H_j(-z) = (-1)^j H_j(z)$. The first five are
$$ \begin{aligned} h_0 &= 1, \quad h_1 = z, \quad h_2 = \frac{z^2 - 1}{\sqrt{2}}, \\ h_3 &= \frac{z^3 - 3z}{\sqrt{6}}, \quad h_4 = \frac{z^4 - 6z^2 + 3}{2\sqrt{6}} . \end{aligned} $$
@fig:gsip-hermite draws $h_0$ to $h_4$. Far out $h_j$ grows like $\lvert z \rvert^j/\sqrt{j!}$, where the Gaussian weight is small.

::: figure fig:gsip-hermite {fig=d9-gsip-hermite width=0.75}
The normalized Hermite polynomials $h_0, \dots, h_4$ on $[-3, 3]$, cut at the heights $\pm 3$. The polynomial $h_j$ has $j$ zeros, all in $(-3, 3)$ for $j \le 4$.
:::

One more fact follows from @eq:gsip-generating. We have $e^{t z - t^2/2} \, \Phi'(z) = \Phi'(z - t)$, since $-\frac{(z - t)^2}{2} = -\frac{z^2}{2} + t z - \frac{t^2}{2}$. The left side is a power series in $t$ that converges for all $t$, so it is the Taylor series of $\Phi'(z - t)$ in $t$. Its coefficients give the formula of Rodrigues,
$$ H_j(z) \, \Phi'(z) = (-1)^j \frac{d^j}{dz^j} \Phi'(z) , \qquad \text{so} \qquad \frac{d}{dz} \big( H_{j-1} \Phi' \big) = - H_j \Phi' \quad (j \ge 1) . $$ {#eq:gsip-rodrigues}

## An orthonormal basis

For the proofs we need a bound on the series @eq:gsip-generating. Each term of @eq:gsip-hermite-formula is at most the same term with $\lvert z \rvert$ and $+\frac{1}{2}$ in place of $z$ and $-\frac{1}{2}$. So $\lvert H_j(z) \rvert/j!$ is at most the coefficient of $t^j$ in $e^{\lvert z \rvert t + t^2/2}$, and
$$ \sum_{j = 0}^\infty \lvert H_j(z) \rvert \, \frac{\lvert t \rvert^j}{j!} \le e^{\lvert t \rvert \lvert z \rvert + t^2/2} . $$ {#eq:gsip-dominate}
For a standard normal $Z$ and $c \ge 0$, $\mathbb{E}[e^{c \lvert Z \rvert}] \le \mathbb{E}[e^{c Z}] + \mathbb{E}[e^{-c Z}] = 2 e^{c^2/2}$ by @prop:mgf-normal. So the bound in @eq:gsip-dominate has a finite mean.

::: theorem thm:gsip-hermite-basis (The Hermite basis) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
The functions $h_\alpha$, where $\alpha$ runs over the multi-indices in $\{0, 1, 2, \dots\}^n$, form an orthonormal basis of $L^2(\gamma_n)$. That is, $\langle h_\alpha, h_\beta \rangle$ is $1$ for $\alpha = \beta$ and $0$ otherwise. For all $f, g \in L^2(\gamma_n)$, with $\hat{f}(\alpha) = \langle f, h_\alpha \rangle$,
$$ f = \sum_\alpha \hat{f}(\alpha) \, h_\alpha \quad \text{in } L^2(\gamma_n) , \qquad \langle f, g \rangle = \sum_\alpha \hat{f}(\alpha) \, \hat{g}(\alpha) . $$ {#eq:gsip-expansion}
:::

The series in @eq:gsip-expansion is the **Hermite expansion** of $f$, and the $\hat{f}(\alpha)$ are its Hermite coefficients. The sum over $\alpha$ is the limit, as $N \to \infty$, of the finite sums $f^{\le N} = \sum_{\lvert \alpha \rvert \le N} \hat{f}(\alpha) h_\alpha$.

::: proof
*Orthonormality.* Let $n = 1$ and let $Z$ be standard normal. For real $s$ and $t$, @prop:mgf-normal gives
$$ \mathbb{E}\big[ e^{s Z - s^2/2} \, e^{t Z - t^2/2} \big] = e^{-(s^2 + t^2)/2} \, e^{(s + t)^2/2} = e^{s t} = \sum_{j = 0}^\infty \frac{s^j t^j}{j!} . $$
Expand the two factors on the left by @eq:gsip-generating. By @eq:gsip-dominate the double series is dominated by $e^{(\lvert s \rvert + \lvert t \rvert) \lvert Z \rvert + (s^2 + t^2)/2}$, which has a finite mean. So we may take the mean term by term, and the left side is $\sum_{i, j} \mathbb{E}[H_i(Z) H_j(Z)] \, s^i t^j/(i! \, j!)$. Both sides are power series in $s$ and $t$ that converge everywhere. Compare the coefficients of $t^j$ for fixed $s$, and then of $s^i$: $\mathbb{E}[H_i(Z) H_j(Z)] = j!$ for $i = j$ and $0$ otherwise. Dividing by $\sqrt{i! \, j!}$ gives $\mathbb{E}[h_i(Z) h_j(Z)] = 1$ or $0$. For $n \ge 1$ the coordinates of $G$ are independent, so the mean of $h_\alpha(G) h_\beta(G)$ is the product over $i$ of $\mathbb{E}[h_{\alpha_i}(G_i) h_{\beta_i}(G_i)]$. This is $1$ if $\alpha = \beta$ and $0$ otherwise.

*Completeness.* Let $f \in L^2(\gamma_n)$ with $\langle f, h_\alpha \rangle = 0$ for all $\alpha$. We show $f = 0$ almost everywhere. Since $H_j$ has degree $j$ and the leading coefficient $1$, induction on $j$ shows that $z^j$ is a linear combination of $H_0, \dots, H_j$. So each monomial $z^\beta = z_1^{\beta_1} \cdots z_n^{\beta_n}$ is a combination of the $h_\alpha$, and $f$ is orthogonal to all polynomials. Fix $t \in \mathbb{R}^n$. The partial sums of $e^{i \langle t, z \rangle} = \sum_m (i \langle t, z \rangle)^m/m!$ are bounded by $e^{\lvert t \rvert \lvert z \rvert}$. By the inequality of Cauchy and Schwarz,
$$ \mathbb{E}\big[ \lvert f(G) \rvert \, e^{\lvert t \rvert \lvert G \rvert} \big] \le \lVert f \rVert_2 \, \mathbb{E}\big[ e^{2 \lvert t \rvert (\lvert G_1 \rvert + \dots + \lvert G_n \rvert)} \big]^{1/2} < \infty . $$
So dominated convergence gives $\mathbb{E}[f(G) e^{i \langle t, G \rangle}] = \sum_m \frac{i^m}{m!} \mathbb{E}[f(G) \langle t, G \rangle^m] = 0$, since $\langle t, z \rangle^m$ is a polynomial. Write $f = f^+ - f^-$, and let $\mu_\pm(A) = \mathbb{E}[f^\pm(G) \mathbf{1}_A(G)]$. These are finite measures with the same mass $c$ (take $t = 0$) and the same characteristic function. If $c = 0$, then $f^+ = f^- = 0$ almost everywhere. If $c > 0$, then $\mu_+/c$ and $\mu_-/c$ are laws with the same characteristic function, so they are equal by @prop:chf-vector-uniqueness. Let $A = \{f > 0\}$. Then $\mu_+(A) = \mu_-(A) = 0$, since $f^- = 0$ on $A$. So $f^+ = 0$ almost everywhere, and in the same way $f^- = 0$.

*Expansion.* Let $f \in L^2(\gamma_n)$. By orthonormality, $f - f^{\le N}$ is orthogonal to each $h_\alpha$ with $\lvert \alpha \rvert \le N$, so $\lVert f \rVert_2^2 = \lVert f - f^{\le N} \rVert_2^2 + \sum_{\lvert \alpha \rvert \le N} \hat{f}(\alpha)^2$. Hence $\sum_\alpha \hat{f}(\alpha)^2 \le \lVert f \rVert_2^2$. For $M > N$, $\lVert f^{\le M} - f^{\le N} \rVert_2^2 = \sum_{N < \lvert \alpha \rvert \le M} \hat{f}(\alpha)^2$, which tends to $0$. So the $f^{\le N}$ form a Cauchy sequence. By @thm:lsp-riesz-fischer they converge to some $g \in L^2(\gamma_n)$. For each $\alpha$, $\langle f - g, h_\alpha \rangle = \lim_N \langle f - f^{\le N}, h_\alpha \rangle = 0$. By completeness, $f = g$. The formula for $\langle f, g \rangle$ is the limit of $\langle f^{\le N}, g^{\le N} \rangle = \sum_{\lvert \alpha \rvert \le N} \hat{f}(\alpha) \hat{g}(\alpha)$.
:::

In particular $\hat{f}(0) = \mathbb{E}[f(G)]$, $\lVert f \rVert_2^2 = \sum_\alpha \hat{f}(\alpha)^2$ and $\operatorname{Var}(f(G)) = \sum_{\alpha \ne 0} \hat{f}(\alpha)^2$. The weight of $f$ at level $j$ is $\sum_{\lvert \alpha \rvert = j} \hat{f}(\alpha)^2$, as on the cube.

## The noise operator on the basis

::: proposition prop:gsip-eigen (Hermite polynomials are eigenfunctions) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $-1 \le \rho \le 1$, with $0^0 = 1$.

1. $U_\rho h_\alpha = \rho^{\lvert \alpha \rvert} h_\alpha$ at every point, for each multi-index $\alpha$.
2. For $f \in L^2(\gamma_n)$, $U_\rho f = \sum_\alpha \rho^{\lvert \alpha \rvert} \hat{f}(\alpha) \, h_\alpha$ in $L^2(\gamma_n)$.
3. For $f \in L^2(\gamma_n)$ and a $\rho$-correlated pair $(G, G')$, the noise stability $\operatorname{Stab}_\rho[f] = \mathbb{E}[f(G) f(G')]$ is $\sum_\alpha \rho^{\lvert \alpha \rvert} \hat{f}(\alpha)^2$.
:::

::: proof
Part 1. Let $n = 1$, $s = \sqrt{1 - \rho^2}$, and let $W$ be standard normal. For real $t$, @prop:mgf-normal gives
$$ \mathbb{E}\big[ e^{t (\rho z + s W) - t^2/2} \big] = e^{t \rho z + s^2 t^2/2 - t^2/2} = e^{(\rho t) z - (\rho t)^2/2} = \sum_{j = 0}^\infty \rho^j H_j(z) \, \frac{t^j}{j!} . $$
On the left, expand by @eq:gsip-generating. By @eq:gsip-dominate with $\rho z + s W$ in place of $z$, the series is dominated by a function with a finite mean. So the left side is $\sum_j U_\rho H_j(z) \, t^j/j!$. Comparing coefficients gives $U_\rho H_j = \rho^j H_j$ at every $z$. For $n \ge 1$, $h_\alpha(\rho z + s W)$ is a product of the independent factors $h_{\alpha_i}(\rho z_i + s W_i)$, so its mean is $\prod_i \rho^{\alpha_i} h_{\alpha_i}(z_i) = \rho^{\lvert \alpha \rvert} h_\alpha(z)$.

Part 2. The operator $U_\rho$ is linear, and by part 1 of @prop:gsip-noise it is bounded on $L^2(\gamma_n)$ with norm at most $1$. Apply it to the partial sums $f^{\le N}$ of @thm:gsip-hermite-basis and use part 1. The images tend to $U_\rho f$, since $\lVert U_\rho f - U_\rho f^{\le N} \rVert_2 \le \lVert f - f^{\le N} \rVert_2$.

Part 3. By part 2 of @prop:gsip-noise, $\mathbb{E}[f(G) f(G')] = \langle f, U_\rho f \rangle$. By part 2 and @eq:gsip-expansion this is $\sum_\alpha \hat{f}(\alpha) \rho^{\lvert \alpha \rvert} \hat{f}(\alpha)$.
:::

So the Hermite expansion turns $U_\rho$ into the multiplication of the part at level $j$ by $\rho^j$, as @prop:nstb-noise-operator does on the cube. For $f = \operatorname{sgn}$ on the line, @exr:gsip-majority-weights finds the weights at the odd levels $j$. They are the limits $c_j$ of the weights of the majority in @thm:nstb-majority.

## Multilinear polynomials

Let $F(x) = \sum_{S \subseteq [n]} c_S \, x^S$ be a multilinear polynomial with real coefficients, where $x^S = \prod_{i \in S} x_i$. A function $f$ on the cube is such a polynomial, with $c_S = \hat{f}(S)$, by @thm:wcub-expansion. Put Gaussian variables into $F$. Since $h_1(z) = z$, each $G^S$ is the basis function $h_\alpha$ with $\alpha_i = 1$ for $i \in S$ and $\alpha_i = 0$ otherwise. So the Hermite expansion of $F(G)$ has only multi-indices with entries $0$ and $1$, and its coefficients are the $c_S$. Hence, by @prop:gsip-eigen and @prop:nstb-noise-operator,
$$ U_\rho \big( F(G) \big) = (T_\rho F)(G) , \qquad \operatorname{Stab}_\rho[F(G)] = \sum_S \rho^{\lvert S \rvert} c_S^2 = \operatorname{Stab}_\rho[F(x)] . $$ {#eq:gsip-multilinear}
Here $T_\rho F = \sum_S \rho^{\lvert S \rvert} c_S x^S$ is a polynomial again. A polynomial that is not multilinear behaves in a different way. On the cube $x_1^2 = 1$, but in Gaussian space $z_1^2 = h_0 + \sqrt{2} \, h_2(z_1)$ has weight $2$ at level $2$. So when we compare the cube with Gaussian space, we always use the multilinear form of $f$.

::: check chk:gsip-hermite

1. Expand $z_1 z_2$ and $z_1^2 z_2$ in the basis $h_\alpha$.
2. Use @prop:gsip-eigen to find $U_\rho (z^2)$, and compare with @chk:gsip-space.
3. Let $F = x_1 x_2 + x_3$. What are $\operatorname{Stab}_\rho[F(x)]$ and $\operatorname{Stab}_\rho[F(G)]$?
:::
