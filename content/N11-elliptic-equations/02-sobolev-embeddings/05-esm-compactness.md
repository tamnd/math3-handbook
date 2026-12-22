---
title: Compactness
---

To solve an equation we often make a sequence $u_j$ of approximate solutions, bound it in $H^1(U)$, and take a weak limit $u$ of a subsequence. For a linear equation this is enough. A term such as $u_j^3$ or $\lVert u_j \rVert_{L^2}$ does not pass to a weak limit. For it we need convergence in the norm of some $L^q$. A bound for the gradient gives it, if $q$ stays below the Sobolev exponent.

## The theorem

A linear map is a [[compact-operator|compact operator]] if the image of each bounded sequence has a convergent subsequence. An embedding is *compact* if the map $u \mapsto u$ is a compact operator.

::: theorem thm:esm-rellich-kondrachov (Rellich-Kondrachov theorem)
Let $U \subset \mathbb{R}^n$ be a Lipschitz domain and $1 \le p < \infty$. The following embeddings are compact, by the **Rellich-Kondrachov theorem**:

1. $W^{1,p}(U) \to L^q(U)$ for $1 \le q < p^*$, if $p < n$;
2. $W^{1,p}(U) \to L^q(U)$ for $1 \le q < \infty$, if $p = n$;
3. $W^{1,p}(U) \to C(\bar U)$ with the maximum norm, if $p > n$.

The same is true for $W_0^{1,p}(U)$ on every bounded open set $U$. In particular $W^{1,p}(U) \to L^p(U)$ is compact for all $p$.
:::

::: proof
Let $\lVert u_j \rVert_{W^{1,p}(U)} \le M$ for all $j$. The plan: a bound for the gradient makes translates close in $L^1$, and the Kolmogorov-Riesz theorem gives a subsequence that converges in $L^1$. A bound in a higher $L^b$ lifts this to $L^q$.

*Extension.* Let $v_j = E u_j$ with the operator of @thm:esb-extension. For $W_0^{1,p}(U)$ let $v_j$ be the extension of $u_j$ by $0$. The $v_j$ are bounded in $W^{1,p}(\mathbb{R}^n)$, and all are $0$ outside one ball $B_R$. By Hölder's inequality on $B_R$ they are bounded in $W^{1,1}(\mathbb{R}^n)$.

*Translates.* For a test function $v$ and $h \in \mathbb{R}^n$ we have $v(x + h) - v(x) = \int_0^1 h \cdot \nabla v(x + th) \, dt$. We integrate over $x$ and use Tonelli's theorem:
$$ \int_{\mathbb{R}^n} |v(x + h) - v(x)| \, dx \le |h| \, \lVert \nabla v \rVert_{L^1(\mathbb{R}^n)} . $$ {#eq:esm-translates}
By density this holds for all $v \in W^{1,1}(\mathbb{R}^n)$. So $\lVert v_j(\cdot + h) - v_j \rVert_{L^1} \le C |h|$ with one $C$ for all $j$.

*Convergence in $L^1$.* The set $\{v_j\}$ is bounded in $L^1(\mathbb{R}^n)$, its translates are uniformly close, and its tails outside $B_R$ are $0$. By @thm:lsp-kolmogorov-riesz a subsequence, again called $v_j$, converges in $L^1(\mathbb{R}^n)$.

*Convergence in $L^q$ for $p \le n$.* Let $q > 1$ be as in part 1 or 2. Take $b = p^*$ for $p < n$, and any finite $b > q$ for $p = n$. By @thm:esm-embedding, for $W_0^{1,p}(U)$ too, the $u_j$ are bounded in $L^b(U)$. Then @eq:esm-between with $a = 1$ gives
$$ \lVert u_j - u_k \rVert_{L^q(U)} \le \lVert u_j - u_k \rVert_{L^1(U)}^\theta \, \lVert u_j - u_k \rVert_{L^b(U)}^{1-\theta} \le (C M)^{1-\theta} \, \lVert u_j - u_k \rVert_{L^1(U)}^\theta $$
with a $\theta > 0$. So $(u_j)$ is a Cauchy sequence in $L^q(U)$.

*Convergence for $p > n$.* By @thm:esm-embedding the $u_j$ are bounded in $C^{0,\gamma}(\bar U)$. So they are bounded and equicontinuous on the compact set $\bar U$, and @thm:asc-arzela-ascoli gives a subsequence that converges uniformly. This is also a convergent sequence in $L^p(U)$.
:::

Here is the form in which we use the theorem most often. Let $1 < p < \infty$, and let $(u_j)$ be bounded in $W^{1,p}(U)$, $U$ a Lipschitz domain. Then there are a subsequence and a $u \in W^{1,p}(U)$ with
$$ u_j \to u \ \text{ in } L^p(U) , \qquad \nabla u_j \rightharpoonup \nabla u \ \text{ weakly in } L^p(U) . $$ {#eq:esm-weak-strong}
The weak limit exists by @thm:wtop-reflexive-ball, and a compact operator maps weak limits to limits (@prop:fred-weak-to-norm). The functions converge in the norm. Their gradients in general do not.

## Three ways to lose compactness

Each hypothesis blocks one way to escape. @fig:esm-concentration shows the first and most important one.

::: example ex:esm-lost (Concentration, translation, oscillation)
1. *Concentration at $q = p^*$.* Let $\varphi \ne 0$ be a test function on $B_1 \subset \mathbb{R}^3$ and $u_k(x) = k^{1/2} \varphi(kx)$. By @eq:esm-scaling
$$ \lVert \nabla u_k \rVert_{L^2} = \lVert \nabla \varphi \rVert_{L^2} , \qquad \lVert u_k \rVert_{L^6} = \lVert \varphi \rVert_{L^6} , \qquad \lVert u_k \rVert_{L^2} = k^{-1} \lVert \varphi \rVert_{L^2} . $$ {#eq:esm-bubbles}
The sequence is bounded in $H_0^1(B_1)$ and tends to $0$ in $L^2$. So each weak limit of a subsequence in $H_0^1(B_1)$ or in $L^6(B_1)$ is $0$, and the whole sequence converges weakly to $0$. But the norm in $L^6$ does not change. So no subsequence converges in $L^6(B_1)$.
2. *Translation to infinity.* Let $\varphi \ne 0$ be a test function on $\mathbb{R}^n$ and $u_k(x) = \varphi(x - k e_1)$. All norms are constant. For large $|j - k|$ the supports are disjoint, and $\lVert u_j - u_k \rVert_{L^q}^q = 2 \lVert \varphi \rVert_{L^q}^q$. So the embeddings of $W^{1,p}(\mathbb{R}^n)$ are not compact for any $q$.
3. *Oscillation.* On $U = (0, 1)$ let $u_k(x) = \sin k \pi x$. Then $\lVert u_k \rVert_{L^2}^2 = \frac12$, and $\lVert u_j - u_k \rVert_{L^2}^2 = 1$ for $j \ne k$. No subsequence converges in $L^2$. The gradients are not bounded: $\lVert u_k' \rVert_{L^2} = \frac{k \pi}{\sqrt 2}$.
:::

::: figure fig:esm-concentration {fig=n11-esm-concentration width=0.95}
The functions $u_k(x) = k^{1/2} \varphi(kx)$ in $\mathbb{R}^3$ for $\varphi(x) = (1 - |x|^2)_+^2$ and $k = 1, 2, 4$. (a) The profiles as functions of $r = |x|$. (b) The density $4 \pi r^2 u_k^6$ of the integral of $u_k^6$. The area under each curve is the same, and it moves to $r = 0$. (c) The density $4 \pi r^2 u_k^2$. Its area is $k^{-2}$ times the area for $k = 1$.
:::

The functions $u_k$ are called *bubbles*. In the limit the integral of $u_k^6$ sits in the point $0$, and the weak limit does not see it. Chapter 8 returns to them, since the equation $-\Delta u = u^5$ has the same problem.

## The derivative in the middle

As a first application we bound a gradient by second derivatives and the function. The first term gets a factor as small as we like.

::: lemma lem:esm-interpolation (Interpolation)
Let $U$ be a Lipschitz domain and $1 \le p < \infty$. For each $\varepsilon > 0$ there is a constant $C_\varepsilon$, which depends only on $\varepsilon$, $p$ and $U$, with
$$ \lVert \nabla u \rVert_{L^p(U)} \le \varepsilon \lVert D^2 u \rVert_{L^p(U)} + C_\varepsilon \lVert u \rVert_{L^p(U)} \qquad\text{for all } u \in W^{2,p}(U) . $$ {#eq:esm-interpolation}
:::

::: proof
Suppose that this fails for some $\varepsilon$. Then for each $j$ there is a $u_j$ with $\lVert \nabla u_j \rVert_{L^p} = 1$ and
$$ 1 > \varepsilon \lVert D^2 u_j \rVert_{L^p} + j \lVert u_j \rVert_{L^p} . $$
So $u_j \to 0$ in $L^p(U)$, and each $\partial_i u_j$ is bounded in $W^{1,p}(U)$. By @thm:esm-rellich-kondrachov we can pass to a subsequence for which $\partial_i u_j \to g_i$ in $L^p(U)$ for all $i$. For a test function $\varphi$ we have $\int_U g_i \varphi \, dx = \lim_j \int_U \partial_i u_j \, \varphi \, dx = - \lim_j \int_U u_j \, \partial_i \varphi \, dx = 0$. So $g = 0$. This contradicts $\lVert g \rVert_{L^p} = \lim_j \lVert \nabla u_j \rVert_{L^p} = 1$.
:::

The proof is short, but it does not give a value for $C_\varepsilon$. This is typical for proofs by compactness, and the next section has the same feature.

::: check chk:esm-compactness
Is the embedding $H^1(U) \to L^6(U)$ compact for a Lipschitz domain $U \subset \mathbb{R}^2$? And for $U \subset \mathbb{R}^3$?
:::
