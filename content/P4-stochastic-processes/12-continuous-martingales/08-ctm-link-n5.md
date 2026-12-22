---
title: "Link: harmonic functions along Brownian paths in N5"
---

This section compares Brownian motion with the harmonic functions of N5. Nothing later depends on it.

## The Dirichlet problem by Brownian motion {#sec:ctm-kakutani-link link=N5}

Let $U$ be a bounded region in the plane, and let $f$ be continuous on $\partial U$. The Dirichlet problem asks for a function that is continuous on $\bar U$, harmonic on $U$ and equal to $f$ on $\partial U$ (@def:harm-dirichlet-problem). Let $\tau = \inf\{t \ge 0 : B_t \notin U\}$. In 1944 Shizuo Kakutani connected the problem with the function
$$ u(z) = \mathbb{E}_z[f(B_\tau)] , \qquad z \in U , $$ {#eq:ctm-kakutani}
the mean of $f$ at the point where the path leaves $U$ [@kakutani1944]. We have $\mathbb{E}_z[\tau] < \infty$ by @ex:ctm-ball, since $U$ lies in a disc.

**A solution must be $u$.** Let $v$ solve the Dirichlet problem. For large $n$ let $\tau_n$ be the first time at which the distance from $B$ to $\partial U$ is at most $\frac1n$. Near the points of $U$ with a larger distance $v$ agrees with a $C^2$ function of compact support, so @thm:ctm-dynkin gives $v(z) = \mathbb{E}_z[v(B_{\tau_n})]$. The $\tau_n$ increase to a time $S \le \tau$ with $B_S \in \partial U$, so $S = \tau$. Since $v$ is bounded and continuous on $\bar U$, the limit is $v(z) = \mathbb{E}_z[f(B_\tau)] = u(z)$. This is a second proof of uniqueness (@cor:harm-uniqueness). For the unit disc a solution exists (@thm:harm-dirichlet-disc). So from the start $re^{i\theta}$ the exit point $e^{it}$ has the density $\frac{1}{2\pi} P_r(\theta - t)$ with the Poisson kernel $P_r$ (@def:harm-poisson-kernel).

**The function $u$ is always harmonic on $U$.** It is bounded and measurable. Let $\bar D(z, r) \subseteq U$, and let $\sigma$ be the first time on the circle. By the strong Markov property at $\sigma$, $u(z) = \mathbb{E}_z[u(B_\sigma)]$. The law of $B_\sigma$ is uniform on the circle, since rotations about $z$ do not change the law of the path (@prop:bmc-rotation). So $u$ satisfies @eq:harm-mean on all these circles. Averaging over the radii, $u(z)$ is also the mean of $u$ over the disc. Two discs of the same radius with close centres differ by a small area, so $u$ is continuous. By @thm:harm-mean-value-converse it is harmonic.

**The boundary values can fail.** Let $U = \{0 < \lvert z \rvert < 1\}$, $f(0) = 1$ and $f = 0$ on the unit circle. By @prop:ctm-recurrence the path almost surely never visits $0$. So $u = 0$ on $U$, and $u(z)$ does not tend to $f(0)$. By the first part this Dirichlet problem has no solution. The values are right at a point $\zeta \in \partial U$ if a path from $\zeta$ almost surely leaves $U$ at arbitrarily small times $t > 0$. Such a point is called regular. Then $u(z) \to f(\zeta)$ as $z \to \zeta$ in $U$. We do not prove this here, nor that a point is regular if it is the tip of a small triangle outside of $U$. Both are in Chapter 3 of the book of Mörters and Peres [@morters2010].

The link works in both directions. If $v$ is harmonic near $\bar D$ for a disc $D$ with the exit time $\sigma$, then $v(B_{\sigma \wedge t})$ is a martingale by @thm:ctm-dynkin. If $v$ is continuous on an open set and this holds for all closed discs in it, then $v$ has the mean value property and is harmonic. So on an open set the harmonic functions are the continuous functions that are martingales along Brownian paths, up to the exit from each disc. The maximum principle of N5 says that a mean is not larger than the largest value.
