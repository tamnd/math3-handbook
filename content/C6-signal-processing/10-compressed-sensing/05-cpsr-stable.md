---
title: Noise and inexact sparsity
---

Real data have errors, and real signals are only nearly sparse. The wavelet coefficients of a picture are mostly small, but few of them are exactly $0$. Does a small change of the assumptions change the answer only a little?

Let $y = Ax + e$ with an error $e$ of size $\lVert e \rVert \le \varepsilon$, where we know $\varepsilon$ but not $e$. The equation $Az = y$ is then too strict, and we allow every $z$ that explains the data up to $\varepsilon$:
$$ \text{minimize } \lVert z \rVert_1 \quad \text{subject to} \quad \lVert Az - y \rVert \le \varepsilon . $$ {#eq:cpsr-noisy}
For $\varepsilon = 0$ this is basis pursuit. The number $\sigma_k(x)_1$ from @sec:sprs-opening measures how far $x$ is from a $k$-sparse vector: it is the sum of the sizes of all entries except the $k$ largest ones.

::: theorem thm:cpsr-stable-recovery (Stable recovery) {lean="none: the stable recovery bound needs the robust null space property with the constants C_0 and C_1 and a block decomposition of the error, which has no short proof from Mathlib"}
Let $2k \le N$ and $\delta = \delta_{2k} < \sqrt2 - 1$. Let $x \in \mathbb{K}^N$ be any vector, let $\lVert Ax - y \rVert \le \varepsilon$, and let $z$ be a solution of @eq:cpsr-noisy. Then
$$ \lVert z - x \rVert \le C_0 \frac{\sigma_k(x)_1}{\sqrt k} + C_1 \varepsilon , $$ {#eq:cpsr-stable}
where, with $\rho = \frac{\sqrt2 \, \delta}{1 - \delta} < 1$,
$$ C_0 = \frac{2(1 + \rho)}{1 - \rho} , \qquad C_1 = \frac{4 \sqrt{1 + \delta}}{(1 - \delta)(1 - \rho)} . $$ {#eq:cpsr-constants}
:::

::: proof
We follow Candès [@candes2008]. Let $h = z - x$. Let $S_0$ hold the $k$ largest entries of $x$, and cut the rest of $h$ into blocks: $S_1$ holds the $k$ largest entries of $h$ outside $S_0$, $S_2$ the next $k$, and so on. Let $T = S_0 \cup S_1$, and write $a = \frac{1}{\sqrt k} \lVert h_{S_0^c} \rVert_1$ and $b = \frac{1}{\sqrt k} \sigma_k(x)_1$.

*Step 1: blocks.* As in @eq:cpsr-blocks, now starting with $S_1$, we get $\sum_{j \ge 2} \lVert h_{S_j} \rVert \le a$.

*Step 2: the 1-norm.* Both $x$ and $z$ satisfy the constraint, so $\lVert x \rVert_1 \ge \lVert x + h \rVert_1$. We split the right side:
$$ \lVert x \rVert_1 \ge \lVert x_{S_0} \rVert_1 - \lVert h_{S_0} \rVert_1 + \lVert h_{S_0^c} \rVert_1 - \lVert x_{S_0^c} \rVert_1 . $$
Since $\lVert x_{S_0^c} \rVert_1 = \sigma_k(x)_1$, this says $\lVert h_{S_0^c} \rVert_1 \le \lVert h_{S_0} \rVert_1 + 2 \sigma_k(x)_1$. With $\lVert h_{S_0} \rVert_1 \le \sqrt k \, \lVert h_{S_0} \rVert$ we obtain
$$ a \le \lVert h_{S_0} \rVert + 2b \le \lVert h_T \rVert + 2b . $$ {#eq:cpsr-cone}

*Step 3: the data.* We have $\lVert Ah \rVert \le \lVert Az - y \rVert + \lVert y - Ax \rVert \le 2\varepsilon$. Since $h_T$ is $2k$-sparse,
$$ (1 - \delta) \lVert h_T \rVert^2 \le \lVert A h_T \rVert^2 = \langle A h_T, Ah \rangle - \sum_{j \ge 2} \langle A h_T, A h_{S_j} \rangle . $$
The first term is at most $\sqrt{1 + \delta} \, \lVert h_T \rVert \cdot 2\varepsilon$. In the other terms $h_T = h_{S_0} + h_{S_1}$, and @lem:cpsr-disjoint bounds each product by $\delta (\lVert h_{S_0} \rVert + \lVert h_{S_1} \rVert) \lVert h_{S_j} \rVert \le \sqrt2 \, \delta \lVert h_T \rVert \lVert h_{S_j} \rVert$. If $h_T = 0$, the next bound is trivial. Otherwise we divide by $(1 - \delta) \lVert h_T \rVert$ and use step 1:
$$ \lVert h_T \rVert \le \alpha \varepsilon + \rho a , \qquad \alpha = \frac{2 \sqrt{1 + \delta}}{1 - \delta} . $$

*Step 4: the end.* We put @eq:cpsr-cone into the last bound and solve for $\lVert h_T \rVert$. This is possible because $\rho < 1$, and it gives $\lVert h_T \rVert \le \frac{\alpha\varepsilon + 2\rho b}{1 - \rho}$. Finally
$$ \lVert h \rVert \le \lVert h_T \rVert + \sum_{j \ge 2} \lVert h_{S_j} \rVert \le \lVert h_T \rVert + a \le 2 \lVert h_T \rVert + 2b \le \frac{2\alpha}{1 - \rho} \varepsilon + \frac{2(1 + \rho)}{1 - \rho} b . $$
:::

If $x$ is $k$-sparse and $\varepsilon = 0$, the right side of @eq:cpsr-stable is $0$. So the theorem contains the exact recovery, and with the weaker condition $\delta_{2k} < 0.4142$ (@exr:cpsr-stable-exact).

::: example ex:cpsr-constants (The constants for $\delta = 0.2$)
Let $\delta_{2k} = 0.2$. Then $\rho = \frac{0.2 \sqrt2}{0.8} = 0.35355$, and
$$ C_0 = \frac{2 \cdot 1.35355}{0.64645} = 4.1877 , \qquad C_1 = \frac{4 \sqrt{1.2}}{0.8 \cdot 0.64645} = 8.4728 . $$
An error of size $0.001$ in the data moves the reconstruction of a $k$-sparse vector by at most $0.0085$. If we knew the support, least squares with these columns would have an error of at most $\frac{\varepsilon}{\sqrt{1 - \delta}} = 1.118 \, \varepsilon$. So the price for the unknown support is a constant factor. @fig:cpsr-constants shows how the constants grow with $\delta_{2k}$.
:::

::: figure fig:cpsr-constants {fig=c6-cpsr-constants width=0.7}
The constants $C_0$ (solid) and $C_1$ (dashed) of @thm:cpsr-stable-recovery. Both tend to $\infty$ when $\delta_{2k}$ approaches $\sqrt2 - 1$, and at $\delta_{2k} = 0$ they are $2$ and $4$.
:::

What does the first term mean? Let the sizes of the entries of $x$, in falling order, be $1, \frac14, \frac19, \dots$. Then $\sigma_k(x)_1 \le \sum_{j > k} \frac{1}{j^2} \le \frac1k$, and the theorem bounds the error for $\varepsilon = 0$ by $C_0 k^{-3/2}$. The best approximation with $k$ terms, for which one must know $x$, has an error of the order $k^{-3/2}$ too. So basis pursuit does almost as well as someone who sees the signal.

::: example ex:cpsr-noise (The running vector with noise)
We take the running vector $x$ and the matrix of @ex:cpsr-vector and add to each of the $64$ data a normal error with the standard deviation $0.05$. The error vector has the norm $\varepsilon = 0.368$. The solution $z$ of @eq:cpsr-noisy has $33$ nonzero entries and the error $\lVert z - x \rVert = 0.771$, which is $2.1 \, \varepsilon$. A random search as in @sec:cpsr-isometry finds $\delta_{16} \ge \delta_8 \ge 1.1$ for this matrix. So the hypothesis of the theorem fails, and it gives no number here.

The entries of $z$ at the $8$ right places have sizes of at least $1.00$, and the largest entry at a wrong place has the size $0.12$. So the picture of $z$ shows the support. If we now solve a least squares problem with these $8$ columns only, the error falls to $0.171$. The first solution is too small in its large entries, because the 1-norm pays for them. The second step repairs this.
:::

## The best condition

The number $\sqrt2 - 1$ belongs to this proof and not to the problem. Cai and Zhang proved that $\delta_{2k} < \frac{1}{\sqrt2} \approx 0.707$ is enough for a stable recovery, and that no larger constant can stand there for all $k$ [@caizhang2014]. @exr:cpsr-sharp is about the second part.

## The lasso

One often solves the lasso (@def:prox-lasso), with $\frac12 \lVert Az - y \rVert^2 + \lambda \lVert z \rVert_1$, in place of @eq:cpsr-noisy. The two problems are closely related. If $z$ solves the lasso for some $\lambda > 0$, then $z$ also solves @eq:cpsr-noisy with $\varepsilon = \lVert Az - y \rVert$. For if $\lVert Aw - y \rVert \le \varepsilon$, then $\lambda \lVert w \rVert_1 \ge \lambda \lVert z \rVert_1$, because $z$ has the smallest sum. So the theorem applies to $z$ whenever this $\varepsilon$ is at least the size of the error $e$.

::: check chk:cpsr-stable
1. Which step of the proof uses that $z$ is a solution of @eq:cpsr-noisy, and which steps hold for every $z$?
2. What happens to the bound if we take $\varepsilon$ ten times too large? What can go wrong if it is too small?
3. Let $x$ have $100$ entries of the size $1$ and the others $0$, and let $k = 25$. How large is the first term of @eq:cpsr-stable for $C_0 = 4.1877$?
:::
