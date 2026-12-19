---
title: Normal families and the Fatou set
---

## Normal families and the Fatou set {#sec:jul-normal link=N5}

This section uses the complex analysis of N5 to prove what the earlier sections stated: Fatou's theorem on attracting cycles (@rem:jul-one-cycle), and the density of backward orbits. The tool is the normal family of N5, Chapter 10. There a family of holomorphic functions on an open set $U$ is normal if every sequence in it has a subsequence that converges uniformly on compact subsets of $U$. For iterates we also allow convergence to $\infty$: a sequence $g_k$ converges to $\infty$ locally uniformly if $\min_B |g_k| \to \infty$ for every compact $B \subseteq U$. With this extended sense, the **Fatou set** $F_c$ of $f_c$ is the set of $z$ that have an open neighbourhood on which the iterates $f^n$, $n \ge 1$, form a normal family.

::: proposition prop:jul-fatou (Fatou set and Julia set)
$F_c = \mathbb{C} \setminus J_c$.
:::

::: proof
Let $z \in A(\infty)$, and let $B$ be a closed disc about $z$ in the open set $A(\infty)$. Each point of $B$ has an open neighbourhood that is outside $D_R$ after a fixed number of steps. Finitely many of these cover $B$, so some $f^N$ maps $B$ outside $D_R$, and by @thm:jul-escape $f^n \to \infty$ uniformly on $B$. Let $z \in \operatorname{int} K_c$, with an open disc $U \subseteq K_c$ about it. Then $|f^n| \le R$ on $U$ for all $n$, and Montel's theorem of N5, Chapter 10 makes the family normal. Finally let $z \in J_c$ and $U$ any open disc about $z$. A subsequence $f^{n_k}$ cannot tend to $\infty$ on $U$, since $|f^{n_k}(z)| \le R$. It cannot tend to a finite function either, since $U$ contains a point of $A(\infty)$, where $f^{n_k} \to \infty$. So $z \notin F_c$.
:::

The proposition turns a statement about orbits into one about families of maps. On the Fatou set nearby orbits stay close in a uniform way, up to the limits allowed. On $J_c$ no subsequence of iterates converges, however small the disc. This is the complex form of sensitive dependence, and it is how Fatou and Julia first defined the two sets. In N41 the definition by normal families is the one that carries over to rational maps, for which no point at $\infty$ plays the part of $A(\infty)$.

## Backward orbits and isolated points

Montel's stronger theorem says that a family of holomorphic functions on $U$ that all omit the same two values of $\mathbb{C}$ is normal in the extended sense [@milnor2006]. N5 proves only the bounded case, so we take it from Milnor. Let $U$ be open with $U \cap J_c$ not empty. By @prop:jul-fatou the iterates are not normal on $U$, so the union of the sets $f^n(U)$, $n \ge 1$, misses at most one point $a$. If $a$ is missed, then so is every preimage of $a$, so $f^{-1}(a) = \{a\}$, which forces $a = c = 0$. But $0 \notin J_0$. So every $w \in J_c$ is $f^n(u)$ for some $u \in U$ and $n \ge 1$, and $u \in J_c$ by @thm:jul-invariant. The backward orbit of $w$ meets every open set that meets $J_c$, which is fact 2 of @sec:jul-properties.

For fact 1, let $z_0 \in J_c$ and $U$ an open disc about it. Choose $w \in J_c$ with $f^n(z_0) \ne w$ for all $n \ge 1$. If $z_0$ is not periodic, take $w = z_0$. If $z_0$ is periodic, then $z_0 \ne c$, since otherwise $0$ would lie on its cycle, which would then be superattracting and lie off $J_c$. So $z_0$ has two preimages, one on its cycle, and we take $w$ to be the other. Its orbit runs into the cycle, so it is not periodic, and no $f^n(z_0)$ equals $w$. By the last paragraph $w = f^n(u)$ with $u \in U \cap J_c$ and $n \ge 1$, and $u \ne z_0$ by the choice of $w$. So $z_0$ is not isolated in $J_c$.

## One attracting cycle

::: proposition prop:jul-one-cycle (Fatou)
If $f_c$ has an attracting cycle, the orbit of $0$ tends to it.
:::

::: proof
We treat an attracting fixed point $z^*$ with multiplier $\lambda$. If $\lambda = 0$, then $z^* = 0$. Let $0 < |\lambda| < 1$, and let $A$ be the component of the basin that contains $z^*$, the immediate basin. Then $f(A) \subseteq A$, since $f(A)$ is connected, contains $z^*$ and lies in the basin. If $\gamma$ is a closed curve in $A$, then $f^n \to z^*$ uniformly on $\gamma$, and the maximum modulus principle (N5, Chapter 4) applied to $f^n - z^*$ gives the same on the region enclosed by $\gamma$. So $A$ has no holes. Suppose that the orbit of $0$ does not tend to $z^*$. Then $c \notin A$, so $z \mapsto z - c$ has no zero on $A$, and it has a holomorphic square root on $A$ (N5, Chapter 3). With the right sign this gives $\varphi$ on $A$ with $\varphi(z)^2 + c = z$ and $\varphi(z^*) = z^*$. As above $\varphi(A) \subseteq A$. Then $\varphi^n$ maps a disc of radius $r$ about $z^*$ into $D_R$, while $(\varphi^n)'(z^*) = \lambda^{-n}$. Cauchy's estimates (N5, Chapter 4) give $|\lambda|^{-n} \le R/r$ for all $n$, which is false.
:::

For a cycle of period $p$ the same proof works with $f^p$ in place of $f$. Its critical values are $c, f(c), \ldots, f^{p-1}(c)$. If none of them lies in the immediate basin of a point of the cycle, the monodromy theorem (N5, Chapter 12) gives an inverse branch of $f^p$ on that basin. So the orbit of $0$ tends to every attracting cycle, and there is at most one.

## Newton's method and rational maps

Iteration in the complex plane began with Newton's method $N(z) = z - p(z)/p'(z)$ for a polynomial $p$, which is a rational map. For $z^2 - 1$ the Newton map is $N(z) = (z^2 + 1)/(2z)$, and the Möbius map $w = (z - 1)/(z + 1)$ gives
$$ \frac{N(z) - 1}{N(z) + 1} = \frac{(z - 1)^2}{(z + 1)^2} = w^2 . $$
So $N$ is conjugate to the squaring map, and the $n$th Newton step from $z_0$ has $w_n = w_0^{2^n}$. Near the root $1$ the quantity $w$ is about half the error $z - 1$, so the error is roughly squared at each step. This is the quadratic convergence of Newton's method, seen here on the whole plane. The basin of the root $1$ is $|w| < 1$, the half-plane $\operatorname{Re} z > 0$, and the Julia set is the imaginary axis, the image of the circle $J_0$. For $z^3 - 1$ the map is
$$ N(z) = z - \frac{z^3 - 1}{3z^2} = \frac{2z^3 + 1}{3z^2} , $$
and each cube root of $1$ is a superattracting fixed point of $N$, and Cayley asked in 1879 which root the method finds from a given start [@cayley1879]. For quadratics the answer is the half-plane on the side of each root, as above. For the cubic, @fig:jul-newton shows the answer: three basins whose common boundary is the Julia set of $N$. Every point of the boundary of one basin lies on the boundary of the other two, since for a rational map the Julia set is the boundary of the basin of each attracting cycle [@milnor2006]. On a grid of $400 \times 400$ points of $[-2, 2]^2$ the Go package finds $56504$ points in the basin of $1$ and $51748$ in each of the others. The theory of Fatou and Julia covers rational maps on the Riemann sphere [@julia1918; @fatou1919], and N41 takes it up.

::: figure fig:jul-newton {fig=n10-jul-newton panels=1 width=0.8}
Newton's method for $z^3 = 1$: each basin is the inside of the curve $|N^{12}(z) - w| = 0.3$ for its root $w$, light for $1$, medium for $e^{2\pi i/3}$ and dark for $e^{4\pi i/3}$. The white seams near the common boundary are the points still far from a root after $12$ steps.
:::
