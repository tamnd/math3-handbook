---
title: Conditioning
---

Compute $f(x) = x - 1$ at $x = 1.000001$. The stored input has an absolute error near $10^{-16}$, the subtraction is exact by @lem:flp-sterbenz, and the result $10^{-6}$ keeps this error, a relative error near $10^{-10}$. No method can do better: the exact $f$ of the stored input already has this error. This section measures how a problem magnifies changes of its data.

## The relative condition number

::: definition def:flp-condition-number (Relative condition number)
Let $f$ be a real function defined near $x \ne 0$ with $f(x) \ne 0$. The **relative condition number** of $f$ at $x$ is
$$ \kappa_f(x) = \lim_{\varepsilon \to 0} \ \sup_{0 < \lvert \Delta x \rvert \le \varepsilon \lvert x \rvert} \frac{\lvert f(x + \Delta x) - f(x) \rvert / \lvert f(x) \rvert}{\lvert \Delta x \rvert / \lvert x \rvert} . $$ {#eq:flp-kappa}
For a problem with data $x \in \mathbb{R}^n$ and result $f(x) \in \mathbb{R}^m$ the same formula with norms in place of absolute values defines $\kappa_f(x)$.
:::

::: lean def:flp-condition-number
:::

It is the largest factor by which a small relative change of the data can grow in the result. A problem is well conditioned at $x$ if $\kappa_f(x)$ is small and ill conditioned if it is large, relative to the precision: with $\kappa = 10^{8}$ double precision leaves about 8 correct digits, and single precision none.

::: proposition prop:flp-kappa-derivative (The condition number of a differentiable function)
If $f$ is differentiable at $x \ne 0$ and $f(x) \ne 0$, then
$$ \kappa_f(x) = \Bigl\lvert \frac{x f'(x)}{f(x)} \Bigr\rvert . $$ {#eq:flp-kappa-derivative}
:::

::: proof
Write $f(x + \Delta x) - f(x) = f'(x) \Delta x + r(\Delta x) \Delta x$ with $r(\Delta x) \to 0$ as $\Delta x \to 0$. Then the quotient in @eq:flp-kappa is
$$ \frac{\lvert f'(x) + r(\Delta x) \rvert \, \lvert \Delta x \rvert / \lvert f(x) \rvert}{\lvert \Delta x \rvert / \lvert x \rvert} = \Bigl\lvert \frac{x}{f(x)} \Bigr\rvert \, \lvert f'(x) + r(\Delta x) \rvert . $$
As $\varepsilon \to 0$ the supremum over $0 < \lvert \Delta x \rvert \le \varepsilon \lvert x \rvert$ tends to $\lvert x f'(x)/f(x) \rvert$.
:::

::: lean prop:flp-kappa-derivative
:::

::: example ex:flp-kappa-examples (Condition numbers of simple functions)
- For $f(x) = x - 1$, $\kappa_f(x) = \lvert x/(x - 1) \rvert$, which is $10^{6}$ at $x = 1.000001$, as in the opening example.
- For $f(x) = \sqrt{x}$, $\kappa_f(x) = 1/2$ for every $x > 0$: a square root halves relative errors.
- For $f(x) = e^{x}$, $\kappa_f(x) = \lvert x \rvert$, so $e^{700}$ has $\kappa = 700$.
- For $b \mapsto A^{-1} b$, the [[condition-number|condition number]] $\kappa(A) = \lVert A \rVert \lVert A^{-1} \rVert$ of A1 (@def:condition-number) bounds the factor in @eq:flp-kappa for every $b$ at once (@thm:man-perturbation).
:::

A non-example: $f(x) = (1 - \cos x)/x^2$ of @sec:flp-cancellation has $f'(x) \approx -x/12$, so $\kappa_f(x) \approx x^2/6$, which is tiny. The wrong values of @fig:flp-cancellation came from a bad formula, not from the problem.

## The roots of a polynomial

Let $r$ be a simple root of $p(x) = \sum_{k = 0}^{n} a_k x^k$. For small $\Delta a_k$ the polynomial $p(x) + \Delta a_k x^k$ has a root $r + \Delta r$ near $r$ (@exr:flp-root-condition), and $0 \approx p'(r) \Delta r + \Delta a_k r^k$, so
$$ \Delta r \approx - \frac{\Delta a_k \, r^{k}}{p'(r)} , \qquad \kappa = \Bigl\lvert \frac{a_k r^{k - 1}}{p'(r)} \Bigr\rvert , $$ {#eq:flp-root-shift}
where $\kappa$ is the relative condition number of the root as a function of $a_k$. Near a double root $p'(r) \approx 0$, and a change $\Delta a_k$ moves the root by about $\sqrt{\lvert \Delta a_k \rvert}$. So no formula helps when $b^2 \approx 4ac$.

J. Wilkinson found in the 1950s that roots far from each other can be ill conditioned too [@wilkinson1959]. His polynomial is
$$ w(x) = (x - 1)(x - 2) \cdots (x - 20) = x^{20} - 210 x^{19} + 20615 x^{18} - \dots + 20! , $$ {#eq:flp-wilkinson}
with the well separated roots $1, 2, \dots, 20$. Change the coefficient $-210$ by $-2^{-23}$, a relative change of $5.7 \cdot 10^{-10}$. By @eq:flp-root-shift the root $r$ moves by about $2^{-23} r^{19}/w'(r)$. For $r = 5$ this is $-7.2 \cdot 10^{-8}$. For $r = 16$ it is $287$, with $\kappa = 3.2 \cdot 10^{10}$, far outside the range of a first order estimate: the roots leave the real line, as @fig:flp-wilkinson shows.

::: figure fig:flp-wilkinson {fig=c1-flp-wilkinson width=0.95}
The roots of Wilkinson's polynomial $w(x) = (x - 1) \cdots (x - 20)$ after the coefficient $-210$ of $x^{19}$ is changed by $-2^{-23}$, in the complex plane. The hollow points are the roots $1, \dots, 20$ of $w$. Ten roots stay real, from $1$ to $8.917$ and $20.847$. The other ten form five complex pairs; the pair $16.73 \pm 2.81 i$ moved furthest from the real line. The roots were found with 80 decimal digits.
:::

Five coefficients of $w$ are not in double precision, and rounding them moves the root 14 to $14.00055$. So no program that stores these coefficients can find all the roots to more than four digits: the coefficients are a bad way to describe the roots. Chapter 2 returns to the condition of a root.

::: pitfall pit:flp-blame-algorithm
Do not blame the algorithm for an ill conditioned problem. If $\kappa_f(x) = 10^{12}$, the rounding of the data gives an error near $10^{-4}$, whatever the method. Compute the condition number first, then judge the method.
:::

::: check chk:flp-conditioning
1. Find $\kappa_f(x)$ for $f(x) = 1/x$ and for $f(x) = \sin x$ at $x = \pi$ in double precision, where $\operatorname{fl}(\pi) \ne \pi$.
2. For which $x$ is $f(x) = x - 1$ ill conditioned?
3. Use @eq:flp-root-shift to estimate the change of the root $20$ of $w$ under the change of $a_{19}$ above.
:::
