---
title: Four ways to say it
---

A light tail can be described in four ways: by the tail itself, by the growth of the moments, by the mean of $\exp(X^2/s^2)$, and by the moment generating function. Each is the best tool for some purpose. The tail goes into a union bound, the moments go into an estimate for the size of a sum, and the moment generating function turns a sum into a product. This section shows that the four say the same, up to constants that we write down.

## The norm

One of the four has to be the definition. We take the third, because it gives a norm.

::: definition def:sgv-psi2 (The sub-Gaussian norm)
Let $X$ be a real random variable. The **sub-Gaussian norm** of $X$ is
$$ \lVert X \rVert_{\psi_2} = \inf\Big\{ s > 0 : \mathbb{E}\exp\Big(\frac{X^2}{s^2}\Big) \le 2 \Big\} , $$
with the value $\infty$ if there is no such $s$. We call $X$ sub-Gaussian if $\lVert X \rVert_{\psi_2} < \infty$.
:::

The index stands for the function $\psi_2(x) = e^{x^2} - 1$, since the condition says $\mathbb{E}\,\psi_2(|X|/s) \le 1$. The number 2 is a convention. Any other number larger than 1 gives a norm that differs by a constant factor.

The infimum is attained when it is positive and finite. Put $K = \lVert X \rVert_{\psi_2}$ and let $s$ decrease to $K$. Then $\exp(X^2/s^2)$ increases to $\exp(X^2/K^2)$, so monotone convergence (@thm:mct-monotone) gives
$$ \mathbb{E}\exp\Big(\frac{X^2}{K^2}\Big) \le 2 . $$ {#eq:sgv-attained}
If $\lVert X \rVert_{\psi_2} = 0$, then Markov's inequality gives $\mathbb{P}(|X| \ge t) \le 2e^{-t^2/s^2}$ for every $s > 0$, so $X = 0$ almost surely.

We use one rule for constants. If a constant is a short number, a theorem of this chapter states it. If not, or if it does not matter, we write $C$ for a large and $c$ for a small universal constant. Such a constant can change from line to line, and it never depends on the law of the variables or on their number. If it depends on something, the text says on what.

## The theorem

::: theorem thm:sgv-equivalence (Four descriptions of a sub-Gaussian tail)
Let $X$ be a random variable. For $K > 0$ consider the statements

1. $\mathbb{P}(|X| \ge t) \le 2e^{-t^2/K^2}$ for all $t \ge 0$;
2. $\lVert X \rVert_{L^p} \le K\sqrt{p}$ for all real $p \ge 1$;
3. $\mathbb{E}\exp(X^2/K^2) \le 2$, that is, $\lVert X \rVert_{\psi_2} \le K$;
4. $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$ for all $\lambda \in \mathbb{R}$.

If one of the first three holds with $K$, then the next one holds with a constant times $K$: (3) gives (1) with $K$, (1) gives (2) with $\sqrt{2}\,K$, and (2) gives (3) with $2\sqrt{e}\,K$. Also, (1) gives (3) with $\sqrt{3}\,K$. If $\mathbb{E}[X] = 0$, then (3) gives (4) with $K$. If (4) holds with $K$, then $\mathbb{E}[X] = 0$, and (1) holds with $2K$ and (3) with $\frac{4}{\sqrt{3}}K$.
:::

The proof goes around the circle (3), (1), (2), (3), and it then connects (4) with (3). Each step is short. The step from (3) to (4) is the one that needs $\mathbb{E}[X] = 0$. There the linear term of the exponential series must vanish, and an inequality that replaces $e^x$ by $x + e^{x^2}$ makes this visible.

::: proof
(3) gives (1). Markov's inequality for $\exp(X^2/K^2)$ gives $\mathbb{P}(|X| \ge t) \le e^{-t^2/K^2}\,\mathbb{E}\exp(X^2/K^2) \le 2e^{-t^2/K^2}$.

(1) gives (2). Integrate the tail, as @exr:sgv-tails-moments asks. The result is $\mathbb{E}|X|^p \le 2\,\Gamma(\frac{p}{2} + 1)\,K^p$, and this is at most $(K\sqrt{p})^p$ for $p \ge 2$ and at most $(K\sqrt{2p})^p$ for $1 \le p < 2$.

(2) gives (3). Let $s = 2\sqrt{e}\,K$. The terms of the exponential series are nonnegative, so the series and the mean can be exchanged (@thm:mct-monotone). With (2) for the exponents $2k$ and with $k! \ge (k/e)^k$,
$$ \mathbb{E}\exp\Big(\frac{X^2}{s^2}\Big) = 1 + \sum_{k \ge 1} \frac{\mathbb{E}[X^{2k}]}{k!\,s^{2k}} \le 1 + \sum_{k \ge 1} \Big(\frac{e}{k}\Big)^k \Big(\frac{2kK^2}{s^2}\Big)^k = 1 + \sum_{k \ge 1} \Big(\frac{2eK^2}{s^2}\Big)^k = 1 + \sum_{k \ge 1} 2^{-k} = 2 . $$

(1) gives (3). Let $s > K$. Since $e^{x^2/s^2} = 1 + \int_0^{|x|} \frac{2u}{s^2}\,e^{u^2/s^2}\,du$, Tonelli's theorem (@thm:fub-tonelli) gives
$$ \mathbb{E}\exp\Big(\frac{X^2}{s^2}\Big) = 1 + \int_0^\infty \frac{2u}{s^2}\,e^{u^2/s^2}\,\mathbb{P}(|X| \ge u)\,du \le 1 + \frac{2}{s^2}\int_0^\infty 2u\,e^{-u^2(1/K^2 - 1/s^2)}\,du = 1 + \frac{2K^2}{s^2 - K^2} . $$
For $s = \sqrt{3}\,K$ the right side is 2.

(3) gives (4) if $\mathbb{E}[X] = 0$. First, $e^x \le x + e^{x^2}$ for all real $x$. For $|x| \le 1$ the exponential series gives $e^x - 1 - x \le x^2 \sum_{k \ge 2} \frac{1}{k!} \le x^2 \le e^{x^2} - 1$. For $x > 1$ we have $e^x \le e^{x^2}$. For $x < -1$ we have $x + e^{x^2} \ge x + 1 + x^2 > 1 > e^x$.

Let $|\lambda| K \le 1$. The function $u \mapsto u^{\lambda^2K^2}$ is concave on $(0, \infty)$, so Jensen's inequality (@prop:lsp-jensen) gives
$$ \mathbb{E}[e^{\lambda X}] \le \lambda\,\mathbb{E}[X] + \mathbb{E}\big[e^{\lambda^2X^2}\big] = \mathbb{E}\Big[\big(e^{X^2/K^2}\big)^{\lambda^2K^2}\Big] \le 2^{\lambda^2K^2} \le e^{K^2\lambda^2} . $$
Let $|\lambda| K > 1$. Then $\lambda X = (\lambda K)(X/K) \le \frac{1}{2}\lambda^2K^2 + \frac{1}{2}X^2/K^2$. By Jensen's inequality again, $\mathbb{E}\exp(\frac{1}{2}X^2/K^2) \le \sqrt{2} \le e^{1/2} \le e^{\lambda^2K^2/2}$. Together, $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$.

(4) gives the mean 0. Since $e^{|X|} \le e^X + e^{-X}$, the variable $X$ is integrable. From $1 + \lambda X \le e^{\lambda X}$ we get $1 + \lambda\,\mathbb{E}[X] \le e^{K^2\lambda^2}$. Subtract 1, divide by $\lambda$, and let $\lambda$ tend to 0 from the right and from the left. This gives $\mathbb{E}[X] \le 0$ and $\mathbb{E}[X] \ge 0$.

(4) gives (1). By Chernoff's bound (@thm:chernoff-bound) $\mathbb{P}(X \ge t) \le e^{K^2\lambda^2 - \lambda t}$ for $\lambda \ge 0$. The best choice $\lambda = t/(2K^2)$ gives $e^{-t^2/(4K^2)}$. The same holds for $-X$, and the two tails together give (1) with $2K$.

(4) gives (3). Let $g$ be a standard Gaussian variable that is independent of $X$. For fixed $x$ we have $\mathbb{E}[e^{axg}] = e^{a^2x^2/2}$. So we can compute $\mathbb{E}[e^{aXg}]$ in two orders with Tonelli's theorem:
$$ \mathbb{E}\big[e^{a^2X^2/2}\big] = \mathbb{E}\big[e^{aXg}\big] \le \mathbb{E}\big[e^{K^2a^2g^2}\big] = (1 - 2K^2a^2)^{-1/2} \qquad (2K^2a^2 < 1) . $$
Here $\mathbb{E}[e^{bg^2}] = \frac{1}{\sqrt{2\pi}}\int e^{-(1 - 2b)x^2/2}\,dx = (1 - 2b)^{-1/2}$ for $b < \frac{1}{2}$. Choose $a^2 = 3/(8K^2)$. Then the right side is $(1/4)^{-1/2} = 2$, and the left side is $\mathbb{E}\exp(X^2/s^2)$ with $s^2 = 2/a^2 = \frac{16}{3}K^2$.
:::

The last step is sharp. For a standard Gaussian variable, (4) holds with $K^2 = \frac{1}{2}$, and the step gives $\lVert g \rVert_{\psi_2} \le \sqrt{8/3}$. The next section shows that this is an equality.

@fig:sgv-tails compares three tails on a logarithmic scale. A sub-Gaussian tail lies below a parabola that opens downward. The exponential tail is a straight line. The tail of a Student variable bends upward, and only finitely many of its moments are finite.

::: figure fig:sgv-tails {fig=p8-sgv-tails width=0.8}
The probability $\mathbb{P}(|X| \ge t)$ on a logarithmic scale for a standard Gaussian variable (lowest curve), for a variable with $|X|$ exponential with mean 1 (the line $e^{-t}$), and for a Student variable with 3 degrees of freedom (upper curve on the right). The dashed curve is $2e^{-3t^2/8}$, the bound (1) for the Gaussian variable with $K = \sqrt{8/3}$.
:::

::: pitfall pit:sgv-mgf-finite (A finite moment generating function is not enough)
Let $X$ have the Poisson law with mean 1. Then $\mathbb{E}[e^{\lambda X}] = \exp(e^\lambda - 1)$ is finite for every $\lambda$. But $X$ is not sub-Gaussian. The probability $\mathbb{P}(X = k) = e^{-1}/k!$ is at least $e^{-1 - k\log k}$, and $e^{k^2/s^2 - k\log k}$ tends to infinity for every $s$. Statement (4) asks for a bound of the form $e^{K^2\lambda^2}$, and here $\log\mathbb{E}[e^{\lambda X}]$ grows like $e^\lambda$.
:::

::: check chk:sgv-psi2
1. Let $\mathbb{P}(|X| \ge t) \le 2e^{-5t^2}$ for all $t \ge 0$. Bound $\lVert X \rVert_{\psi_2}$ and $\mathbb{E}[X^4]$.
2. Statement (4) fails for the variable $X = 1$. Where does the proof of "(3) gives (4)" break?
3. Is a product of a bounded variable and a sub-Gaussian variable sub-Gaussian? Is $g^3$?
:::
