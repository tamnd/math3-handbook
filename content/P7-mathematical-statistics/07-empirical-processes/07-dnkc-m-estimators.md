---
title: M-estimators again
---

Section 5.7 gave the limit law of the median from the convexity of its criterion. A bound for the empirical process on small balls replaces the convexity. From now on $F$ is an envelope again.

::: theorem thm:dnkc-lipschitz (Limit laws for Lipschitz criteria) {lean="none: it rests on chaining, which Mathlib does not have"}
Let $\Theta \subseteq \mathbb{R}^k$ contain the ball $\lvert \theta - \theta_0 \rvert \le \delta_0$ with $\delta_0 > 0$, and let $m_\theta$ be measurable functions with $P \lvert m_\theta \rvert < \infty$ for $\theta$ in this ball. Suppose the following.

1. There is $L \ge 0$ with $P L^2 < \infty$ and $\lvert m_\theta - m_{\theta'} \rvert \le L \, \lvert \theta - \theta' \rvert$ for all $\theta, \theta'$ in the ball.
2. There is $\dot m : S \to \mathbb{R}^k$ with $P \lvert \dot m \rvert^2 < \infty$ and $\lVert m_\theta - m_{\theta_0} - (\theta - \theta_0)^{\mathsf T} \dot m \rVert_{P,2} = o(\lvert \theta - \theta_0 \rvert)$ for $\theta \to \theta_0$.
3. There is a symmetric positive definite matrix $V$ with $P m_\theta = P m_{\theta_0} - \frac12 (\theta - \theta_0)^{\mathsf T} V (\theta - \theta_0) + o(\lvert \theta - \theta_0 \rvert^2)$.
4. $\hat\theta_n \to \theta_0$ in probability, and $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - o_P(1/n)$ with the supremum over the ball.

Then $\sqrt n \, (\hat\theta_n - \theta_0) = V^{-1} G_n \dot m + o_P(1)$, and so
$$ \sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N \big( 0, \, V^{-1} P(\dot m \dot m^{\mathsf T}) \, V^{-1} \big) . $$ {#eq:dnkc-lipschitz-law}
:::

Condition 2 asks for a derivative in the mean square. The function $\theta \mapsto m_\theta(x)$ may have a corner that depends on $x$.

::: proof
Conditions 2 and 3 give $P \dot m = 0$. If $P L^2 = 0$, then $P m_\theta$ is constant near $\theta_0$, against condition 3. So $P L^2 > 0$.

*Step 1: small balls.* For $0 < \delta \le \delta_0$ let $\mathcal{M}_\delta$ hold the functions $m_\theta - m_{\theta_0}$ with $\lvert \theta - \theta_0 \rvert \le \delta$. It has the envelope $\delta L$ and follows the rule for suprema. A net of the ball with the radius $\varepsilon \delta$ gives by condition 1 a net of $\mathcal{M}_\delta$ with the radius $\varepsilon \lVert \delta L \rVert_{Q,2}$ for every $Q$. So by @prop:rmn-volume
$$ N \big( \mathcal{M}_\delta, L_2(Q), \varepsilon \lVert \delta L \rVert_{Q,2} \big) \le (3/\varepsilon)^k , \qquad 0 < \varepsilon \le 1 . $$ {#eq:dnkc-ball-covering}
Hence the functions $J$ of all these classes have one bound $\bar J$ with $\bar J(a) \to 0$ for $a \to 0$, and by @eq:dnkc-size there is a constant $C$ with
$$ E \sup_{\lvert \theta - \theta_0 \rvert \le \delta} \lvert G_n(m_\theta - m_{\theta_0}) \rvert \le C \delta \qquad \text{for all } n \text{ and } \delta \le \delta_0 . $$ {#eq:dnkc-ball}

*Step 2: the rate.* By condition 3 there are $c > 0$ and $\delta_1 \le \delta_0$ with $P(m_\theta - m_{\theta_0}) \le - c \lvert \theta - \theta_0 \rvert^2$ for $\lvert \theta - \theta_0 \rvert \le \delta_1$. We cut this ball into the shells $2^{j-1} < \sqrt n \, \lvert \theta - \theta_0 \rvert \le 2^j$. Suppose that $\hat\theta_n$ lies in shell $j$ and that the error in condition 4 is at most $\frac1n$. Then
$$ - \tfrac1n \le P_n (m_{\hat\theta_n} - m_{\theta_0}) \le - c \, \frac{4^{j-1}}{n} + \frac1{\sqrt n} \, G_n (m_{\hat\theta_n} - m_{\theta_0}) . $$
If $c \, 4^{j-1} \ge 2$, then $G_n(m_{\hat\theta_n} - m_{\theta_0}) \ge c \, 4^{j-1} / (2 \sqrt n)$. By Markov's inequality and @eq:dnkc-ball with $\delta = 2^j / \sqrt n$ (or $\delta_1$, if this is less) the chance of this is at most
$$ \frac{C \, 2^j}{\sqrt n} \cdot \frac{2 \sqrt n}{c \, 4^{j-1}} = \frac{8 C}{c} \, 2^{-j} . $$
The sum over $j > j_0$ is $\frac{8C}{c} 2^{-j_0}$, for every $n$. With condition 4 we get $\hat h_n = \sqrt n \, (\hat\theta_n - \theta_0) = O_P(1)$.

*Step 3: the process is linear.* For $R > 0$ and $\lvert h \rvert \le R$ let
$$ Z_n(h) = G_n \big( \sqrt n \, ( m_{\theta_0 + h/\sqrt n} - m_{\theta_0} ) \big) - h^{\mathsf T} G_n \dot m . $$
We show that $\sup_{\lvert h \rvert \le R} \lvert Z_n(h) \rvert \to 0$ in probability. For one $h$ the variance of $Z_n(h)$ goes to $0$ by condition 2. The functions in the first term form the class $\sqrt n \, \mathcal{M}_{R/\sqrt n}$ with the envelope $R L$, and two of them with $\lvert h - h' \rvert \le \eta$ differ by at most $\eta L = \frac\eta R \cdot R L$. So @lem:dnkc-maximal gives
$$ E \sup_{\lvert h - h' \rvert \le \eta} \lvert Z_n(h) - Z_n(h') \rvert \le 52 \, \bar J(\eta/R) \, R \, \lVert L \rVert_{P,2} + \eta \, E \lvert G_n \dot m \rvert . $$
Here $E \lvert G_n \dot m \rvert \le (P \lvert \dot m \rvert^2)^{1/2}$. The bound does not depend on $n$ and goes to $0$ with $\eta$. Compare $h$ with a finite net of the ball with the radius $\eta$, let $n \to \infty$ and then $\eta \to 0$.

*Step 4: the highest point.* Let $U_n = G_n \dot m$. By condition 3 and Step 3, uniformly in $\lvert h \rvert \le R$,
$$ n P_n ( m_{\theta_0 + h/\sqrt n} - m_{\theta_0} ) = h^{\mathsf T} U_n - \tfrac12 h^{\mathsf T} V h + o_P(1) . $$ {#eq:dnkc-quadratic}
The right side without the error is $\frac12 h_n^{\mathsf T} V h_n - \frac12 (h - h_n)^{\mathsf T} V (h - h_n)$ with $h_n = V^{-1} U_n$. Both $\hat h_n$ and $h_n$ are $O_P(1)$, so with a chance near $1$ they lie in the ball for a large $R$. There the left side at $\hat h_n$ is at least the one at $h_n$ minus $o_P(1)$. So $(\hat h_n - h_n)^{\mathsf T} V (\hat h_n - h_n) = o_P(1)$, and $\hat h_n - h_n = o_P(1)$. By @thm:lind-multivariate $U_n \Rightarrow N(0, P \dot m \dot m^{\mathsf T})$.
:::

Step 2 uses less than condition 4: it is enough that $P_n m_{\hat\theta_n} \ge P_n m_{\theta_0} - O_P(1/n)$. The limit law needs the comparison with every point of the ball.

::: example ex:dnkc-lipschitz (Three criteria with corners)
Condition 2 holds by dominated convergence if $\theta \mapsto m_\theta(x)$ has the derivative $\dot m(x)$ at $\theta_0$ for almost all $x$.

1. *Median.* Let $m_\theta(x) = \lvert x \rvert - \lvert x - \theta \rvert$, and let the distribution function of the data have a derivative $f(\theta_0) > 0$ at the median $\theta_0$. Then $L = 1$, $\dot m = \operatorname{sgn}(x - \theta_0)$ and $V = 2 f(\theta_0)$.
2. *Huber's criterion* with the cut $k$. Here $L = k$, and $\dot m$ is $x - \theta_0$ clipped at $-k$ and $k$. If the points $\theta_0 \pm k$ have no mass, then $V = P(\lvert X - \theta_0 \rvert < k)$, which must be positive.
3. *Absolute errors.* Let $Y = z^{\mathsf T} \beta_0 + e$ with independent random $z$ and $e$, where $E \lvert z \rvert^2 < \infty$ and $E z z^{\mathsf T}$ is invertible. Let the law of $e$ have the median $0$ and a distribution function with a derivative $f(0) > 0$ at $0$. For $m_\beta = \lvert Y \rvert - \lvert Y - z^{\mathsf T} \beta \rvert$ we get $L = \lvert z \rvert$, $\dot m = z \operatorname{sgn}(e)$ and $V = 2 f(0) \, E z z^{\mathsf T}$. Condition 3 follows by dominated convergence, since $E( \lvert e - s \rvert - \lvert e \rvert ) \le C s^2$ for all $s$.
:::

The three criteria are concave, so Section 5.7 covers them too. The next one is not concave, so here the theorem gives something new.

::: example ex:dnkc-cut-criterion (A distance with a cut)
Let $m_\theta(x) = - \min(\lvert x - \theta \rvert, c)$. A value farther away than $c$ has no influence on where the maximum is. Let the data have a continuous density $f$ that is symmetric about $0$ and falls strictly on $[0, \infty)$. Then $P m_\theta = - \int_0^c P(\lvert X - \theta \rvert > t) \, dt$ has its unique maximum at $0$ and goes to $-c$ for $\lvert \theta \rvert \to \infty$, so the maximum is separated. The class of all $m_\theta$ has finitely many brackets: $\lvert m_\theta - m_{\theta'} \rvert \le \lvert \theta - \theta' \rvert$, and for $\lvert \theta \rvert > A$ all $m_\theta$ are $-c$ on $[c - A, A - c]$. So by @thm:dnkc-gc-bracketing and @thm:mzes-argmax the estimator is consistent. Conditions 1 to 3 hold with $L = 1$, $\dot m = \operatorname{sgn}(x) \mathbf{1}\{\lvert x \rvert < c\}$ and $V = 2 (f(0) - f(c))$. The variance of the limit law is
$$ \frac{P(\lvert X \rvert < c)}{4 \, (f(0) - f(c))^2} . $$
For $N(0, 1)$ and $c = 2$ this is $0.9545 / 0.6899^2 = 2.005$. The median has $\pi/2 = 1.571$.
:::

::: check chk:dnkc-m-estimators
1. Which step of the proof fails if we know only that $P L < \infty$?
2. In @ex:dnkc-cut-criterion let $f$ be the uniform density on $[-3, 3]$ and $c = 2$. Which condition fails?
3. Let $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - \frac1n$. What does the proof still give?
:::
