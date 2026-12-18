---
title: Shadowing
---

A computer makes an error of about $10^{-16}$ at each step, and by @fig:chao-sensitive the computed orbit of $L$ has nothing to do with the true orbit of its starting point after about $53$ steps. Pictures such as @fig:chao-henon-zoom come from millions of steps. Why should they show anything true? The answer is that the computed orbit stays close to some true orbit, from a different starting point.

::: definition def:chao-pseudo-orbit (Pseudo-orbit and shadowing)
Let $f$ be a map of a metric space and $\delta > 0$. A finite or infinite sequence $(y_k)$ is a $\delta$-**pseudo-orbit** if $d(f(y_k), y_{k+1}) \le \delta$ for all $k$. A point $x$ $\varepsilon$-shadows it if $d(f^k(x), y_k) \le \varepsilon$ for all $k$. The map $f$ has the **shadowing** property if for every $\varepsilon > 0$ there is a $\delta > 0$ such that every $\delta$-pseudo-orbit is $\varepsilon$-shadowed by some point.
:::

For the cat map the shadowing orbit can be written down. Let $\lambda = \frac{3 + \sqrt5}{2}$, and let $e_u$ and $e_s$ be the unit eigenvectors of the symmetric matrix $A$ of @eq:sst-cat-matrix for $\lambda$ and $\lambda^{-1}$. They are orthogonal.

::: theorem thm:chao-shadowing (Shadowing for the cat map)
Let $f_A$ be the cat map on $T^2$ with the distance of @prop:sst-expansive, and let $\delta > 0$. Every $\delta$-pseudo-orbit $(y_k)_{0 \le k \le N}$ is $\sqrt3\,\delta$-shadowed by some point. The same holds for pseudo-orbits indexed by all $k \in \mathbb{Z}$, and if $\sqrt3\,\delta \le \frac18$ the shadowing point is then unique.
:::

::: proof
Choose a lift $\tilde y_0 \in \mathbb{R}^2$ of $y_0$, and then lifts $\tilde y_{k+1}$ one by one with $\tilde y_{k+1} = A \tilde y_k + e_k$, where $|e_k| = d(f_A(y_k), y_{k+1}) \le \delta$. For a pseudo-orbit indexed by $\mathbb{Z}$, choose the lifts backwards from $\tilde y_0$ in the same way. For a finite one, let $e_k = 0$ for $k < 0$ and $k \ge N$ and extend the sequence by $\tilde y_{k+1} = A \tilde y_k$. We look for a true orbit $\tilde x_k = \tilde y_k + u_k$ with $\tilde x_{k+1} = A \tilde x_k$, that is,
$$ u_{k+1} = A u_k - e_k . $$ {#eq:chao-shadow-u}
Write $u_k = u_k^u e_u + u_k^s e_s$, and similarly for $e_k$. Then @eq:chao-shadow-u splits into $u^u_{k+1} = \lambda u^u_k - e^u_k$ and $u^s_{k+1} = \lambda^{-1} u^s_k - e^s_k$. The unstable part is solved backwards in time, from the later errors, and the stable part forwards, from the earlier ones:
$$ u^u_k = \sum_{j \ge 0} \lambda^{-(j+1)} e^u_{k+j} , \qquad u^s_k = -\sum_{j \ge 1} \lambda^{-(j-1)} e^s_{k-j} . $$ {#eq:chao-shadow-series}
Both series converge, and substituting them checks @eq:chao-shadow-u. Since $|e^u_k|, |e^s_k| \le \delta$,
$$ |u^u_k| \le \frac{\delta}{\lambda - 1} , \qquad |u^s_k| \le \frac{\lambda \delta}{\lambda - 1} , \qquad |u_k| \le \frac{\sqrt{1 + \lambda^2}}{\lambda - 1} \, \delta = \sqrt3 \, \delta , $$
since $\lambda - 1 = \frac{1 + \sqrt5}{2}$ and $1 + \lambda^2 = 3\lambda = 3 (\lambda - 1)^2$. The point $x = \tilde x_0 + \mathbb{Z}^2$ has $f_A^k(x) = \tilde x_k + \mathbb{Z}^2$, so $d(f_A^k(x), y_k) \le |u_k| \le \sqrt3\,\delta$.

If $x$ and $x'$ both shadow a pseudo-orbit indexed by $\mathbb{Z}$, then $d(f_A^k(x), f_A^k(x')) \le 2\sqrt3\,\delta \le \frac14$ for all $k \in \mathbb{Z}$. So $x = x'$ by @prop:sst-expansive.
:::

The series @eq:chao-shadow-series give the one bounded solution of @eq:chao-shadow-u. In general one finds it as the fixed point of a contraction on the space of bounded sequences, and this is how the proof extends to other maps. @fig:chao-shadowing shows a pseudo-orbit with large errors and its shadow.

::: figure fig:chao-shadowing {fig=n10-chao-shadowing panels=2 width=1.0}
(a) A $0.03$-pseudo-orbit $y_0, \ldots, y_8$ of the cat map from $(0.12, 0.31)$, with random errors (hollow), and the true orbit $x_k$ of @eq:chao-shadow-series that shadows it (accent), each pair joined. (b) The distances $|x_k - y_k|$, under the bound $\sqrt3\,\delta$ of @thm:chao-shadowing (dashed) and $\delta$ (dotted).
:::

A computed orbit of the cat map with the rounding error $\delta = 10^{-16}$ is therefore within $2 \cdot 10^{-16}$ of a true orbit for every number of steps. Bowen proved the shadowing lemma for every hyperbolic set, the sets of Chapter 9 on which a map stretches and contracts uniformly in two complementary directions [@bowen1975]. The constant $\sqrt3$ becomes a constant that depends on the rates.

::: pitfall pit:chao-shadow-typical
Shadowing says that a computed orbit is close to a true orbit. It does not say that the true orbit is typical. A computer has finitely many numbers, so every computed orbit is eventually periodic, and on a grid of $2^{-k}$ the cat map permutes the points. The Lorenz and Hénon attractors are not hyperbolic sets, and for them shadowing is proved, when at all, for finite stretches of orbit and with the help of a computer.
:::

::: check chk:chao-shadowing
1. Check that the series @eq:chao-shadow-series satisfy $u^u_{k+1} = \lambda u^u_k - e^u_k$ and $u^s_{k+1} = \lambda^{-1} u^s_k - e^s_k$.
2. A $\delta$-pseudo-orbit of the cat map has $e_k = \delta e_u$ for all $k$. Find the shadowing orbit and $|u_k|$.
3. Why does the proof solve the unstable part backwards in time and not forwards?
:::
