---
title: Poisson's formula for the theta function
---

The sum $\theta(t) = \sum_{n \in \mathbb{Z}} e^{-\pi n^2 t}$ is easy for large $t$. At $t = 4$ three terms give $\theta(4) = 1 + 2e^{-4\pi} + \cdots = 1.0000070$. At $t = \frac14$ we need more terms:
$$ \theta\big( \tfrac14 \big) \approx 1 + 2 (0.455938 + 0.043214 + 0.000851 + 0.000003) = 2.000012 . $$
Why is this so near to $2$? The two numbers are $1.0000070$ and $2.0000139$ to seven places. The second is two times the first. N5 used this relation, $\theta(\frac1t) = \sqrt t \, \theta(t)$, in its proof of the functional equation (@prop:gz-theta), and left its proof to Fourier analysis. This section gives the proof. It needs one general formula, due to Poisson, and Chapter 4 uses that formula again.

## A sum of shifts

Let $f$ be a function on $\mathbb{R}$ that is small far from $0$. Add all its shifts by integers:
$$ F(x) = \sum_{n \in \mathbb{Z}} f(n + x) . $$
This sum has the period $1$, since $x + 1$ gives the same terms in another order. A function of period $1$ can be written with the waves $e(nx)$. Which numbers stand before the waves? @fig:anzf-poisson shows an example with $f(x) = e^{-4\pi x^2}$. Three terms already give the sum to within $0.001$.

::: figure fig:anzf-poisson {fig=t3-anzf-poisson width=0.95}
Left: the shifts $f(n + x)$ of $f(x) = e^{-4\pi x^2}$ (thin) and their sum $F(x)$ (thick). Right: $F(x)$ (thick) with the Fourier sum of $1$ term (dotted), $2$ terms (dashed) and $3$ terms (thin). The largest gaps are $0.5000$, $0.0441$ and $0.0009$.
:::

For an integrable function $f$ write $\hat f(\xi) = \int_{-\infty}^{\infty} f(x) \, e(-\xi x) \, dx$. For a continuous function $G$ of period $1$ the numbers
$$ c_k = \int_0^1 G(x) \, e(-kx) \, dx \qquad (k \in \mathbb{Z}) $$
are its Fourier coefficients. The first step is that a small set of coefficients determines $G$.

::: lemma lem:anzf-fourier-sum (A function with summable coefficients)
Let $G$ be continuous on $\mathbb{R}$ with period $1$, and let its Fourier coefficients satisfy $\sum_k |c_k| < \infty$. Then $G(x) = \sum_{k \in \mathbb{Z}} c_k \, e(kx)$ for every real $x$.
:::

::: proof
By the M-test @prop:nsp-m-test the series converges uniformly, and its sum is continuous with period $1$. By @prop:nsp-integral-limit we may integrate it term by term against $e(-kx)$, so its Fourier coefficients are the $c_k$. Let $H$ be $G$ minus this sum. Then all Fourier coefficients of $H$ are $0$, and $\int_0^1 H \overline{P} = 0$ for each finite sum $P(x) = \sum a_k e(kx)$.

Let $\varepsilon > 0$. By @cor:sw-trigonometric, with $\theta = 2\pi x$, there is such a $P$ with $|H - P| < \varepsilon$ everywhere. So
$$ \int_0^1 |H|^2 = \int_0^1 H \big( \overline{H} - \overline{P} \big) \le \varepsilon \max |H| . $$
This holds for each $\varepsilon$, so $\int_0^1 |H|^2 = 0$. Since $H$ is continuous, $H = 0$.
:::

## The formula

::: theorem thm:anzf-poisson (Poisson's formula)
Let $f \colon \mathbb{R} \to \mathbb{C}$ be of class $C^2$, and let $C$ be a constant such that $|f(x)|$, $|f'(x)|$ and $|f''(x)|$ are at most $\frac{C}{1 + x^2}$ for all $x$. Then for every real $x$
$$ \sum_{n \in \mathbb{Z}} f(n + x) = \sum_{n \in \mathbb{Z}} \hat f(n) \, e(nx) , $$ {#eq:anzf-poisson}
and both series converge absolutely. In particular $\sum_n f(n) = \sum_n \hat f(n)$.
:::

::: proof
The plan has three steps: $F$ is of class $C^2$, its Fourier coefficients are the numbers $\hat f(k)$, and they are small enough for the lemma.

*Step 1.* Let $A \ge 1$ and $|x| \le A$. For $|n| \ge 2A$ we have $|n + x| \ge \frac{|n|}{2}$, so $f(n + x)$, $f'(n + x)$ and $f''(n + x)$ are at most $\frac{4C}{4 + n^2}$. By the M-test the three series $\sum f(n + x)$, $\sum f'(n + x)$ and $\sum f''(n + x)$ converge absolutely and uniformly on $[-A, A]$. The partial sums of the first series form a Cauchy sequence in $C^1[-A, A]$. By @prop:nsp-derivative-limit the sum $F$ is of class $C^1$, with $F'(x) = \sum f'(n + x)$. The same argument for $F'$ shows that $F$ is of class $C^2$, with $F''(x) = \sum f''(n + x)$. Here $A$ is arbitrary, and $F$ has the period $1$.

*Step 2.* The series of $F$ converges uniformly on $[0, 1]$, so by @prop:nsp-integral-limit
$$ \int_0^1 F(x) \, e(-kx) \, dx = \sum_{n \in \mathbb{Z}} \int_0^1 f(n + x) \, e(-kx) \, dx = \sum_{n \in \mathbb{Z}} \int_n^{n + 1} f(u) \, e(-ku) \, du = \hat f(k) . $$
In the middle we put $u = n + x$ and used $e(-k(u - n)) = e(-ku)$.

*Step 3.* Let $k \neq 0$. Integrate by parts two times over $[0, 1]$. The boundary terms cancel, because $F$, $F'$ and $e(-kx)$ have the period $1$. So
$$ \hat f(k) = \frac{1}{(2\pi i k)^2} \int_0^1 F''(x) \, e(-kx) \, dx , \qquad |\hat f(k)| \le \frac{\max |F''|}{4\pi^2 k^2} . $$
So $\sum_k |\hat f(k)| < \infty$, and @lem:anzf-fourier-sum gives the formula.
:::

::: example ex:anzf-poisson-coth (A slow sum made fast)
Take $f(x) = \frac{1}{1 + x^2}$. Here $|f'(x)| = \frac{2|x|}{(1 + x^2)^2} \le \frac{1}{1 + x^2}$, and $|f''(x)| = \frac{|6x^2 - 2|}{(1 + x^2)^3} \le \frac{6}{1 + x^2}$, so the theorem applies. N5, Section 6.5 finds $\int_{-\infty}^\infty \frac{e^{iax}}{1 + x^2} \, dx = \pi e^{-|a|}$. So $\hat f(n) = \pi e^{-2\pi|n|}$, and
$$ \sum_{n \in \mathbb{Z}} \frac{1}{1 + n^2} = \pi \sum_{n \in \mathbb{Z}} e^{-2\pi|n|} = \pi \, \frac{1 + e^{-2\pi}}{1 - e^{-2\pi}} = 3.1533480\ldots $$
On the left, the terms with $|n| > 1000$ still add $0.002$. On the right, the terms with $|n| \le 2$ give all the printed digits.
:::

## The theta function

::: corollary cor:anzf-theta-shift (Theta with a shift)
For every $t > 0$ and every real $a$,
$$ \sum_{n \in \mathbb{Z}} e^{-\pi (n + a)^2 t} = \frac{1}{\sqrt t} \sum_{n \in \mathbb{Z}} e^{-\pi n^2/t} \, e(na) , $$ {#eq:anzf-theta-shift}
$$ \sum_{n \in \mathbb{Z}} (n + a) \, e^{-\pi (n + a)^2 t} = \frac{-i}{t \sqrt t} \sum_{n \in \mathbb{Z}} n \, e^{-\pi n^2/t} \, e(na) . $$ {#eq:anzf-theta-shift-odd}
For $a = 0$ the first formula is $\theta(\frac1t) = \sqrt t \, \theta(t)$.
:::

::: proof
Let $f(x) = e^{-\pi t x^2}$. The function and its first two derivatives are a polynomial times $e^{-\pi t x^2}$, so the theorem applies. Put $u = \sqrt{\pi t} \, x$ and use @prop:res-gaussian-fourier at $\frac{2\pi\xi}{\sqrt{\pi t}}$:
$$ \hat f(\xi) = \frac{1}{\sqrt{\pi t}} \int_{-\infty}^\infty e^{-u^2} e^{-2\pi i \xi u/\sqrt{\pi t}} \, du = \frac{1}{\sqrt{\pi t}} \cdot \sqrt\pi \, e^{-\pi \xi^2/t} = \frac{1}{\sqrt t} \, e^{-\pi \xi^2/t} . $$
This is the first formula, with $x = a$. By Step 1 of the proof above, the left side of @eq:anzf-theta-shift can be differentiated in $a$ term by term. On the right side the terms and their derivatives are at most a constant times $(1 + |n|) \, e^{-\pi n^2/t}$, so this side can be differentiated too. The derivatives are
$$ -2\pi t \sum_{n \in \mathbb{Z}} (n + a) \, e^{-\pi (n + a)^2 t} = \frac{2\pi i}{\sqrt t} \sum_{n \in \mathbb{Z}} n \, e^{-\pi n^2/t} \, e(na) . $$
Division by $-2\pi t$ gives the second formula.
:::

::: example ex:anzf-theta-small (Theta near 0)
At $t = 0.01$ the terms of $\theta(t)$ with $|n| \le 26$ still leave an error above $10^{-10}$. By the corollary, $\theta(0.01) = 10 \, (1 + 2e^{-100\pi} + \cdots)$. The second term is $20 e^{-100\pi} < 10^{-135}$. So $\theta(0.01)$ is $10$ with an error below $10^{-134}$, and no computer that adds the first series in ordinary arithmetic can see the difference.
:::

The two sides of the formula are in balance at $t = 1$, where $\theta(1) = 1.0864348\ldots$ The larger one of $t$ and $\frac1t$ is at least $1$, so one side of the formula always converges fast.

::: pitfall pit:anzf-poisson-hypotheses (The formula needs smooth functions)
The formula can fail or lose its meaning if $f$ jumps. Take $f(x) = 1$ for $0 \le x < 1$ and $f(x) = 0$ elsewhere. The left side of @eq:anzf-poisson is $1$ for all $x$, and $\hat f(0) = 1$, $\hat f(n) = 0$ for $n \neq 0$, so the formula holds. Now change $f(0)$ to $5$. The integrals $\hat f(n)$ do not change, but the left side at $x = 0$ is now $5$. No integral can see one value of a function that is not continuous.
:::

::: check chk:anzf-poisson
1. Use the corollary to find $\theta(\frac19)$ to four decimal places.
2. Let $f$ satisfy the hypotheses of the theorem and let $c > 0$. What does the formula say for $\sum_n f(cn)$?
3. What is the left side of @eq:anzf-theta-shift-odd for $a = 0$, and why is the right side the same number?
:::
