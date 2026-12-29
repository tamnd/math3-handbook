---
title: Summary
---

- Let $\varphi$ be a $\nu$-self-concordant barrier for a bounded closed convex set $Q$ with nonempty interior. Then $\varphi''(x)$ is positive definite on $\operatorname{int} Q$ (@lem:pfol-distance). For $t > 0$ the function $f_t(x) = t \langle c, x \rangle + \varphi(x)$ has a unique minimizer $x(t)$, and these points form the central path (@def:pfol-central-path). On the path, $\langle c, x(t) \rangle - c^* \le \nu/t$.
- Near the path the gap is almost as small. If the decrement $\lambda_t(x) = \lVert t c + \varphi'(x) \rVert_x^*$ is at most $1/9$, then the gap is at most $41 \nu / (36 t)$ (@prop:pfol-gap).
- Short steps (@thm:pfol-short-step). Start with a decrement of at most $1/9$. Multiply $t$ by $1 + (5/36)/(1/9 + \sqrt{\nu})$ and make one full Newton step. Then the decrement stays at most $1/9$, and $9 \sqrt{\nu} \log(41 \nu / (36 t_0 \varepsilon))$ steps give a gap at most $\varepsilon$.
- From an interior point $y_0$, an auxiliary path leads to the analytic centre, and short steps on the central path follow. The total is $O(\sqrt{\nu} \log(\nu / ((1 - \pi) \varepsilon)))$ Newton steps for the gap $\varepsilon V$, where $\pi$ measures how close $y_0$ is to the boundary (@thm:pfol-milestone).
- Take a conic program with a $\nu$-log-homogeneous barrier, and let both programs be strictly feasible. Then the minimizer $x(t)$ on the feasible set comes with a dual point: $t s(t) = - \varphi'(x(t))$ lies in $\operatorname{int} K^*$, and the duality gap is exactly $\nu/t$ (@prop:scbr-homogeneous, @thm:pfol-conic-path). For linear programs $x_i s_i = 1/t$, and for semidefinite programs $X S = I/t$.
- For linear and semidefinite programs with both programs strictly feasible, the limit points of the path are optimal pairs of largest rank, strictly complementary when some optimal pair is. For a linear program the path converges to the analytic centre of the optimal face (@thm:pfol-limit).
- For a self-scaled barrier, $\varphi''(w)$ maps $\operatorname{int} K$ into $\operatorname{int} K^*$ for each $w \in \operatorname{int} K$, and $\varphi_*(\varphi''(w) x) = \varphi(x) - 2 \varphi(w) - \nu$ (@def:pfol-self-scaled). For positive definite $X$ and $S$ there is a unique positive definite $W$ with $W S W = X$ (@thm:pfol-scaling-point).
- Start from a strictly feasible pair of a semidefinite program and its dual with proximity at most $1/4$. Short steps along the Nesterov-Todd direction with $\sigma = 1 - 1/(4 \sqrt{n})$ keep the proximity at most $1/4$ and reduce the gap by $\sigma$ at each step, so $4 \sqrt{n} \log(n \mu_0 / \varepsilon)$ steps suffice (@thm:pfol-nesterov-todd).
- For a bounded linear program of bit size $L$ with a known ball of radius $r \le 1$ inside, path-following and purification find an optimal vertex in $O(\sqrt{m} (L + \log(1/r)))$ Newton steps (@thm:pfol-rounding).
- Fix the size $0 < \theta < 1$ of the wide neighbourhood of the path. For every large enough $\rho$, the primal-dual methods with the logarithmic barrier that stay in it need at least $2^{r - 1}$ iterations on $\mathrm{LW}_r(\rho)$ to reduce the duality measure from $\rho^2$ to $1$ (@thm:pfol-abgj). No interior point method based on a self-concordant barrier is strongly polynomial, in the sense of Allamigeon, Gaubert and Vandame (@thm:pfol-agv).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $\nu$ | the parameter of the barrier | @sec:pfol-path |
| $\varphi$ | a self-concordant barrier for $Q$ or $K$ | @sec:pfol-path |
| $f_t$ | the function $t \langle c, x \rangle + \varphi(x)$ | @sec:pfol-path |
| $\lambda_t(x)$ | the Newton decrement of $f_t$ at $x$ | @sec:pfol-path |
| $x(t)$ | the point of the central path for $t$ | @sec:pfol-path |
| $x_F$ | the analytic centre, the minimizer of $\varphi$ | @sec:pfol-path |
| $\pi$ | the gauge of $Q - x_F$ at $y_0 - x_F$ | @sec:pfol-milestone |
| $\varphi_*$ | the conjugate barrier on $\operatorname{int} K^*$ | @sec:pfol-scaling |
| $W$ | the scaling point of $X$ and $S$ | @sec:pfol-scaling |
| $\mu$ | the duality measure $\langle X, S \rangle / n$ | @sec:pfol-scaling |
| $x^\lambda$ | the tropical central path | @sec:pfol-limits |
