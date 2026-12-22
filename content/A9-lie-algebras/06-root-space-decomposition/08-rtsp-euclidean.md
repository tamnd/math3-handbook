---
title: The Euclidean space of the roots
---

The roots are linear functions on a complex space. In the figures we draw them as vectors in a real plane, with lengths and angles. This section justifies the drawings.

## A form on the dual space

The isomorphism $\lambda \mapsto t_\lambda$ of @cor:rtsp-form-on-h carries $\kappa$ from $H$ to $H^*$. For $\lambda, \mu \in H^*$ we put
$$ (\lambda, \mu) = \kappa(t_\lambda, t_\mu) = \lambda(t_\mu) = \mu(t_\lambda) . $$ {#eq:rtsp-form-dual}
This is a nondegenerate symmetric bilinear form on $H^*$. For roots $\alpha, \beta$, @eq:rtsp-coroot gives
$$ \beta(h_\alpha) = \frac{2(\beta, \alpha)}{(\alpha, \alpha)} = \langle \beta, \alpha \rangle, $$ {#eq:rtsp-cartan-integer}
where the last symbol is a short name for this integer. It is linear in $\beta$ and not in $\alpha$. By @prop:rtsp-form-sum and $\dim L_\gamma = 1$, for all $\lambda, \mu \in H^*$,
$$ (\lambda, \mu) = \sum_{\gamma \in \Phi} \gamma(t_\lambda)\gamma(t_\mu) = \sum_{\gamma \in \Phi} (\gamma, \lambda)(\gamma, \mu) . $$ {#eq:rtsp-form-as-sum}

Over $\mathbb{C}$ a form has no sign: $(\lambda, \lambda)$ can be any complex number. The step that brings in real numbers is the integrality of @eq:rtsp-cartan-integer.

::: lemma lem:rtsp-rational (Rational values) {lean="none: needs the rational form of the Killing form on the roots, which Mathlib does not state"}
For $\alpha, \beta \in \Phi$ the number $(\alpha, \beta)$ is rational, and
$$ \frac{1}{(\alpha, \alpha)} = \frac14\sum_{\gamma \in \Phi} \langle \gamma, \alpha \rangle^2 > 0 . $$ {#eq:rtsp-length}
:::

::: proof
Since $h_\alpha = 2t_\alpha/(\alpha, \alpha)$, we have $\kappa(h_\alpha, h_\alpha) = 4/(\alpha, \alpha)$. By @prop:rtsp-form-sum, $\kappa(h_\alpha, h_\alpha) = \sum_\gamma \gamma(h_\alpha)^2$. The numbers $\gamma(h_\alpha) = \langle\gamma, \alpha\rangle$ are integers, and for $\gamma = \pm\alpha$ they are $\pm2$. So the sum is a positive integer, and this proves the formula. So $(\alpha, \alpha)$ is rational, and $(\beta, \alpha) = \tfrac12\langle\beta, \alpha\rangle(\alpha, \alpha)$ is rational too.
:::

## The real span

::: theorem thm:rtsp-euclidean (The Euclidean space of the roots) {lean="none: Mathlib gives a root system of the roots but not the Euclidean space over ℝ in the book form"}
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$ with a maximal toral subalgebra $H$ and the set of roots $\Phi$. Let $E \subseteq H^*$ be the set of all combinations of roots with real coefficients.

1. $E$ is a real vector space with $\dim_{\mathbb{R}} E = \dim_{\mathbb{C}} H$. Every root is a combination with rational coefficients of the roots in a basis of $H^*$ chosen from $\Phi$.
2. The form $(\,\cdot\,, \cdot\,)$ has real values on $E$, and it is an inner product on $E$.
3. For $\alpha, \beta \in \Phi$, the number $\langle\beta, \alpha\rangle = 2(\beta, \alpha)/(\alpha, \alpha)$ is an integer, and $\beta - \langle\beta, \alpha\rangle\alpha \in \Phi$.
:::

::: proof
1. By @lem:rtsp-root-facts, $\Phi$ spans $H^*$ over $\mathbb{C}$. So we can choose roots $\alpha_1, \dots, \alpha_n$ that form a basis of $H^*$, where $n = \dim_{\mathbb{C}} H$. Let $\beta \in \Phi$. Then $\beta = \sum_i c_i\alpha_i$ with $c_i \in \mathbb{C}$. Apply both sides to $h_{\alpha_j}$:
$$ \sum_{i=1}^n \langle\alpha_i, \alpha_j\rangle c_i = \langle\beta, \alpha_j\rangle \qquad (j = 1, \dots, n) . $$ {#eq:rtsp-rational-system}
This is a linear system for the $c_i$ with integer coefficients and integer right sides. The coroots $h_{\alpha_j}$ are nonzero multiples of the $t_{\alpha_j}$, which form a basis of $H$. So the matrix of the numbers $\alpha_i(h_{\alpha_j})$, for two bases of $H^*$ and $H$, is invertible. The unique solution of an invertible system over $\mathbb{Q}$ is rational, so $c_i \in \mathbb{Q}$.

So $E$ is the set of the combinations of $\alpha_1, \dots, \alpha_n$ with real coefficients. These roots are independent over $\mathbb{C}$, so they are independent over $\mathbb{R}$, and $\dim_{\mathbb{R}} E = n$.

2. For roots the values of the form are rational (@lem:rtsp-rational), so for combinations with real coefficients they are real. The form is symmetric and bilinear. Let $\lambda \in E$. By @eq:rtsp-form-as-sum, $(\lambda, \lambda) = \sum_{\gamma \in \Phi} (\gamma, \lambda)^2$, a sum of squares of real numbers. So $(\lambda, \lambda) \geq 0$. If it is $0$, then $\gamma(t_\lambda) = (\gamma, \lambda) = 0$ for all $\gamma \in \Phi$. The roots span $H^*$, so $t_\lambda = 0$ and $\lambda = 0$.

3. This is @cor:rtsp-reflection-closed with @eq:rtsp-cartan-integer.
:::

So $E$ is a Euclidean space, and roots have lengths $\sqrt{(\alpha, \alpha)}$ and angles $\theta$ with $\cos\theta = (\alpha, \beta)/\sqrt{(\alpha, \alpha)(\beta, \beta)}$. The matrix of the form on $E$ in the basis $\alpha_1, \dots, \alpha_n$ is a positive definite matrix (@def:positive-definite) with rational entries.

What does the map $\beta \mapsto \beta - \langle\beta, \alpha\rangle\alpha$ do in this space? It fixes the vectors orthogonal to $\alpha$ and sends $\alpha$ to $-\alpha$. So it is the reflection in the hyperplane orthogonal to $\alpha$. Part 3 says that this reflection maps the set of roots to itself, as for the hexagon. Chapter 7 studies all finite sets of vectors with this property.

::: example ex:rtsp-hexagon (The hexagon of $\mathfrak{sl}_3$ is regular)
In $\mathfrak{sl}_n$ we have $\kappa(x, y) = 2n\operatorname{tr}(xy)$ (@prop:kill-sl-n). For $\alpha = \varepsilon_i - \varepsilon_j$ this gives $t_\alpha = \tfrac{1}{2n}(E_{ii} - E_{jj})$ and $(\alpha, \alpha) = \alpha(t_\alpha) = \tfrac1n$. For $n = 3$, let $\alpha = \varepsilon_1 - \varepsilon_2$ and $\beta = \varepsilon_2 - \varepsilon_3$. Then
$$ (\alpha, \alpha) = (\beta, \beta) = \tfrac13, \qquad (\alpha, \beta) = \beta(t_\alpha) = \tfrac16 \cdot (-1) = -\tfrac16, \qquad \cos\theta = \frac{-1/6}{1/3} = -\tfrac12 . $$
The angle is $120$ degrees. For $\alpha + \beta$ the square of the length is $\tfrac13 + \tfrac13 - 2 \cdot \tfrac16 = \tfrac13$, and it lies in the middle between them. So the six roots have equal lengths, and neighbors form an angle of $60$ degrees. This is the regular hexagon of @fig:rtsp-opening.

We check @eq:rtsp-length. The values of the roots at $h_\alpha = \operatorname{diag}(1, -1, 0)$ are $\pm2, \pm1, \pm1$, and $\tfrac14 \cdot 12 = 3 = 1/(\alpha, \alpha)$.
:::

::: check chk:rtsp-euclidean
1. Compute $\langle\alpha, \beta\rangle$, $\langle\beta, \alpha\rangle$ and the angle for $\alpha = \varepsilon_1 - \varepsilon_2$ and $\beta = \varepsilon_1 - \varepsilon_3$ in $\mathfrak{sl}_3$.
2. Let $\Phi$ be the roots of $\mathfrak{sl}_2$, and let $\alpha$ be one of them. Find $(\alpha, \alpha)$ from @eq:rtsp-length.
3. Let $\alpha, \beta \in \Phi$. Show that $\langle\alpha, \beta\rangle = 0$ exactly when $\langle\beta, \alpha\rangle = 0$.
:::
