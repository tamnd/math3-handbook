---
title: Heat and waves on the line
---

Let $H = -\Delta$ on $H^2(\mathbb{R}^n)$. By @thm:fpde-heat the heat equation $u_t = \Delta u$ with $u(0) = f$ has the solution with transform $e^{-4\pi^2 t |\xi|^2} \hat f$, and by @thm:fpde-schrodinger the free Schrödinger equation $u_t = i \Delta u$ has the solution $T_{h_t} f$ with the multiplier $h_t(\xi) = e^{-4\pi^2 i t |\xi|^2}$. By @prop:spub-laplacian, $f(H) = \mathcal{F}^{-1} M_{f(4\pi^2 |\xi|^2)} \mathcal{F}$ for every Borel $f$, so
$$ e^{-tH} = \mathcal{F}^{-1} M_{e^{-4\pi^2 t |\xi|^2}} \mathcal{F} \quad (t \ge 0) , \qquad e^{-itH} = \mathcal{F}^{-1} M_{e^{-4\pi^2 i t |\xi|^2}} \mathcal{F} \quad (t \in \mathbb{R}) . $$ {#eq:ston-free-groups}
Both families are functions of one operator. The heat operators have norm at most $1$ and satisfy $e^{-sH} e^{-tH} = e^{-(s + t) H}$ for $s, t \ge 0$. The operators $U(t) = e^{-itH}$ are unitary, since their multipliers have modulus $1$, and $U(s) U(t) = U(s + t)$ for all real $s$ and $t$. For $u \in L^2(\mathbb{R}^n)$, dominated convergence (@thm:mct-dominated) and Plancherel's theorem (@thm:plch-plancherel) give $\lVert U(t) u - u \rVert^2 = \int |e^{-4\pi^2 i t |\xi|^2} - 1|^2 |\hat u(\xi)|^2 \, d\xi \to 0$ as $t \to 0$.

::: example ex:ston-free-gaussian (The free Schrödinger group on a Gaussian)
Let $n = 1$ and $u(x) = e^{-\pi x^2}$, so $\hat u(\xi) = e^{-\pi \xi^2}$ by @thm:ftr-gaussian. The transform of $U(t) u$ is $e^{-\pi (1 + 4\pi i t) \xi^2}$. The formula of @thm:ftr-gaussian for the transform of $e^{-\pi a x^2}$ holds for complex $a$ with $\operatorname{Re} a > 0$, since both sides are analytic in $a$, and so
$$ U(t) u (x) = (1 + 4\pi i t)^{-1/2} \exp\Big( -\frac{\pi x^2}{1 + 4\pi i t} \Big) , \qquad |U(t) u (x)|^2 = \frac{1}{\sqrt{1 + 16\pi^2 t^2}} \exp\Big( -\frac{2\pi x^2}{1 + 16\pi^2 t^2} \Big) , $$ {#eq:ston-free-gaussian}
with the branch of the square root that is positive at $t = 0$. The density is a Gaussian whose width grows like $(1 + 16\pi^2 t^2)^{1/2}$, linearly for large $t$, while its integral stays $\int e^{-2\pi x^2} \, dx = 1/\sqrt 2$ (@fig:ston-opening). The packet spreads, but nothing is lost.
:::

So the multipliers of N8 give a unitary group $U(t)$ that is strongly continuous, and $-\Delta$ is recovered from it: for $u \in H^2(\mathbb{R}^n)$, $(U(t) u - u)/t$ has the transform $(e^{-4\pi^2 i t |\xi|^2} - 1) \hat u / t$, which tends to $-4\pi^2 i |\xi|^2 \hat u$ in $L^2$ by dominated convergence, so $(U(t) u - u)/t \to -i H u$. Two questions follow, and this chapter answers both. Which unitary families are of the form $e^{itA}$ for a self-adjoint $A$, and how is $A$ found from the family? @sec:ston-stone proves that every strongly continuous unitary group is one. And what do the rules of @sec:ston-calculus say about such functions of $A$ for unbounded functions and for limits?

::: check chk:ston-opening
1. Use @eq:ston-free-gaussian to find the time $t > 0$ at which the peak $|U(t) u (0)|^2$ is half of its value at $t = 0$.
2. Show that $e^{-tH}$ for $t > 0$ is not unitary, by finding $\lVert e^{-tH} u \rVert$ for $u = e^{-\pi x^2}$.
:::
