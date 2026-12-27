---
title: Which function is largest at a point?
---

Let $\Omega \subseteq \mathbb{C}^n$ be open and $a \in \Omega$. We ask for the number
$$ m_\Omega(a) = \sup \Bigl\{ \lvert f(a) \rvert^2 : f \in \mathcal{O}(\Omega) , \ \int_\Omega \lvert f \rvert^2 \, d\lambda \le 1 \Bigr\} . $$ {#eq:berg-largest}
A holomorphic function with a small integral has small values: by @eq:hsev-l2-bound, $\lvert f(a) \rvert^2 \le (\pi \delta^2)^{-n} \int_\Omega \lvert f \rvert^2 \, d\lambda$ if the polydisc around $a$ with all radii $\delta$ lies in $\Omega$. So $m_\Omega(a)$ is finite.

## The disc

Let $f(z) = \sum_{k \ge 0} c_k z^k$ on the unit disc $\Delta$. In polar coordinates the powers are orthogonal, and
$$ \int_\Delta \lvert z^k \rvert^2 \, d\lambda = 2\pi \int_0^1 \varrho^{2k+1} \, d\varrho = \frac{\pi}{k+1} , \qquad \int_\Delta \lvert f \rvert^2 \, d\lambda = \pi \sum_{k=0}^\infty \frac{\lvert c_k \rvert^2}{k+1} . $$ {#eq:berg-disc-norm}
Section 11.3 proves the second formula for more general domains. At the point 0 we have $\lvert f(0) \rvert^2 = \lvert c_0 \rvert^2$, which is at most $\frac1\pi$ times the integral. The constant function is best, and $m_\Delta(0) = \frac1\pi = 0.3183$.

At a point $a \in \Delta$ all coefficients take part. By the inequality of Cauchy and Schwarz
$$ \lvert f(a) \rvert^2 = \Bigl\lvert \sum_k \frac{c_k}{\sqrt{k+1}} \cdot \sqrt{k+1} \, a^k \Bigr\rvert^2 \le \frac1\pi \int_\Delta \lvert f \rvert^2 \, d\lambda \cdot \sum_k (k+1) \lvert a \rvert^{2k} = \frac{1}{\pi (1 - \lvert a \rvert^2)^2} \int_\Delta \lvert f \rvert^2 \, d\lambda . $$
Equality holds if $c_k$ is a multiple of $(k+1) \bar a^k$, that is, if $f$ is a multiple of $(1 - \bar a z)^{-2}$. So
$$ m_\Delta(a) = \frac{1}{\pi (1 - \lvert a \rvert^2)^2} . $$ {#eq:berg-disc-largest}
For $a = \frac12$ this is $0.5659$. The number goes to infinity at the boundary. There the function has much room for a small total integral, because its large values need only a small set.

## Maps change the number by a factor

Let $F \colon \Omega \to \Omega'$ be biholomorphic between open sets of $\mathbb{C}$. If $g$ is holomorphic on $\Omega'$, then $f = (g \circ F) \cdot F'$ is holomorphic on $\Omega$. The substitution $w = F(z)$ has the real Jacobian $\lvert F' \rvert^2$, so
$$ \int_\Omega \lvert g(F(z)) \rvert^2 \lvert F'(z) \rvert^2 \, d\lambda(z) = \int_{\Omega'} \lvert g(w) \rvert^2 \, d\lambda(w) . $$
Each $f$ comes from exactly one $g$. Hence
$$ m_\Omega(a) = \lvert F'(a) \rvert^2 \, m_{\Omega'}(F(a)) . $$ {#eq:berg-largest-map}
For example $F(z) = z / R$ maps the disc of radius $R$ onto $\Delta$, and the number at the center is $\frac{1}{\pi R^2}$. A larger disc has a smaller number, since a function has to pay for its integral on a larger set.

This rule gives the disc again. The automorphism $F(z) = (a - z) / (1 - \bar a z)$ of $\Delta$ sends $a$ to 0, and $\lvert F'(a) \rvert = (1 - \lvert a \rvert^2)^{-1}$. So $m_\Delta(a) = \lvert F'(a) \rvert^2 \cdot \frac1\pi$, which is @eq:berg-disc-largest.

## Two variables

In $\mathbb{C}^2$ we compare the ball $B_2$ and the bidisc $\Delta^2$. At the point 0 the constant function is best in both cases, by the mean value formula @eq:hsev-mean. The volumes are $\frac{\pi^2}{2}$ and $\pi^2$, so
$$ m_{B_2}(0) = \frac{2}{\pi^2} = 0.2026 , \qquad m_{\Delta^2}(0) = \frac{1}{\pi^2} = 0.1013 . $$ {#eq:berg-two-centers}
Two different numbers do not yet show that the domains are not biholomorphic, because a map changes the number by its Jacobian factor. But we can form expressions in $m_\Omega$ and its derivatives in which the factor cancels. In Section 11.4 such an expression has the value $\frac{9\pi^2}{2}$ at each point of the ball and $4 \pi^2$ at each point of the bidisc. This proves again that no biholomorphic map exists (@thm:hsev-poincare), and the proof does not use linear maps.

The numbers $m_\Omega(a)$ for all $a$ come from one function $K_\Omega(z, w)$ of two points. We construct it in the next section. Sections 11.3 to 11.5 compute it, make a metric from it, and find its growth at the boundary. The Levi form enters in Section 11.5, and it leads us to the boundary as an object of its own in Sections 11.6 to 11.9.

::: check chk:berg-opening
1. The map $F(z) = \frac{z - i}{z + i}$ sends the upper half plane $H = \{ \operatorname{Im} z > 0 \}$ onto $\Delta$. Find $m_H(i)$.
2. Let $\Omega \subseteq \Omega'$ be open sets and $a \in \Omega$. Which of $m_\Omega(a)$ and $m_{\Omega'}(a)$ is larger, or are they equal? Give the reason.
3. Which $f$ with $\int_\Delta \lvert f \rvert^2 \, d\lambda \le 1$ are best at $a = 0$? Name all of them.
:::
