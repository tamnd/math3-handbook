---
title: "Derivatives"
---

The derivative $\partial^\beta$ has the symbol $(2\pi i \xi)^\beta$, which is not bounded. But quotients of such symbols can be bounded, and then one derivative controls another. For example $\partial_i \partial_j u = T_m \Delta u$ with $m = \xi_i \xi_j / |\xi|^2$. We use this to compare two ways to say that $u$ has $k$ derivatives in $L^p$.

For $s \in \mathbb{R}$ let $\langle \xi \rangle = (1 + |\xi|^2)^{1/2}$, and let $J_s$ be the operator on $\mathcal{S}'(\mathbb{R}^n)$ with the symbol $\langle \xi \rangle^s$. This symbol has temperate growth, and $J_s J_t = J_{s+t}$. So $J_s$ is a bijection with the inverse $J_{-s}$.

::: definition def:hml-bessel-potential (Bessel potential space) {lean="none: Mathlib has these operators on tempered distributions but not the spaces for p other than 2"}
Let $1 < p < \infty$ and $s \in \mathbb{R}$. The **Bessel potential space** $H^{s,p}(\mathbb{R}^n)$ is the space of all $u \in \mathcal{S}'(\mathbb{R}^n)$ with $J_s u \in L^p(\mathbb{R}^n)$. Its norm is $\lVert u \rVert_{H^{s,p}} = \lVert J_s u \rVert_p$.
:::

The map $J_s$ is an isometry from $H^{s,p}$ onto $L^p$, so $H^{s,p}$ is a Banach space. For $p = 2$ it is the space $H^s$ of @def:tdis-sobolev. The functions in $H^{s,p}$ are the $J_{-s} f$ with $f \in L^p$, and $J_{-s} f$ is a Bessel potential of $f$.

::: example ex:hml-bessel-kernel (The kernel for $n = 1$ and $s = 2$)
Let $G(x) = \pi e^{-2\pi |x|}$ on $\mathbb{R}$. Then
$$ \hat G(\xi) = \pi \int_0^\infty \big( e^{-2\pi x (1 + i\xi)} + e^{-2\pi x (1 - i\xi)} \big) \, dx = \frac12 \Big( \frac{1}{1 + i\xi} + \frac{1}{1 - i\xi} \Big) = \frac{1}{1 + \xi^2} . $$ {#eq:hml-bessel-kernel}
So $J_{-2} f = f * G$, and $\int G \, dx = \hat G(0) = 1$. By @ex:hml-positive the norm of $J_{-2}$ on $L^p$ is $1$ for all $p$. The function $u = f * G$ solves $u - \frac{1}{4\pi^2} u'' = f$. In the scale of this book $J_2 = I - \frac{1}{4\pi^2} \Delta$, because $\Delta$ has the symbol $-4\pi^2 |\xi|^2$. The dilation $x \mapsto 2\pi x$ turns it into $I - \Delta$.
:::

The second way uses the derivatives themselves.

::: definition def:hml-wkp (Derivatives in $L^p$) {lean="none: Mathlib has no Sobolev spaces with weak derivatives on Rn for general p"}
Let $k \ge 0$ be an integer and $1 \le p \le \infty$. The space $W^{k,p}(\mathbb{R}^n)$ consists of the functions $u \in L^p(\mathbb{R}^n)$ whose derivatives $\partial^\beta u$ in the sense of distributions are in $L^p(\mathbb{R}^n)$ for $|\beta| \le k$. Its norm is $\lVert u \rVert_{W^{k,p}} = \sum_{|\beta| \le k} \lVert \partial^\beta u \rVert_p$.
:::

::: theorem thm:hml-bessel-potential (The two spaces are equal) {lean="none: new; Mathlib has no multiplier theorem on Lp"}
Let $1 < p < \infty$, and let $k \ge 0$ and $n \ge 1$ be integers. For $u \in \mathcal{S}'(\mathbb{R}^n)$ the following are equivalent.

1. $u \in H^{k,p}(\mathbb{R}^n)$.
2. $u \in W^{k,p}(\mathbb{R}^n)$.
3. $u \in L^p(\mathbb{R}^n)$ and $\partial_j^k u \in L^p(\mathbb{R}^n)$ for $j = 1, \dots, n$.

There is a constant $C$ that depends only on $k$, $p$ and $n$ such that for these $u$
$$ \tfrac1C \lVert u \rVert_{H^{k,p}} \le \lVert u \rVert_p + \sum_{j=1}^n \lVert \partial_j^k u \rVert_p \le (n + 1) \lVert u \rVert_{W^{k,p}} \le C \lVert u \rVert_{H^{k,p}} . $$ {#eq:hml-bessel-equivalence}
:::

So the pure derivatives of the highest order control all mixed and all intermediate derivatives. The proof writes each operation as a multiplier and tests Mikhlin's condition. To avoid long derivatives we first collect the symbols whose derivatives have the right size.

::: proof
*Orders.* Say that a smooth function $g$ on $\mathbb{R}^n$ has the order $r \in \mathbb{R}$ if $|\partial^\gamma g(\xi)| \le C_\gamma \langle \xi \rangle^{r - |\gamma|}$ for all $\xi$ and $\gamma$. We use four facts.

- A polynomial of degree at most $d$ has the order $d$.
- If $g$ and $h$ have the orders $r$ and $s$, then $gh$ has the order $r + s$, by the product rule.
- Let $g > 0$ have the order $r$ with $g \ge c \langle \xi \rangle^r$, $c > 0$, and let $a \in \mathbb{R}$. Then $g^a$ has the order $ar$, because $\partial^\gamma g^a$ is a sum of terms $C g^{a - l} \, \partial^{\gamma_1} g \cdots \partial^{\gamma_l} g$ with $\gamma_1 + \dots + \gamma_l = \gamma$. In particular $\langle \xi \rangle^s = (1 + |\xi|^2)^{s/2}$ has the order $s$.
- A function of an order $r \le 0$ satisfies @eq:hml-mikhlin, because $\langle \xi \rangle^{r - |\gamma|} \le |\xi|^{-|\gamma|}$. By @thm:hml-mikhlin it is in $\mathcal{M}_p$. On $\mathcal{S}$ the operators of the two cases of @def:fpde-multiplier agree. Both are continuous from $L^p$ to $\mathcal{S}'$, so they agree on $L^p$.

*From 1 to 2.* Let $f = J_k u \in L^p$. For $|\beta| \le k$ we have $\partial^\beta u = T_a f$ with $a(\xi) = (2\pi i \xi)^\beta \langle \xi \rangle^{-k}$. This function has the order $|\beta| - k \le 0$. So $\lVert \partial^\beta u \rVert_p \le C \lVert f \rVert_p$, which gives the last inequality of @eq:hml-bessel-equivalence.

*From 2 to 3.* This holds by definition, and it gives the middle inequality.

*From 3 to 1.* Let $k \ge 1$ and $D(\xi) = 1 + \sum_j \xi_j^{2k}$. The function $\sum_j \xi_j^{2k}$ is homogeneous and positive on the unit sphere, so $D \ge c \langle \xi \rangle^{2k}$ with some $c > 0$. We split
$$ \langle \xi \rangle^k = b_0(\xi) + \sum_{j=1}^n b_j(\xi) \, \xi_j^k , \qquad b_0 = \frac{\langle \xi \rangle^k}{D} , \quad b_j = \frac{\langle \xi \rangle^k \xi_j^k}{D} . $$ {#eq:hml-split}
By the facts above $b_0$ has the order $k - 2k = -k$, and $b_j$ has the order $k + k - 2k = 0$. So all of them are in $\mathcal{M}_p$. The symbol of $\partial_j^k$ is $(2\pi i \xi_j)^k$. Hence
$$ J_k u = T_{b_0} u + (2\pi i)^{-k} \sum_{j=1}^n T_{b_j} \partial_j^k u . $$
The right side is in $L^p$, with the norm at most $C \big( \lVert u \rVert_p + \sum_j \lVert \partial_j^k u \rVert_p \big)$. For $k = 0$ there is nothing to prove.
:::

::: pitfall
For $p = 1$ and $p = \infty$ the proof breaks down, because $b_j$ is in general not in $\mathcal{M}_1$. For $n \ge 2$ and $k \ge 1$ the result fails too [@stein1970, Chapter V]. @exr:hml-l1 shows one reason: $\Delta u \in L^1$ does not control $\partial_1^2 u$ in $L^1$.
:::

The operator $T_{b_j}$ is a tool of the theory of elliptic equations. If $P(\xi)$ is a polynomial with $|P(\xi)| \ge c \langle \xi \rangle^k$ and of degree $k$, then $u = T_{1/P} f$ has all derivatives of order at most $k$ in $L^p$ when $f \in L^p$. N11 extends this to equations with variable coefficients and to domains.

::: check chk:hml-derivatives
1. For which $p$ with $1 < p < \infty$ is $\delta_0 \in H^{-2,p}(\mathbb{R})$?
2. Show that $\lVert \partial_1 u \rVert_p \le C (\lVert u \rVert_p + \lVert \Delta u \rVert_p)$ for $1 < p < \infty$ and $u \in \mathcal{S}(\mathbb{R}^n)$.
3. Which step of the proof uses that $k$ is an integer?
:::
