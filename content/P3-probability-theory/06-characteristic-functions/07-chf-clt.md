---
title: The central limit theorem
---

Let the steps $X_k$ be independent and uniform on $[-\sqrt{3}, \sqrt{3}]$, with the mean $0$ and the variance $1$. By @prop:chf-table and @prop:chf-basic, a step has the characteristic function $\varphi(t) = \sin(\sqrt{3} t) / (\sqrt{3} t)$. The standardized sum $Z_n = (X_1 + \cdots + X_n)/\sqrt{n}$ has the characteristic function $\varphi_n(t) = \varphi(t/\sqrt{n})^n$. The Go program computes it:

| $n$ | $\varphi_n(1)$ | $\varphi_n(2)$ | largest gap to $e^{-t^2/2}$ on $[0, 4]$ |
| --- | --- | --- | --- |
| $1$ | $0.56986$ | $-0.09149$ | $0.26053$ |
| $2$ | $0.58997$ | $0.06787$ | $0.06747$ |
| $5$ | $0.60026$ | $0.11193$ | $0.02340$ |
| $20$ | $0.60500$ | $0.12982$ | $0.00551$ |
| $100$ | $0.60623$ | $0.13425$ | $0.00109$ |
| limit | $0.60653$ | $0.13534$ | |

The limit row is $e^{-1/2}$ and $e^{-2}$, the values of the standard normal characteristic function. The gap falls like $1/n$: times $n$, it is $0.110$ for $n = 20$ and $0.109$ for $n = 100$. The reason is in the Taylor series of $\varphi$. This law is symmetric with $\mathbb{E} X^4 = 9/5$, so $\varphi(s) = 1 - s^2/2 + 3s^4/40 + O(s^6)$ and $\log \varphi(s) = -s^2/2 - s^4/20 + O(s^6)$. Then $n \log \varphi(t/\sqrt{n}) = -t^2/2 - t^4/(20n) + O(1/n^2)$, and the gap is close to $e^{-t^2/2} t^4 / (20n)$. This is largest at $t = 2$, where it is $16 e^{-2} / (20n) = 0.108/n$. @fig:chf-clt draws the functions $\varphi(t/\sqrt{n})^n$ for four values of $n$, with their limit.

::: figure fig:chf-clt {fig=p3-chf-clt width=0.8}
The characteristic functions $\varphi(t/\sqrt{n})^n$ of the standardized sums of $n$ uniform steps, for $n = 1$, $2$, $5$ and $20$, against the standard normal characteristic function $e^{-t^2/2}$ (dashed). Already for $n = 5$ the curves are close.
:::

## The proof of the central limit theorem

Volume P1 stated the central limit theorem (@thm:clt) and sketched its proof with characteristic functions, which it wrote $\psi$. All the parts are now proved: the second-order expansion (@cor:chf-second-order), the products (@lem:chf-power-gap), the normal characteristic function (@prop:chf-table) and the continuity theorem (@thm:chf-levy-continuity).

::: theorem thm:chf-clt (The central limit theorem)
Let $X_1, X_2, \ldots$ be independent with the same law, with the mean $m$ and the variance $\sigma^2$, where $0 < \sigma^2 < \infty$. Let $S_n = X_1 + \cdots + X_n$. Then $(S_n - nm)/(\sigma \sqrt{n}) \Rightarrow Z$ with $Z$ standard normal, and the distribution functions converge uniformly on $\mathbb{R}$. This proves @thm:clt.
:::

::: proof
Let $Y_k = (X_k - m)/\sigma$. These are independent with the same law, $\mathbb{E} Y_k = 0$ and $\mathbb{E} Y_k^2 = 1$. Let $\varphi$ be their characteristic function. The variable $Z_n = (S_n - nm)/(\sigma \sqrt{n}) = (Y_1 + \cdots + Y_n)/\sqrt{n}$ has the characteristic function $\varphi(t/\sqrt{n})^n$, by @prop:chf-sum and @prop:chf-basic.

Fix $t$. By @cor:chf-second-order, $\varphi(t/\sqrt{n}) = 1 - t^2/(2n) + r_n$ with $n r_n \to 0$. For $n \ge t^2/2$, the number $1 - t^2/(2n)$ lies in $[0, 1]$, and $\lvert \varphi(t/\sqrt{n}) \rvert \le 1$. By @lem:chf-power-gap,
$$ \Big\lvert \varphi(t/\sqrt{n})^n - \Big(1 - \frac{t^2}{2n}\Big)^n \Big\rvert \le n \lvert r_n \rvert \to 0 . $$
By @lem:clt-exp-limit with $c_n = -t^2/2$, $(1 - t^2/(2n))^n \to e^{-t^2/2}$. So $\varphi_{Z_n}(t) \to e^{-t^2/2}$ for each $t$. The limit is continuous, and by @prop:chf-table it is the characteristic function of $Z$. By @thm:chf-levy-continuity, $Z_n \Rightarrow Z$.

The normal distribution function $\Phi$ is continuous, so by @prop:wconv-cdf, $\mathbb{P}(Z_n \le x) \to \Phi(x)$ for every $x$. By Pólya's theorem (@prop:clt-polya), the convergence is uniform.
:::

::: lean thm:chf-clt
:::

The proof needs only the second moment. The moment generating function proof of P1 needed $M$ to be finite near $0$, and that fails, for example, for the law with the density $c/(1 + \lvert x \rvert^5)$, which has a finite variance. The steps need not have the same law: the next chapter proves Lindeberg's theorem with the same tools, using the full bound of @cor:chf-second-order.

## The Poisson limit

Characteristic functions also handle limits that are not normal. P1 proved the Poisson limit theorem (@thm:poisson-limit) by a direct computation with the masses. Here is a short proof with characteristic functions.

::: proposition prop:chf-poisson-limit (The Poisson limit)
Let $X_n$ be binomial($n$, $p_n$) with $n p_n \to \lambda > 0$. Then $X_n \Rightarrow X$, where $X$ is Poisson with the mean $\lambda$.
:::

::: proof
Fix $t$, and let $w_n = p_n (e^{it} - 1)$, so $\lvert w_n \rvert \le 2 p_n$. The characteristic function of $X_n$ is $(1 + w_n)^n$, by @prop:chf-table. Here $1 + w_n = 1 - p_n + p_n e^{it}$ has the modulus at most $1$, and so does $e^{w_n}$, since $\lvert e^{w_n} \rvert = e^{p_n(\cos t - 1)}$. By @lem:chf-power-gap,
$$ \big\lvert (1 + w_n)^n - e^{n w_n} \big\rvert \le n \lvert e^{w_n} - 1 - w_n \rvert \le n \lvert w_n \rvert^2 \le 4 n p_n^2 \to 0 . $$
The middle step uses $\lvert e^w - 1 - w \rvert \le \lvert w \rvert^2 \sum_{k \ge 2} 1/k! \le \lvert w \rvert^2$ for $\lvert w \rvert \le 1$, which holds for large $n$ since $p_n \to 0$. Also $e^{n w_n} = e^{n p_n (e^{it} - 1)} \to e^{\lambda(e^{it} - 1)}$. So the characteristic functions converge to that of the Poisson law, and @thm:chf-levy-continuity finishes the proof.
:::

::: lean prop:chf-poisson-limit
:::

::: example ex:chf-poisson-numbers (Binomial against Poisson)
Take $p_n = 2/n$, so $\lambda = 2$. The Go program computes the largest gap between the two characteristic functions on $[-\pi, \pi]$, and the sum $\sum_k \lvert b_k - q_k \rvert$ of the gaps between the binomial masses $b_k$ and the Poisson masses $q_k$:

| $n$ | largest gap of the characteristic functions | $\sum_k \lvert b_k - q_k \rvert$ |
| --- | --- | --- |
| $10$ | $0.08352$ | $0.10440$ |
| $100$ | $0.00744$ | $0.00914$ |
| $1000$ | $0.00074$ | $0.00090$ |

Both gaps fall like $1/n$. The bound $4 n p_n^2 = 16/n$ of the proof is correct but about twenty times too large. The first column is never larger than the second: $\lvert \sum_k (b_k - q_k) e^{itk} \rvert \le \sum_k \lvert b_k - q_k \rvert$. A grid on $[-\pi, \pi]$ is enough, since both characteristic functions have the period $2\pi$.
:::

::: check chk:chf-clt
1. In the proof of @thm:chf-clt, where is $\sigma^2 > 0$ used?
2. Let the steps be fair signs $\pm 1$. Write $\varphi_n(t)$ for $Z_n = S_n / \sqrt{n}$ and find its limit directly, using $\cos s = 1 - s^2/2 + O(s^4)$.
3. Use the expansion $\log \varphi_n(t) \approx -t^2/2 - t^4/(20n)$ of the opening example to predict $e^{-1/2} - \varphi_{100}(1)$, and compare it with the table.
:::
