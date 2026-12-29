---
title: Bits that are not fair
---

Chapter 8 gives each bit the value $1$ with a probability $p$ that need not be $\frac{1}{2}$. This section proves the lemma of Bonami and a hypercontractive bound for such bits, with constants that depend on the least probability of a value.

Start with one bit. Let $b \in \{0, 1\}$ have $\Pr[b = 1] = p = 0.01$, and let $X = (b - p)/\sqrt{p (1 - p)}$. Then $X$ has mean $0$ and variance $1$. It takes the value $\sqrt{99} \approx 9.950$ with probability $0.01$ and the value $-1/\sqrt{99} \approx -0.1005$ with probability $0.99$. A short calculation gives
$$ \mathbb{E}[X^3] = \frac{1 - 2p}{\sqrt{p (1 - p)}} \approx 9.849 , \qquad \mathbb{E}[X^4] = \frac{1 - 3p + 3p^2}{p (1 - p)} = \frac{9703}{99} \approx 98.01 . $$
For a fair bit the two numbers are $0$ and $1$. The function $X$ has degree $1$ and the ratio $\mathbb{E}[X^4]/\mathbb{E}[X^2]^2 \approx 98$, so no constant that is the same for all $p$ can work.

## Polynomials in independent variables

Let $X_1, \dots, X_n$ be independent real random variables, each with mean $0$ and variance $1$. For $S \subseteq [n]$ write $X^S = \prod_{i \in S} X_i$. A *multilinear polynomial* in $X_1, \dots, X_n$ is a sum $F = \sum_S c_S X^S$ with real numbers $c_S$, and its degree is the largest $\lvert S \rvert$ with $c_S \ne 0$. By independence, $\mathbb{E}[X^S X^T] = \prod_{i \in S \cap T} \mathbb{E}[X_i^2] \prod_{i \in S \triangle T} \mathbb{E}[X_i]$, which is $1$ for $S = T$ and $0$ otherwise. So $\mathbb{E}[F^2] = \sum_S c_S^2$, as in Parseval's identity. For uniform signs $X_i = x_i$ these are all the functions on the cube.

Let $X$ take finitely many values, each with probability at least $\lambda > 0$, and let $X$ have mean $0$ and variance $1$. For each value $x$ of $X$, $\lambda x^2 \le \Pr[X = x] \, x^2 \le \mathbb{E}[X^2] = 1$, so $X^2 \le 1/\lambda$. Hence $X^4 \le X^2/\lambda$ and $\lvert X \rvert^3 \le X^2/\sqrt{\lambda}$, and
$$ \mathbb{E}[X^4] \le \frac{1}{\lambda} , \qquad \lvert \mathbb{E}[X^3] \rvert \le \frac{1}{\sqrt{\lambda}} . $$ {#eq:hypc-biased-moments}
The variable $X$ is not constant, so it has two values at least, and $\lambda \le \frac{1}{2}$. For the bit with $p = 0.01$, $\lambda = 0.01$, and the bounds $100$ and $10$ are close to the true values $98.01$ and $9.849$.

::: proposition prop:hypc-biased (The lemma of Bonami for other variables) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $X_1, \dots, X_n$ be independent real random variables with mean $0$ and variance $1$, and let $F$ be a real multilinear polynomial of degree at most $k$ in them.

1. If each $X_i$ takes finitely many values, each with probability at least $\lambda$, then $\mathbb{E}[F^4] \le (9/\lambda)^k \, \mathbb{E}[F^2]^2$.
2. If each $X_i$ has $\mathbb{E}[X_i^3] = 0$ and $\mathbb{E}[X_i^4] \le 9$, then $\mathbb{E}[F^4] \le 9^k \, \mathbb{E}[F^2]^2$.
:::

::: proof
Let $C > 0$, and write $m_i = \mathbb{E}[X_i^3]$ and $M_i = \mathbb{E}[X_i^4]$. We show $\mathbb{E}[F^4] \le C^k \, \mathbb{E}[F^2]^2$ for all $F$ of degree at most $k$ if each $i$ has
$$ \frac{6}{\sqrt{C}} + \frac{2 \lvert m_i \rvert}{C^{3/4}} \le 2 \qquad \text{and} \qquad \frac{M_i}{C} + \frac{2 \lvert m_i \rvert}{C^{3/4}} \le 1 . $$ {#eq:hypc-biased-conditions}
All the moments below are finite, since each $X_i$ has a finite fourth moment. The proof is by induction on $n$. For $n = 0$, $F$ is a constant $c$ and $\mathbb{E}[F^4] = c^4 = \mathbb{E}[F^2]^2$. For $n \ge 1$ write $F = g + X_n h$, where $g$ and $h$ are multilinear polynomials in $X_1, \dots, X_{n-1}$ of degrees at most $k$ and $k - 1$. If $k = 0$, then $h = 0$ and $F = g$. Let $G = \mathbb{E}[g^2]$ and $H = \mathbb{E}[h^2]$. The variable $X_n$ is independent of $g$ and $h$, and $\mathbb{E}[X_n] = 0$, so $\mathbb{E}[F^2] = G + H$ and
$$ \mathbb{E}[F^4] = \mathbb{E}[g^4] + 6 \, \mathbb{E}[g^2 h^2] + 4 m_n \, \mathbb{E}[g h^3] + M_n \, \mathbb{E}[h^4] . $$
By induction $\mathbb{E}[g^4] \le C^k G^2$ and $\mathbb{E}[h^4] \le C^{k-1} H^2$. The inequality of Cauchy and Schwarz gives $\mathbb{E}[g^2 h^2] \le C^{k - 1/2} G H$. Hölder's inequality with the exponents $4$ and $\frac{4}{3}$ gives $\lvert \mathbb{E}[g h^3] \rvert \le \mathbb{E}[g^4]^{1/4} \, \mathbb{E}[h^4]^{3/4} \le C^{k - 3/4} G^{1/2} H^{3/2}$. With $G^{1/2} H^{3/2} = \sqrt{G H} \cdot H \le \frac{1}{2} (G H + H^2)$,
$$ \frac{\mathbb{E}[F^4]}{C^k} \le G^2 + \Big( \frac{6}{\sqrt{C}} + \frac{2 \lvert m_n \rvert}{C^{3/4}} \Big) G H + \Big( \frac{M_n}{C} + \frac{2 \lvert m_n \rvert}{C^{3/4}} \Big) H^2 \le (G + H)^2 , $$
by @eq:hypc-biased-conditions. This closes the induction.

*Part 2.* Take $C = 9$. With $m_i = 0$ and $M_i \le 9$ the conditions read $2 \le 2$ and $M_i/9 \le 1$.

*Part 1.* Take $C = 9/\lambda$. By @eq:hypc-biased-moments, $2 \lvert m_i \rvert / C^{3/4} \le 2 \lambda^{1/4}/9^{3/4} \le 0.3237$, since $\lambda \le \frac{1}{2}$. Also $6/\sqrt{C} = 2 \sqrt{\lambda} \le \sqrt{2} \le 1.4143$ and $M_i/C \le \frac{1}{9}$. The sums are at most $1.7380 \le 2$ and $0.4349 \le 1$.
:::

For fair bits, part 2 gives @lem:hypc-bonami again, with the same proof. Part 2 also covers a standard Gaussian variable, with $\mathbb{E}[X^4] = 3$, and a uniform variable on $[-\sqrt{3}, \sqrt{3}]$, with $\mathbb{E}[X^4] = \frac{9}{5}$. Chapter 9 uses it in this form. Part 1 gives $18^k$ for fair bits, so it is worse than part 2 there. Its value is for small $\lambda$.

## Noise on biased bits

For a multilinear polynomial $F = \sum_S c_S X^S$ and $\rho \in \mathbb{R}$, let $T_\rho F = \sum_S \rho^{\lvert S \rvert} c_S X^S$. For uniform signs this is the noise operator of @def:nstb-noise-operator. If each $X_i$ takes two values, then each function of $X_1, \dots, X_n$ is a multilinear polynomial, since each function of one such variable is $a + b X_i$.

::: proposition prop:hypc-biased-noise (Hypercontractivity for other variables) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $X_1, \dots, X_n$ be independent real random variables with mean $0$ and variance $1$, each with finitely many values, each value with probability at least $\lambda$. Let $0 \le \rho \le \lambda^{1/4}/2$. Then each real multilinear polynomial $F$ in $X_1, \dots, X_n$ has
$$ \lVert T_\rho F \rVert_4 \le \lVert F \rVert_2 . $$
Also $\lVert T_\rho F \rVert_2 \le \lVert F \rVert_{4/3}$.
:::

::: proof
Induction on $n$. For $n = 0$ both sides are $\lvert F \rvert$. For $n \ge 1$ write $F = g + X_n h$ as before, so $T_\rho F = u + \rho X_n v$ with $u = T_\rho g$ and $v = T_\rho h$. By induction $\mathbb{E}[u^4] \le G^2$ and $\mathbb{E}[v^4] \le H^2$, with $G = \mathbb{E}[g^2]$ and $H = \mathbb{E}[h^2]$. As in the last proof, with $m = \mathbb{E}[X_n^3]$ and $M = \mathbb{E}[X_n^4]$,
$$ \mathbb{E}[(T_\rho F)^4] \le G^2 + \big( 6 \rho^2 + 2 \rho^3 \lvert m \rvert \big) G H + \big( \rho^4 M + 2 \rho^3 \lvert m \rvert \big) H^2 . $$
By @eq:hypc-biased-moments and $\rho \le \lambda^{1/4}/2$, we get $6 \rho^2 \le \frac{3}{2} \sqrt{\lambda} \le 1.0607$, $2 \rho^3 \lvert m \rvert \le \frac{1}{4} \lambda^{3/4} \lambda^{-1/2} \le 0.2103$ and $\rho^4 M \le \frac{1}{16}$. The two brackets are at most $1.2710 \le 2$ and $0.2728 \le 1$. So $\mathbb{E}[(T_\rho F)^4] \le (G + H)^2 = \lVert F \rVert_2^4$.

For the second bound let $T_\rho F \ne 0$. The products $X^S$ are orthonormal, so $\lVert T_\rho F \rVert_2^2 = \mathbb{E}[F \cdot T_\rho T_\rho F]$. By Hölder's inequality and the first bound this is at most $\lVert F \rVert_{4/3} \lVert T_\rho T_\rho F \rVert_4 \le \lVert F \rVert_{4/3} \lVert T_\rho F \rVert_2$. Divide by $\lVert T_\rho F \rVert_2$.
:::

The value $\lambda^{1/4}/2$ is not the best one. Let $0 < \lambda < \frac{1}{2}$ and $q > 2$. Consider all $X$ with mean $0$ and finitely many values, each with probability at least $\lambda$. The book of O'Donnell states the largest $\rho$ for which $\lVert a + \rho b X \rVert_q \le \lVert a + b X \rVert_2$ holds for all these $X$ and all real $a, b$ [@odonnell2014, Theorem 10.18]. It is $\rho = \sqrt{\sinh(u/q)/\sinh(u/q')}$ with $e^{-u} = \lambda/(1 - \lambda)$. Already the $X$ with two values allow no larger $\rho$. The book credits it to Latała and Oleszkiewicz for two values and to Wolff in general, and its Exercise 10.3 carries such a bound over to $n$ variables. For $q = 4$ and $\lambda = 0.01$ this gives $\rho \approx 0.3008$, against $0.1581$ here. As $\lambda \to \frac{1}{2}$ it tends to $1/\sqrt{3}$, the value of @thm:hypc-two-four. As $\lambda \to 0$ it is close to $\lambda^{1/4}$. So the simple value of @prop:hypc-biased-noise has the right order, and this order is what Chapter 8 needs.

The chapter now has its tools: bounds on the norms of real functions of low degree, and of $T_\rho f$. They do not yet say anything about the influences of a Boolean $f$. Chapter 7 applies them to the derivatives $D_i f$ and proves the theorems of Kahn, Kalai and Linial and of Friedgut.

::: check chk:hypc-biased

1. Compute $\mathbb{E}[X^3]$ and $\mathbb{E}[X^4]$ for the bit $X$ of the start of this section with $p = 0.1$. Does part 2 of @prop:hypc-biased apply to it?
2. Where does the proof of @prop:hypc-biased use $\mathbb{E}[X_n] = 0$?
3. Which $\rho$ does @prop:hypc-biased-noise give for $\lambda = 0.01$, and what bound on $\mathbb{E}[F^4]$ does it give for $F$ of degree $k$?
:::
