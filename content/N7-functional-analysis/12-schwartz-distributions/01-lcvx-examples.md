---
title: Derivatives of functions with corners
---

Let $f(x) = \frac12 |x|$ on $\mathbb{R}$. For $x \ne 0$, $f'(x) = \frac12 \operatorname{sign} x$ and $f''(x) = 0$. So the pointwise second derivative forgets the corner.

Let $\varphi$ be a $C^2$ function that is $0$ outside a bounded interval. For a $C^2$ function $g$, two integrations by parts give $\int g'' \varphi \, dx = \int g \, \varphi'' \, dx$. The right side makes sense for $g = f$. On $(0, \infty)$,
$$ \int_0^\infty \frac{x}{2} \, \varphi''(x) \, dx = \Big[ \frac{x}{2} \, \varphi'(x) \Big]_0^\infty - \int_0^\infty \frac12 \, \varphi'(x) \, dx = \frac12 \, \varphi(0) , $$
and the integral over $(-\infty, 0)$ also gives $\frac12 \varphi(0)$. So
$$ \int_{\mathbb{R}} f(x) \, \varphi''(x) \, dx = \varphi(0) . $$ {#eq:lcvx-corner}
So $f''$ acts on $\varphi$ as the evaluation at $0$, as the bumps of @fig:lcvx-opening did. Section 12.5 shows that no locally integrable function $g$ has $\int g \varphi \, dx = \varphi(0)$ for all such $\varphi$. So $f''$ is a new object, a linear map on smooth functions with compact support.

Such a map $u$ should be continuous. Its derivative will be $\varphi \mapsto - u(\varphi')$, so the convergence of test functions must control all their derivatives. No single norm does that, as the next two spaces show.

## Two spaces with no good norm

The first space is $C(\mathbb{R})$ with the convergence of G1, uniform convergence on compact sets (@def:fsp-compact-convergence). For $k = 1, 2, \ldots$ let
$$ p_k(g) = \sup_{|x| \le k} |g(x)| . $$
Then $g_j \to g$ uniformly on compact sets exactly when $p_k(g_j - g) \to 0$ for each $k$. No $p_k$ is a norm, since a continuous function can vanish on $[-k, k]$ and not elsewhere.

The second space is $C^\infty[0, 1]$, the smooth functions on $[0, 1]$, with the convergence of all derivatives: $g_j \to g$ when $g_j^{(i)} \to g^{(i)}$ uniformly on $[0, 1]$ for each $i$. For $k = 0, 1, 2, \ldots$ let
$$ q_k(g) = \max_{0 \le i \le k} \sup_{0 \le x \le 1} |g^{(i)}(x)| . $$
Each $q_k$ is a norm, but $q_0$ does not give the convergence. The functions $g_j(x) = \sin(j x)/j$ have $q_0(g_j) \le 1/j \to 0$, while $g_j'(x) = \cos(j x)$, so $q_1(g_j) = 1$ for all $j$.

In both spaces a sequence of functions $p_k$ or $q_k$, each like a norm, gives the convergence. Section 12.2 builds a topology from such a family, and Section 12.3 finds a metric for it. @exr:lcvx-smooth-no-norm shows that no norm gives the topology of $C^\infty[0, 1]$.

## The plan

Section 12.2 defines locally convex spaces and their Hahn-Banach theorem. Section 12.3 treats the Fréchet spaces, where the theorems of Chapter 5 hold. Sections 12.4 to 12.6 build test functions and distributions, and differentiate them. Section 12.7 finds fundamental solutions, and Section 12.8 returns to N5.

::: check chk:lcvx-examples
1. Let $g(x) = |x - 1|$. Express $\int g \, \varphi'' \, dx$ through $\varphi$, for $\varphi$ as in @eq:lcvx-corner.
2. Is $g \mapsto \sup_{|x| \le 1} |g'(x)|$ a norm on $C^1(\mathbb{R})$?
3. Find $q_0(g)$, $q_1(g)$ and $q_2(g)$ for $g(x) = x^2$ on $[0, 1]$.
:::
