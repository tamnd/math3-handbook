---
title: A path between two Gaussian vectors
---

We want to compare $\mathbb{E} f(X)$ and $\mathbb{E} f(Y)$ for two centred Gaussian vectors in $\mathbb{R}^n$. The idea of this chapter is to join them by a path of Gaussian vectors and to compute the derivative of the mean along the path. The functions and their derivatives must not grow too fast. We say that $f : \mathbb{R}^n \to \mathbb{R}$ has **moderate growth** if $\lvert f(x) \rvert \le a e^{b \lvert x \rvert}$ for all $x$, with constants $a$ and $b$. Then $f(X)$ is integrable for every Gaussian vector $X$, since $e^{b \lvert X \rvert} \le \prod_i (e^{b X_i} + e^{-b X_i})$ has a finite mean.

The first tool replaces a factor $X_i$ by derivatives. It is called **Gaussian integration by parts**.

::: lemma lem:gcp-parts (Gaussian integration by parts) {lean="none: Mathlib has integration by parts on the line, but not this formula for a Gaussian vector"}
Let $X$ be a centred Gaussian vector in $\mathbb{R}^n$ with the covariance matrix $\Sigma$. Let $f : \mathbb{R}^n \to \mathbb{R}$ be continuously differentiable, and let $f$ and its first partial derivatives have moderate growth. Then for each $i$
$$ \mathbb{E} [ X_i f(X) ] = \sum_{j=1}^n \Sigma_{ij} \, \mathbb{E} \, \partial_j f(X) . $$ {#eq:gcp-parts}
:::

For one standard variable the claim is $\mathbb{E} g f(g) = \mathbb{E} f'(g)$. The density $\varphi(x) = e^{-x^2/2}/\sqrt{2\pi}$ has $\varphi'(x) = -x \varphi(x)$, so this is integration by parts. @exr:gcp-parts goes from there to every $\Sigma$. The matrix $\Sigma$ can be singular, and then $X$ has no density on $\mathbb{R}^n$. So the proof does not use a density of $X$.

Now let $X$ and $Y$ be independent centred Gaussian vectors in $\mathbb{R}^n$ with the covariance matrices $\Sigma^X$ and $\Sigma^Y$. For $0 \le u \le 1$ we put
$$ Z_u = \sqrt u \, X + \sqrt{1 - u} \; Y . $$ {#eq:gcp-path}
This is a centred Gaussian vector with the covariance matrix $u \Sigma^X + (1 - u) \Sigma^Y$. The path goes from $Z_0 = Y$ to $Z_1 = X$, and the covariance matrix moves on a line. @fig:gcp-path shows it. The study of $\mathbb{E} f(Z_u)$ as a function of $u$ is **Gaussian interpolation**.

::: figure fig:gcp-path {fig=p8-gcp-path width=1.0 panels=4}
The same $300$ samples of $Z_u = \sqrt u \, X + \sqrt{1-u} \; Y$ for $u = 0$, $\frac13$, $\frac23$ and $1$. The coordinates of $Y$ and of $X$ have variance $1$ and the correlations $-0.6$ and $0.9$. The ellipses have the equation $\langle z, \Sigma_u^{-1} z \rangle = 4$, where $\Sigma_u$ is the covariance matrix of $Z_u$.
:::

::: lemma lem:gcp-interpolation (Gaussian interpolation) {lean="none: not in Mathlib"}
Let $f : \mathbb{R}^n \to \mathbb{R}$ be twice continuously differentiable, and let $f$ and its partial derivatives of the orders $1$ and $2$ have moderate growth. Then $\phi(u) = \mathbb{E} f(Z_u)$ is continuous on $[0, 1]$ and differentiable on $(0, 1)$, with
$$ \phi'(u) = \frac12 \sum_{i,j=1}^n \big( \Sigma^X_{ij} - \Sigma^Y_{ij} \big) \, \mathbb{E} \, \partial_i \partial_j f(Z_u) . $$ {#eq:gcp-interpolation}
:::

::: proof
For all $u$ we have $\lvert f(Z_u) \rvert \le a e^{b(\lvert X \rvert + \lvert Y \rvert)}$, and this bound is integrable. So $\phi$ is continuous by dominated convergence (@thm:mct-dominated).

Let $0 < \delta < \frac12$ and $\delta < u < 1 - \delta$. The chain rule gives
$$ \frac{d}{du} f(Z_u) = \sum_{i=1}^n \partial_i f(Z_u) \Big( \frac{X_i}{2 \sqrt u} - \frac{Y_i}{2 \sqrt{1 - u}} \Big) . $$ {#eq:gcp-chain}
The absolute value is at most $C_\delta \, e^{b'(\lvert X \rvert + \lvert Y \rvert)}$ with constants that do not depend on $u$. So we may differentiate under the mean (@thm:mct-parameter-derivative), and $\phi'(u)$ is the mean of the right side of @eq:gcp-chain.

The pair $(X, Y)$ is a centred Gaussian vector in $\mathbb{R}^{2n}$, and $\mathbb{E} X_i Y_j = 0$. Apply @lem:gcp-parts to it and to the function $(x, y) \mapsto \partial_i f(\sqrt u \, x + \sqrt{1 - u} \; y)$. Its derivative in $x_j$ is $\sqrt u \, \partial_j \partial_i f$, and in $y_j$ it is $\sqrt{1 - u} \; \partial_j \partial_i f$. So
$$ \mathbb{E} X_i \, \partial_i f(Z_u) = \sqrt u \sum_j \Sigma^X_{ij} \, \mathbb{E} \, \partial_i \partial_j f(Z_u) , \qquad \mathbb{E} Y_i \, \partial_i f(Z_u) = \sqrt{1 - u} \sum_j \Sigma^Y_{ij} \, \mathbb{E} \, \partial_i \partial_j f(Z_u) . $$
Insert this in the mean of @eq:gcp-chain. The roots cancel, and @eq:gcp-interpolation follows.
:::

The formula turns a comparison into a question about signs. If for each pair $(i, j)$ the numbers $\Sigma^X_{ij} - \Sigma^Y_{ij}$ and $\partial_i \partial_j f$ have the same sign, then $\phi$ increases and $\mathbb{E} f(Y) \le \mathbb{E} f(X)$ (@thm:mean-value-theorem). The next three sections choose $f$.

::: example ex:gcp-square (A quadratic function)
For $f(x) = x_i x_j$ with $i \ne j$ the only second derivatives that are not zero are $\partial_i \partial_j f = \partial_j \partial_i f = 1$. The formula gives $\phi'(u) = \Sigma^X_{ij} - \Sigma^Y_{ij}$. This agrees with the direct computation $\mathbb{E} f(Z_u) = u \Sigma^X_{ij} + (1 - u) \Sigma^Y_{ij}$.
:::

::: check chk:gcp-interpolation
1. Compute $\mathbb{E} g^4$ for $g \sim N(0, 1)$ with @eq:gcp-parts.
2. Let $f$ be convex as in @lem:gcp-interpolation, and let $\Sigma^X - \Sigma^Y$ be positive semidefinite. Which of $\mathbb{E} f(X)$ and $\mathbb{E} f(Y)$ is larger?
:::
