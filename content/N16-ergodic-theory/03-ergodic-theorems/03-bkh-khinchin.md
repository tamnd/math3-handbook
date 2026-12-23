---
title: Large returns
---

Chapter 2 shows that a set $A$ of positive measure meets $T^{-n}A$ in positive measure for many $n$ (@thm:prc-difference). How large can we expect $\mu(A \cap T^{-n}A)$ to be? If $A$ and $T^{-n}A$ were independent, the measure would be $\mu(A)^2$. Khinchin's theorem says that this value is reached, up to $\varepsilon$, and with bounded gaps.

::: theorem thm:bkh-khinchin (Khinchin's recurrence theorem)
Let $(X, \mathcal{B}, \mu, T)$ be a system, $A \in \mathcal{B}$ and $\varepsilon > 0$. The set of the $n \ge 1$ with
$$ \mu(A \cap T^{-n}A) > \mu(A)^2 - \varepsilon $$ {#eq:bkh-khinchin}
is syndetic.
:::

::: proof
Let $f = 1_A$ and $U = U_T$. Then $\langle U^n f, f \rangle = \int 1_A(T^n x) \, 1_A(x) \, d\mu = \mu(A \cap T^{-n}A)$. For $M, N \ge 1$ put $B_{M,N} = \frac1N \sum_{n=M}^{M+N-1} U^n f$. By @eq:bkh-uniform and the inequality of Cauchy and Schwarz,
$$ \Big\lvert \frac1N \sum_{n=M}^{M+N-1} \mu(A \cap T^{-n}A) - \langle Pf, f \rangle \Big\rvert = \lvert \langle B_{M,N} - Pf, f \rangle \rvert \le \lVert A_N f - Pf \rVert_2 . $$
By @thm:bkh-von-neumann we can fix $N$ such that the right side is less than $\varepsilon$. The same $N$ serves for all $M$.

The number $\langle Pf, f \rangle$ is $\lVert Pf \rVert_2^2$. The constant function $1$ is invariant, so $\langle Pf, 1 \rangle = \langle f, P1 \rangle = \langle f, 1 \rangle = \mu(A)$. By the inequality of Cauchy and Schwarz $\mu(A)^2 = \langle Pf, 1 \rangle^2 \le \lVert Pf \rVert_2^2$.

So for each $M \ge 1$ the mean of the numbers $\mu(A \cap T^{-n}A)$ with $M \le n < M + N$ is greater than $\mu(A)^2 - \varepsilon$. At least one of them is, so each block of $N$ consecutive positive integers contains an $n$ with @eq:bkh-khinchin.
:::

We cannot leave out $\varepsilon$ and keep the strict sign. In the Bernoulli shift of $(\frac12, \frac12)$ let $A = [1]$. Then $A$ and $\sigma^{-n}A$ are independent, and $\mu(A \cap \sigma^{-n}A) = \mu(A)^2$ for each $n \ge 1$.

::: example ex:bkh-golden (The golden rotation)
Let $\alpha = \frac{\sqrt5 - 1}{2}$ and $A = [0, 0.3)$ on the circle. Write $\lVert t \rVert_{\mathbb{Z}}$ for the distance of $t$ to the nearest integer. The arc $R_\alpha^{-n}A$ is $A$ moved by $\lVert n\alpha \rVert_{\mathbb{Z}}$ to one side, so
$$ m(A \cap R_\alpha^{-n}A) = \max \big( 0, \ 0.3 - \lVert n\alpha \rVert_{\mathbb{Z}} \big) . $$
For $\varepsilon = 0.01$ the condition @eq:bkh-khinchin is $\lVert n\alpha \rVert_{\mathbb{Z}} < 0.22$. It holds for $n = 3, 5, 8, 10, 11, 13, 16, 18, 21, 23, 24, \dots$. The multiples of $\alpha$ fill the circle evenly, so the share of these $n$ is $0.44$. Up to $n = 10^6$ the largest gap is $3$. @fig:bkh-khinchin shows that many other returns are empty, and that the mean value is $\mu(A)^2 = 0.09$.
:::

::: figure fig:bkh-khinchin {fig=n16-bkh-khinchin width=0.95}
The measure of $A \cap R_\alpha^{-n}A$ for the golden rotation, $A = [0, 0.3)$ and $1 \le n \le 60$. The bars above $0.08$ are colored. The line is at $\mu(A)^2 = 0.09$.
:::

The proof shows more: the mean of $\mu(A \cap T^{-n}A)$ tends to $\lVert \mathbb{E}[1_A \mid \mathcal{I}] \rVert_2^2$. In an ergodic system this number is $\mu(A)^2$. If $T$ is the identity, it is $\mu(A)$. Chapter 11 asks the same question for three and more sets $A, T^{-n}A, T^{-2n}A, \dots$, and there the mean ergodic theorem is only the first step.

::: check chk:bkh-khinchin
1. Let $T$ exchange the two halves of $[0, 1)$ by $x \mapsto x + \frac12 \bmod 1$, and let $A = [0, \frac12)$. For which $n$ does @eq:bkh-khinchin hold with $\varepsilon = \frac18$? What is the mean of $\mu(A \cap T^{-n}A)$?
2. Why is it not enough for the proof that $A_N f \to Pf$?
:::
