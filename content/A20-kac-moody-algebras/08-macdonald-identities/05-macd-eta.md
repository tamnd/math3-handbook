---
title: Powers of Euler's product
---

Put $e^\alpha = 1$ in the Macdonald identity. The left side becomes a power of $\varphi(q)$, and each character on the right becomes a signed dimension, given by the Weyl dimension formula for every weight.

## The specialization

Keep the notation of @sec:macd-affine. Let $\operatorname{ev} : \mathbb{Z}[\dot\Lambda] \to \mathbb{Z}$ be the ring homomorphism with $\operatorname{ev}(e^\mu) = 1$ for all $\mu$. Applied to each coefficient, it gives a ring homomorphism $\mathbb{Z}[\dot Q][\![q]\!] \to \mathbb{Z}[\![q]\!]$. It maps an infinite product of factors $1 + O(q^n)$ to the product of the images, since modulo $q^{N+1}$ only finitely many factors count. For $\lambda \in \dot\Lambda$ put
$$ d(\lambda) = \prod_{\alpha \in \dot\Delta_+} \frac{(\lambda + \dot\rho \mid \alpha)}{(\dot\rho \mid \alpha)} . $$ {#eq:macd-d}
For dominant $\lambda$ this is $\dim L(\lambda)$, by @thm:wchf-dimension. For other $\lambda$ it may be $0$ or negative.

::: theorem thm:macd-eta (Powers of $\varphi$) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
1. For every $\lambda \in \dot\Lambda$, $\operatorname{ev}(\dot\chi(\lambda)) = d(\lambda)$.
2. Let $\dot{\mathfrak{g}}$ be simple, with the normalized form. Then
$$ \varphi(q)^{\dim \dot{\mathfrak{g}}} = \sum_{\beta \in M} d(h^\vee\beta)\, q^{n(\beta)} . $$ {#eq:macd-eta}
:::

::: proof
*Part 1.* For $\nu \in \dot\Lambda$ and real $t$ let $\psi_{\nu, t}$ be the ring homomorphism of the proof of @thm:wchf-dimension, with $\psi_{\nu, t}(e^\mu) = e^{t(\mu \mid \nu)}$. That proof uses only the denominator identity and the invariance of the form, so it works for the normalized form as well, and @eq:wchf-specialized gives
$$ \psi_{\dot\rho, t}(J(\nu)) = \prod_{\alpha \in \dot\Delta_+} 2\sinh\frac{t(\nu \mid \alpha)}{2} . $$
Apply $\psi_{\dot\rho, t}$ to $J(\dot\rho)\,\dot\chi(\lambda) = J(\lambda + \dot\rho)$. For $t \ne 0$ the factors of $\psi_{\dot\rho, t}(J(\dot\rho))$ are not $0$, since $(\dot\rho \mid \alpha) > 0$. So
$$ \psi_{\dot\rho, t}(\dot\chi(\lambda)) = \prod_{\alpha \in \dot\Delta_+} \frac{\sinh\big(t(\lambda + \dot\rho \mid \alpha)/2\big)}{\sinh\big(t(\dot\rho \mid \alpha)/2\big)} . $$
The left side is a finite sum of terms $c_\mu e^{t(\mu \mid \dot\rho)}$. As $t \to 0$ it tends to $\sum_\mu c_\mu = \operatorname{ev}(\dot\chi(\lambda))$. Each factor on the right tends to $(\lambda + \dot\rho \mid \alpha)/(\dot\rho \mid \alpha)$. The argument does not use the sign of $\lambda + \dot\rho$, so it holds for every $\lambda$, also in case 1 of @lem:macd-chi, where both sides are $0$.

*Part 2.* Apply $\operatorname{ev}$ to @eq:macd-identity. On the left each factor $1 - q^ne^\alpha$ becomes $1 - q^n$, so the left side becomes $\varphi(q)^{\ell + |\dot\Delta|}$, and $\ell + |\dot\Delta| = \dim \dot{\mathfrak{g}}$. On the right, part 1 gives $\operatorname{ev}(\dot\chi(h^\vee\beta)) = d(h^\vee\beta)$.
:::

The proof does not use @thm:wchf-dimension itself, only one homomorphism from the proof of its part 1, $\psi_{\nu, t}$ with $\nu = \dot\rho$, and the formula for $\psi(J(\nu))$. In case 2 of @lem:macd-chi, part 1 reads $d(\lambda) = \varepsilon(\dot w) \dim L(\mu)$. So the terms of @eq:macd-eta are signed dimensions of irreducible modules. For $\mathfrak{sl}_2$ we get $d(2k\alpha) = 4k + 1$ and $n(k\alpha) = 2k^2 + k$. This gives $\varphi^3 = \sum_k (4k + 1) q^{2k^2 + k}$, which is @eq:macd-cube with $j = 2k$ for $k \ge 0$ and $j = -2k - 1$ for $k < 0$.

## The eighth power

Take $\dot{\mathfrak{g}} = \mathfrak{sl}_3$, so $\ell = 2$, $h^\vee = 3$, $\dim \dot{\mathfrak{g}} = 8$ and $M = \dot Q$ (@lem:macd-lattice). All roots have $|\alpha|^2 = 2$, so $(\dot\rho \mid \alpha_i) = 1$. For $\beta = a\alpha_1 + b\alpha_2$ let
$$ x = (\dot\rho + 3\beta \mid \alpha_1) = 1 + 3(2a - b), \qquad y = (\dot\rho + 3\beta \mid \alpha_2) = 1 + 3(2b - a) . $$
The positive roots are $\alpha_1$, $\alpha_2$ and $\alpha_1 + \alpha_2$, and $(\dot\rho \mid \alpha_1 + \alpha_2) = 2$. So
$$ d(3\beta) = \frac{xy(x + y)}{2}, \qquad n(\beta) = \frac{x^2 + xy + y^2 - 3}{9} , $$
where $n(\beta)$ comes from @eq:macd-exponent and $|\mu|^2 = \frac23(x^2 + xy + y^2)$ for $(\mu \mid \alpha_1) = x$, $(\mu \mid \alpha_2) = y$. The pairs that occur are the pairs of integers with $x \equiv y \equiv 1 \pmod 3$ and $x \equiv y \pmod 9$, since $a = (2s + t)/3$ and $b = (s + 2t)/3$ for $x = 1 + 3s$, $y = 1 + 3t$. The table lists all $\beta$ with $n(\beta) \le 9$.

| $n(\beta)$ | $(a, b)$ | $(x, y)$ | $d(3\beta)$ |
| --- | --- | --- | --- |
| $0$ | $(0, 0)$ | $(1, 1)$ | $1$ |
| $1$ | $(-1, -1)$ | $(-2, -2)$ | $-8$ |
| $2$ | $(-1, 0)$, $(0, -1)$ | $(-5, 4)$, $(4, -5)$ | $10$ each |
| $4$ | $(0, 1)$, $(1, 0)$ | $(-2, 7)$, $(7, -2)$ | $-35$ each |
| $5$ | $(1, 1)$ | $(4, 4)$ | $64$ |
| $6$ | $(-2, -1)$, $(-1, -2)$ | $(-8, 1)$, $(1, -8)$ | $28$ each |
| $8$ | $(-2, -2)$ | $(-5, -5)$ | $-125$ |
| $9$ | $(-1, 1)$, $(1, -1)$ | $(-8, 10)$, $(10, -8)$ | $-80$ each |

Adding the terms gives
$$ \varphi(q)^8 = 1 - 8q + 20q^2 - 70q^4 + 64q^5 + 56q^6 - 125q^8 - 160q^9 + \cdots . $$ {#eq:macd-phi8}
No $\beta$ has $n(\beta) \equiv 3 \pmod 4$. Indeed, $x^2 + xy + y^2 = 9n(\beta) + 3$. If one of $x, y$ is odd, then $x^2 + xy + y^2$ is odd. So if it is even, then $x$ and $y$ are both even, and it is divisible by $4$. For $n \equiv 3 \pmod 4$ the number $9n + 3$ is $\equiv 2 \pmod 4$, so it is not of this form. So the coefficient of $q^{4k+3}$ in $\varphi^8$ is $0$ for every $k \ge 0$, with no cancellation at all. @fig:macd-a2 shows the points $\dot\rho + 3\beta$.

::: figure fig:macd-a2 {fig=a20-macd-a2 width=0.75}
The points $\dot\rho + 3\beta$ for the twelve $\beta$ with $n(\beta) \le 9$ in the plane of $\mathfrak{sl}_3$, each marked with $d(3\beta)$. The three lines are the walls of $\dot W$. Filled points have $d > 0$ and lie in the chambers of the rotations; hollow points have $d < 0$ and lie in the chambers of the reflections. No point lies on a wall.
:::

The term of $n(\beta) = 1$ is $\beta = -\theta$. Here $\lambda + \dot\rho$ has $(x, y) = (-2, -2)$, the longest element $\dot w_0$ of sign $-1$ maps it to $(2, 2)$, and $\mu = \theta$. So $\dot\chi(-3\theta) = -\operatorname{ch} L(\theta)$, minus the character of the adjoint module. On the left of @eq:macd-identity the coefficient of $q$ is $-\ell - \sum_{\alpha \in \dot\Delta} e^\alpha$, which is the same. The test `TestMacdonald` checks this for $\mathfrak{sl}_3$. It also checks that the coefficient of $q^3$ is $0$ as a Laurent polynomial, and that the coefficient of $q^2$ has $\operatorname{ev} = 20$. The function `Terms` lists the $\beta$ with $n(\beta) \le N$ and their $d(h^\vee\beta)$, and `EtaSum` adds them up. The test `TestSL3Terms` compares the table for $n(\beta) \le 9$. The test `TestEta` checks @eq:macd-eta up to $q^{20}$ for every simple type of rank at most $4$.

::: check chk:macd-eta
1. Find the two $\beta$ with $n(\beta) = 10$, and check that the coefficient of $q^{10}$ in $\varphi^8$ is $308$.
2. Which $\dot w$ and which $\mu$ belong to $\beta = (-1, 0)$?
:::
