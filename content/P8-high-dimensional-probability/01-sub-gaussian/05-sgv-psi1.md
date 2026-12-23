---
title: The square of a Gaussian
---

Many quantities of this book are sums of squares, and the length of a Gaussian vector is the first of them. The square of a standard Gaussian variable $g$ is not sub-Gaussian. Its tail is $\mathbb{P}(g^2 \ge t) = \mathbb{P}(|g| \ge \sqrt{t})$, which falls like $e^{-t/2}$. Its moment generating function $(1 - 2\lambda)^{-1/2}$ is infinite for $\lambda \ge \frac{1}{2}$. So statement (4) of @thm:sgv-equivalence cannot hold for all $\lambda$. What can hold for small $\lambda$?

## The second norm

::: definition def:sgv-psi1 (The sub-exponential norm)
Let $X$ be a real random variable. The **sub-exponential norm** of $X$ is
$$ \lVert X \rVert_{\psi_1} = \inf\Big\{ s > 0 : \mathbb{E}\exp\Big(\frac{|X|}{s}\Big) \le 2 \Big\} , $$
with the value $\infty$ if there is no such $s$. We call $X$ sub-exponential if $\lVert X \rVert_{\psi_1} < \infty$.
:::

As before, the infimum is attained when it is positive and finite. The proof of @prop:sgv-norm works again with $e^x$ in the place of $e^{x^2}$. So $\lVert \cdot \rVert_{\psi_1}$ is a norm, $\lVert X - \mathbb{E}[X] \rVert_{\psi_1} \le 2\lVert X \rVert_{\psi_1}$, and $|X| \le M$ gives $\lVert X \rVert_{\psi_1} \le M/\log 2$.

::: example ex:sgv-exponential (The exponential law)
Let $X$ have the exponential law with mean 1. For $s > 1$ we get $\mathbb{E}[e^{X/s}] = \int_0^\infty e^{-x(1 - 1/s)}\,dx = \frac{s}{s - 1}$, and this is 2 for $s = 2$. So $\lVert X \rVert_{\psi_1} = 2$. The moments are $\mathbb{E}[X^p] = \Gamma(p + 1)$, so $\lVert X \rVert_{L^p}$ grows like $p/e$, and no longer like $\sqrt{p}$.
:::

::: proposition prop:sgv-psi1 (Four descriptions of a sub-exponential tail)
Let $X$ be a random variable. For $K > 0$ consider the statements

1. $\mathbb{P}(|X| \ge t) \le 2e^{-t/K}$ for all $t \ge 0$;
2. $\lVert X \rVert_{L^p} \le Kp$ for all real $p \ge 1$;
3. $\mathbb{E}\exp(|X|/K) \le 2$, that is, $\lVert X \rVert_{\psi_1} \le K$;
4. $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$ for all $\lambda$ with $|\lambda| \le \frac{1}{K}$.

Here (3) gives (1) with $K$, (1) gives (2) with $2K$, (2) gives (3) with $2eK$, and (1) gives (3) with $3K$. If $\mathbb{E}[X] = 0$, then (3) gives (4) with $K$. If (4) holds with $K$, then $\mathbb{E}[X] = 0$ and (1) holds with $\frac{5}{2}K$.
:::

The steps between (1), (2) and (3) are those of @thm:sgv-equivalence with $t$ in the place of $t^2$, and @exr:sgv-psi1-proof asks for them. The step from (3) to (4) has a different proof. We give it here, because Bernstein's inequality rests on it.

::: proof
(3) gives (4) if $\mathbb{E}[X] = 0$. Let $u = |X|/K$ and $\tau = |\lambda|K \le 1$. In the exponential series the powers $\tau^k$ with $k \ge 2$ are at most $\tau^2$, so
$$ e^{\lambda X} - 1 - \lambda X \le \sum_{k \ge 2} \frac{\tau^ku^k}{k!} \le \tau^2 \sum_{k \ge 2} \frac{u^k}{k!} \le \tau^2(e^u - 1) . $$
Take the mean. The term $\lambda X$ has the mean 0, and $\mathbb{E}[e^u - 1] \le 1$ by (3). So $\mathbb{E}[e^{\lambda X}] \le 1 + \tau^2 \le e^{\tau^2} = e^{K^2\lambda^2}$.

The other steps are in the solution of @exr:sgv-psi1-proof.
:::

So a sub-exponential variable has the same bound $e^{K^2\lambda^2}$ as a sub-Gaussian one, but only on the interval $|\lambda| \le \frac{1}{K}$. This one difference produces the two regimes of the sum of waiting times in @sec:sgv-opening.

## Squares and products

::: lemma lem:sgv-product (Squares and products)
Let $X$ and $Y$ be random variables on one probability space. Then
$$ \lVert X^2 \rVert_{\psi_1} = \lVert X \rVert_{\psi_2}^2 , \qquad \lVert XY \rVert_{\psi_1} \le \lVert X \rVert_{\psi_2}\,\lVert Y \rVert_{\psi_2} , $$
if both norms on the right are finite.
:::

::: proof
The first claim is the definition: $\mathbb{E}\exp(X^2/s^2) \le 2$ says that $s$ is admissible for $\lVert X \rVert_{\psi_2}$, and also that $s^2$ is admissible for $\lVert X^2 \rVert_{\psi_1}$. For the second claim let $a$ and $b$ be the norms of $X$ and $Y$. If one of them is 0, then $XY = 0$ almost surely. Otherwise $\frac{|XY|}{ab} \le \frac{X^2}{2a^2} + \frac{Y^2}{2b^2}$, and the Cauchy-Schwarz inequality gives
$$ \mathbb{E}\exp\Big(\frac{|XY|}{ab}\Big) \le \mathbb{E}\Big[e^{X^2/(2a^2)}\,e^{Y^2/(2b^2)}\Big] \le \Big(\mathbb{E}\,e^{X^2/a^2}\Big)^{1/2}\Big(\mathbb{E}\,e^{Y^2/b^2}\Big)^{1/2} \le \sqrt{2}\,\sqrt{2} = 2 . $$
:::

The lemma needs no independence. For example, $\lVert g^2 \rVert_{\psi_1} = \frac{8}{3}$, and $\lVert g^2 - 1 \rVert_{\psi_1} \le \frac{16}{3}$ by centring. Also $\lVert \varepsilon g \rVert_{\psi_1} \le \sqrt{8/3}/\sqrt{\log 2}$ for a random sign $\varepsilon$. The product $\varepsilon g$ is a Gaussian variable, so it is even sub-Gaussian. The lemma only gives an upper bound.

Every sub-Gaussian variable is sub-exponential, since $\lVert X \rVert_{\psi_1} = \lVert X \cdot 1 \rVert_{\psi_1} \le \lVert X \rVert_{\psi_2}/\sqrt{\log 2}$. The converse is false for the exponential law. Variables such as $g^3$ are not even sub-exponential, and this chapter has no exponential bound for them.

::: check chk:sgv-psi1
1. Let $X$ have the exponential law with mean $\mu$. Find $\lVert X \rVert_{\psi_1}$ and $\lVert \sqrt{X} \rVert_{\psi_2}$.
2. Where does the proof of "(3) gives (4)" use $|\lambda| \le \frac{1}{K}$?
3. Let $g$ and $h$ be independent standard Gaussian variables. Bound $\lVert gh \rVert_{\psi_1}$ and $\mathbb{P}(|gh| \ge t)$.
:::
