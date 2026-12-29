---
title: A test for the maximum cut
---

Let $\Gamma$ be a finite graph with the vertex set $V$ and $m \ge 1$ edges. A *cut* is a map $c \colon V \to \{-1, 1\}$, and its *value* is the fraction of the edges $uw$ with $c(u) \ne c(w)$. Let $\mathrm{Opt}(\Gamma)$ be the largest value. A random cut has the mean value $\frac{1}{2}$, and D4 finds a cut of value at least $\frac{1}{2}$ in linear time (@thm:drnd-max-cut). This section improves $\frac{1}{2}$ and shows, through the stability of the majority, where the improvement must stop.

## Vectors and a random hyperplane

Replace the signs by unit vectors. With $N = \lvert V \rvert$, let
$$ \mathrm{SDP}(\Gamma) = \max_{v} \ \frac{1}{m} \sum_{uw \in E} \frac{1 - \langle v_u, v_w \rangle}{2} , $$
where the maximum is over all maps $v \colon V \to S^{N - 1}$ into the unit sphere of $\mathbb{R}^N$. The maximum exists, since the sum is continuous on a compact set. A cut $c$ gives the vectors $v_u = c(u) e_1$, for which the sum is the value of $c$. So $\mathrm{Opt}(\Gamma) \le \mathrm{SDP}(\Gamma)$. Goemans and Williamson rounded the vectors by a random hyperplane: let $g \sim \gamma_N$, and give $u$ the sign of $\langle g, v_u \rangle$ [@goemanswilliamson1995]. The number of this rounding is the smallest value of a quotient.

::: lemma lem:mjst-quotient (The quotient of Goemans and Williamson) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
For $-1 \le \rho < 1$ let
$$ q(\rho) = \frac{\arccos(\rho)/\pi}{(1 - \rho)/2} . $$ {#eq:mjst-quotient}

1. $q(\rho) \ge 1$ for $0 \le \rho < 1$, and $q(-1) = 1$. On $(-1, 0)$ the function $q$ has exactly one point of minimum $\rho^* = \cos \theta^*$. Here $\theta^*$ is the only solution in $(\frac{\pi}{2}, \pi)$ of $1 - \cos \theta = \theta \sin \theta$, that is of $\tan(\theta/2) = \theta$.
2. Numerically, $\theta^* = 2.33112237$, $\rho^* = -0.68915774$ and the smallest value is $q^* = q(\rho^*) = 0.87856720$, each with an error below $10^{-8}$.
3. For every graph $\Gamma$ and every map $v \colon V \to S^{N-1}$, the rounded cut has the mean value at least $q^*$ times the sum in $\mathrm{SDP}(\Gamma)$. With the best $v$, the mean value is at least $q^* \, \mathrm{SDP}(\Gamma) \ge q^* \, \mathrm{Opt}(\Gamma)$.
:::

::: proof
*Part 1.* Put $\rho = \cos \theta$ with $0 < \theta \le \pi$. Then $q = 2\theta/(\pi(1 - \cos \theta))$, and $q(-1) = 2\pi/(2\pi) = 1$. For $0 < \theta \le \frac{\pi}{2}$, the function $1 - \cos \theta$ is convex, $0$ at $\theta = 0$ and $1$ at $\frac{\pi}{2}$. So it lies below its chord $2\theta/\pi$, and $q \ge 1$. On $(\frac{\pi}{2}, \pi)$,
$$ \frac{dq}{d\theta} = \frac{2}{\pi} \, \frac{k(\theta)}{(1 - \cos \theta)^2} , \qquad k(\theta) = 1 - \cos \theta - \theta \sin \theta . $$
Here $k'(\theta) = -\theta \cos \theta > 0$, $k(\frac{\pi}{2}) = 1 - \frac{\pi}{2} < 0$ and $k(\pi) = 2 > 0$. So $k$ has exactly one zero $\theta^*$ in $(\frac{\pi}{2}, \pi)$, $q$ decreases before it and increases after it. The map $\theta \mapsto \cos \theta$ decreases, so $\rho^*$ is the only point of minimum on $(-1, 0)$. With $1 - \cos \theta = 2 \sin^2(\theta/2)$ and $\sin \theta = 2 \sin(\theta/2) \cos(\theta/2)$, the equation $k = 0$ becomes $\tan(\theta/2) = \theta$.

*Part 2.* The program `examples/D9/stablest` halves the interval $[\frac{\pi}{2}, \pi]$, which holds $\theta^*$, by the sign of $k$ until its length is below $10^{-15}$. There $1 - \cos \theta \ge 1$ and $\lvert k \rvert \le 2$, so $\lvert dq/d\theta \rvert \le 4/\pi < 1.3$. So $q$ at the middle differs from $q^*$ by less than $10^{-15}$, apart from rounding.

*Part 3.* Fix an edge $uw$ and let $r = \langle v_u, v_w \rangle$. The pair $(\langle g, v_u \rangle, \langle g, v_w \rangle)$ is a Gaussian vector by part 2 of @prop:lind-gaussian-linear, with the variances $1$ and the covariance $r$. If $\lvert r \rvert < 1$, it has the standard bivariate normal law with the correlation $r$ (@def:lind-gaussian-vector). The two signs differ with probability $1 - 2(\frac{1}{4} + \frac{\arcsin r}{2\pi}) = \arccos(r)/\pi$, by @lem:nstb-sheppard and the symmetry of the pair under a change of both signs. For $r = \pm 1$ the same formula holds, since then $\langle g, v_w \rangle = r \langle g, v_u \rangle$. So the edge is cut with probability $\arccos(r)/\pi = q(r) \frac{1 - r}{2} \ge q^* \frac{1 - r}{2}$, for $r < 1$ by parts 1 and 2. For $r = 1$ both sides are $0$. Take the mean over the edges.
:::

Goemans and Williamson also showed, by semidefinite programming, that vectors with a sum as close to $\mathrm{SDP}(\Gamma)$ as we wish can be found in polynomial time. We do not prove this. So for each fixed $\eta > 0$ the algorithm finds, in polynomial time, a cut with a mean value of at least $q^* \mathrm{Opt}(\Gamma) - \eta$ [@goemanswilliamson1995] [@odonnell2014, Theorem 11.72].

## The test

The rounding gives the number $q^*$. A test on the cube shows why no better number may exist. For $-1 < \rho < 0$ the **dictator test for the maximum cut** receives $f \colon \{-1, 1\}^n \to \{-1, 1\}$. It draws a $\rho$-correlated pair $(x, y)$ (@def:nstb-correlated), and it accepts if $f(x) \ne f(y)$. Since $f(x) f(y) = 1 - 2 \cdot \mathbf{1}\{f(x) \ne f(y)\}$,
$$ \Pr[\text{the test accepts } f] = \frac{1}{2} - \frac{1}{2} \operatorname{Stab}_\rho[f] = \operatorname{NS}_{(1 - \rho)/2}[f] , $$ {#eq:mjst-accept}
by @eq:nstb-sensitivity. A dictator $f(x) = x_i$ has $\operatorname{Stab}_\rho[f] = \rho$, so it passes with probability $\frac{1 - \rho}{2}$. The majority passes with a probability that tends to $\frac{1}{2} - \frac{1}{\pi} \arcsin \rho = \arccos(\rho)/\pi$ as $n \to \infty$, by @thm:nstb-majority. The quotient of the two is $q(\rho)$. The theorem says that the majority is the best among functions without an influential bit.

::: theorem thm:mjst-cut-test (The cut test) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $-1 < \rho < 0$ and $\eta > 0$. There are $\delta > 0$ and an integer $k \ge 0$ with this property. Let $n \ge 1$, and let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ have $\operatorname{Inf}_i^{\le k}[f] \le \delta$ for $i = 1, \dots, n$ (@def:mjst-low-degree). Then the test accepts $f$ with probability at most $\arccos(\rho)/\pi + \eta$.
:::

::: proof
Part 2 of @cor:mjst-negative gives, for each $\varepsilon \in (0, e^{-e}]$, a degree $k(\varepsilon)$ and a constant $C'_\rho$ with this property. If $\operatorname{Inf}_i^{\le k(\varepsilon)}[f] \le 4\varepsilon$ for all $i$, then $\operatorname{Stab}_\rho[f] \ge \frac{2}{\pi} \arcsin \rho - 4 C'_\rho \psi(\varepsilon)$. Since $\psi(\varepsilon) \to 0$ as $\varepsilon \to 0$, we may choose $\varepsilon$ with $2 C'_\rho \psi(\varepsilon) \le \eta$. Put $\delta = 4\varepsilon$ and $k = k(\varepsilon)$. By @eq:mjst-accept,
$$ \Pr[\text{accept}] \le \frac{1}{2} - \frac{1}{\pi} \arcsin \rho + 2 C'_\rho \psi(\varepsilon) \le \frac{\arccos \rho}{\pi} + \eta . $$
:::

The theorem does not ask that $f$ be balanced, since part 2 of @cor:mjst-negative takes the smallest value over all means. Reductions of hardness use its hypothesis on low-degree influences: at most $k/\delta$ coordinates have $\operatorname{Inf}_i^{\le k}[f] > \delta$ (@exr:mjst-few-coordinates), and the reduction reads a label from them.

@fig:mjst-quotient draws the two probabilities and their quotient.

::: figure fig:mjst-quotient {fig=d9-mjst-quotient width=0.9 panels=2}
(a) The probability $\frac{1 - \rho}{2}$ that a dictator passes the test (dashed) and the bound $\arccos(\rho)/\pi$ for functions without influential bits (solid), for $-1 \le \rho \le 1$. (b) Their quotient $q(\rho)$ on $[-1, 0]$, with its smallest value $q^* = 0.87857$ at $\rho^* = -0.689$ and the dashed line $q = q^*$.
:::

## The consequence for hardness

Let $0 \le \alpha \le \beta \le 1$. An algorithm is an $(\alpha, \beta)$-approximation for the maximum cut if, on each graph with $\mathrm{Opt}(\Gamma) \ge \beta$, it outputs a cut of value at least $\alpha$ [@odonnell2014, Definition 7.31]. The test above turns into such a statement through the unique games conjecture of Khot [@khot2002]. We state it in the form of O'Donnell [@odonnell2014, Exercise 7.27]. An instance of unique games with $M$ labels is a graph in which each edge $uw$ carries a bijection $\pi_{uw}$ of $\{1, \dots, M\}$. A labelling $L \colon V \to \{1, \dots, M\}$ satisfies the edge if $L(u) = \pi_{uw}(L(w))$, and the value of the instance is the largest fraction of satisfied edges.

**The unique games conjecture.** For every $\delta > 0$ there is an $M$ such that $(\delta, 1 - \delta)$-approximating unique games with $M$ labels is NP-hard.

The conjecture is open on 29 December 2026, in this sense: as far as this book has checked, there is no refereed proof. A preprint of 23 September 2026 claims a proof by a reduction from 3SAT [@openai2026av]. No proof of this book uses the conjecture or the claim.

::: theorem thm:mjst-kkmo (Khot, Kindler, Mossel and O'Donnell; stated) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Assume the unique games conjecture. Let $\frac{\pi}{2} < \theta < \pi$, and let $\delta > 0$ with $\theta/\pi + \delta \le \frac{1}{2} - \frac{1}{2} \cos \theta$. Then $(\theta/\pi + \delta, \ \frac{1}{2} - \frac{1}{2} \cos \theta)$-approximating the maximum cut is NP-hard.
:::

This theorem is stated, not proved here. Khot, Kindler, Mossel and O'Donnell reduced it to the cut test, and they conjectured the theorem of @sec:mjst-theorem for this purpose [@khotkindlermosselodonnell2007]. The book of O'Donnell states it in this form and proves it from the test of this section [@odonnell2014, Theorem 11.74]. With $\theta = \theta^*$ the quotient of the two numbers is $q^*$. So assume the conjecture, and let $c > q^*$. Unless P = NP, no algorithm in polynomial time finds a cut of value at least $c \, \mathrm{Opt}(\Gamma)$ on every graph. A second preprint of 23 September 2026 claims this hardness with no conjecture, for each fixed ratio above $q^*$ [@openai2026ay]. We know of no refereed version, and we do not use it.

::: check chk:mjst-max-cut

Let $\rho = -\frac{1}{2}$. Find the probability that the test accepts $f = x_1 x_2$, and the probability for $f = -\mathrm{Maj}_3$. Which hypothesis of @thm:mjst-cut-test does each function satisfy?
:::
