---
title: Lattice rules
---

The rules so far have errors of order $(\log n)^d/n$ for all functions of bounded variation. For periodic functions there is a second family of point sets with an exact error formula. The points are the multiples of one vector modulo 1, and the error is a sum of Fourier coefficients over a lattice.

## Rank-1 lattices

::: definition def:qmcd-rank-one-lattice (Rank-1 lattice rule) {lean="none: not in Mathlib"}
Let $n \ge 2$ and $z \in \{1, \dots, n - 1\}^d$. The **rank-1 lattice rule** with $n$ points and the generating vector $z$ is the rule $Q_n$ with the points

$$ x_k = \Big\{ \frac{k z}{n} \Big\} , \qquad k = 0, 1, \dots, n - 1 , $$

where $\{y\}$ takes the fractional part of each coordinate of $y$.
:::

The points are the multiples of $x_1 = z/n$ in the torus $[0, 1)^d$, so they form a group under addition modulo 1. In $d = 2$ the Fibonacci lattices are a good choice: with the Fibonacci numbers $F_k$, take $n = F_k$ and $z = (1, F_{k-1})$. @fig:qmcd-lattice shows the lattice with $n = 55$ and $z = (1, 34)$.

For an integrable $f$ on $[0, 1]^d$ and $h \in \mathbb{Z}^d$, the Fourier coefficient is $\hat{f}(h) = \int_{[0,1]^d} f(x) e^{-2 \pi i h \cdot x} \, dx$, with $h \cdot x = h_1 x_1 + \dots + h_d x_d$. In $e^{2 \pi i h \cdot x}$, here and in @sec:qmcd-randomized, the letter $\pi$ is the number $3.14159\ldots$, not the uniform law.

::: proposition prop:qmcd-character-sum (Character sum) {lean="none: not in Mathlib; the case d = 1 is in Math3/C13/Ch05QuasiMonteCarlo.lean, from geom_sum_eq"}
For $h \in \mathbb{Z}^d$,

$$ \frac{1}{n} \sum_{k=0}^{n-1} e^{2 \pi i k \, h \cdot z/n} = \begin{cases} 1 & \text{if } h \cdot z \equiv 0 \pmod{n} , \\ 0 & \text{otherwise.} \end{cases} $$
:::

::: proof
Let $w = e^{2 \pi i \, h \cdot z/n}$. The sum is $\frac{1}{n} \sum_{k<n} w^k$. If $n$ divides $h \cdot z$, then $w = 1$ and the sum is $1$. If not, then $w \ne 1$, since $e^{2 \pi i y} = 1$ only for $y \in \mathbb{Z}$. But $w^n = e^{2 \pi i \, h \cdot z} = 1$, so $\sum_{k<n} w^k = (w^n - 1)/(w - 1) = 0$.
:::

Since $e^{2 \pi i h \cdot \{y\}} = e^{2 \pi i h \cdot y}$ for integer $h$, the sum is also the rule $Q_n$ applied to the function $e^{2 \pi i h \cdot x}$. So the rule integrates this function exactly, unless $h$ lies in the set

$$ L^\perp = \{ h \in \mathbb{Z}^d : h \cdot z \equiv 0 \pmod{n} \} , $$

without $h = 0$. We call $L^\perp$ the dual lattice of the rule.

::: proposition prop:qmcd-lattice-error (Error of a lattice rule) {lean="none: not in Mathlib"}
Let $f(x) = \sum_{h \in \mathbb{Z}^d} \hat{f}(h) e^{2 \pi i h \cdot x}$ for all $x \in [0, 1]^d$, with $\sum_h \lvert \hat{f}(h) \rvert < \infty$. Then the rank-1 lattice rule has the error

$$ Q_n(f) - \pi(f) = \sum_{h \in L^\perp \setminus \{0\}} \hat{f}(h) . $$
:::

::: proof
The series converges absolutely and uniformly, so we may integrate it term by term. Since $\int_{[0,1]^d} e^{2 \pi i h \cdot x} \, dx$ is $1$ for $h = 0$ and $0$ otherwise, $\pi(f) = \hat{f}(0)$. The rule is a finite sum, so

$$ Q_n(f) = \sum_{h \in \mathbb{Z}^d} \hat{f}(h) \, \frac{1}{n} \sum_{k=0}^{n-1} e^{2 \pi i k \, h \cdot z/n} = \sum_{h \in L^\perp} \hat{f}(h) , $$

by @prop:qmcd-character-sum. Subtract $\hat{f}(0)$.
:::

So the lattice is good when $L^\perp$ has no small nonzero vectors, since for a smooth $f$ the coefficients $\hat{f}(h)$ are large only for small $h$. A classical measure in $d = 2$ is the Zaremba index $\rho = \min \{ \max(1, \lvert h_1 \rvert) \max(1, \lvert h_2 \rvert) : h \in L^\perp \setminus \{0\} \}$ [@zaremba1968]. For $n = 55$ and $z = (1, 34)$, the vector $(21, 1)$ is in $L^\perp$, since $21 + 34 = 55$, and the program finds $\rho = 21$. Other short dual vectors are $(8, 3)$, $(3, 8)$ and $(-5, 5)$, with products $24$, $24$ and $25$. For the bad vector $z = (1, 1)$, all 55 points lie on the diagonal, $(-1, 1) \in L^\perp$ and $\rho = 1$.

::: figure fig:qmcd-lattice {fig=c13-qmcd-lattice width=0.85}
Left: the Fibonacci lattice with $n = 55$ and $z = (1, 34)$. Right: the dual lattice $L^\perp$ in the window $[-25, 25]^2$, with the origin hollow. The shortest dual vectors have entries far from 0 in both coordinates, so the rule integrates all low frequencies exactly.
:::

## The weighted Korobov space

To compare generating vectors we need a class of functions and its worst error. We use the weighted Korobov space of Dick, Kuo and Sloan [@dick2013, Section 5.8], with product weights. Let $\alpha > 1/2$ be the smoothness and $\gamma_1 \ge \gamma_2 \ge \dots > 0$ the weights. For $h \in \mathbb{Z}^d$ let

$$ r(h) = \prod_{j : h_j \ne 0} \frac{\lvert h_j \rvert^{2\alpha}}{\gamma_j} , $$

with $r(0) = 1$. The space $H$ holds the functions $f = \sum_h \hat{f}(h) e^{2 \pi i h \cdot x}$ with $\lVert f \rVert^2 = \sum_h r(h) \lvert \hat{f}(h) \rvert^2 < \infty$. A small $\gamma_j$ makes the dependence of $f$ on $x_j$ expensive, so the functions of $H$ with norm at most $1$ depend only a little on $x_j$. For an integer $\alpha$ the norm controls $\alpha$ derivatives in each coordinate.

The worst-case error of the rule is $e_n(z) = \sup \{ \lvert Q_n(f) - \pi(f) \rvert : \lVert f \rVert \le 1 \}$. By @prop:qmcd-lattice-error and the inequality of Cauchy and Schwarz,

$$ \Big\lvert \sum_{h \in L^\perp \setminus 0} \hat{f}(h) \Big\rvert \le \Big( \sum_h r(h) \lvert \hat{f}(h) \rvert^2 \Big)^{1/2} \Big( \sum_{h \in L^\perp \setminus 0} \frac{1}{r(h)} \Big)^{1/2} . $$

The same inequality with all $h$ shows $\sum_h \lvert \hat{f}(h) \rvert < \infty$, since $\sum_h 1/r(h) = \prod_j (1 + 2 \zeta(2\alpha) \gamma_j)$ is finite; here $\zeta(t) = \sum_{k \ge 1} k^{-t}$ for $t > 1$. Equality holds for $\hat{f}(h) = c/r(h)$ on $L^\perp \setminus 0$ and $\hat{f} = 0$ elsewhere. So

$$ e_n^2(z) = \sum_{h \in L^\perp \setminus 0} \frac{1}{r(h)} = -1 + \frac{1}{n} \sum_{k=0}^{n-1} \prod_{j=1}^d \Big( 1 + \gamma_j \sum_{h \ne 0} \frac{e^{2 \pi i h k z_j/n}}{\lvert h \rvert^{2\alpha}} \Big) , \tag{1} $$

where the second form expands the product and uses @prop:qmcd-character-sum [@dick2013, Section 5.8]. For $\alpha = 1$ the inner sum has a closed form [@dick2013, (5.6), (5.7)]:

$$ \omega(x) = \sum_{h \ne 0} \frac{e^{2 \pi i h x}}{h^2} = 12 \, \zeta(2) \Big( x^2 - x + \frac{1}{6} \Big) , \qquad 0 \le x \le 1 . $$

So (1) costs $O(nd)$ operations for $\alpha = 1$. The function $f^\star(x) = \prod_j (1 + \gamma_j \omega(x_j))$ has $\hat{f^\star}(h) = 1/r(h)$, so the error of the rule on $f^\star$ is exactly $e_n^2(z)$, and the program checks (1) this way. For $n = 55$, $\alpha = 1$ and $\gamma_1 = \gamma_2 = 1$, it finds $e_n^2 = 0.038148$ for $z = (1, 34)$ and $e_n^2 = 2.173976$ for $z = (1, 1)$.

## The component-by-component construction

There are $(n - 1)^d$ generating vectors, far too many to search. The next construction chooses one coordinate at a time.

::: definition def:qmcd-cbc (Component-by-component construction) {lean="none: not in Mathlib"}
The **component-by-component construction** sets $z_1 = 1$. For $s = 2, \dots, d$ it keeps $z_1, \dots, z_{s-1}$ and chooses $z_s \in \{1, \dots, n - 1\}$ that minimizes the squared worst-case error $e_{n,s}^2(z_1, \dots, z_s)$ of the rule in the first $s$ coordinates.
:::

By (1), one step costs $O(n^2)$ operations, if the products over the earlier coordinates are stored, so the whole construction costs $O(d n^2)$. A fast version with the fast Fourier transform costs $O(d n \log n)$ [@dick2013, Section 5.5]. The next theorem is the case of prime $n$ and product weights of [@dick2013, Theorem 5.12].

::: theorem thm:qmcd-cbc (Error bound of the CBC construction) {lean="none: not in Mathlib"}
Let $n$ be prime, $\alpha > 1/2$, and let $z$ come from the component-by-component construction. Then for each $s \le d$ and each $\lambda \in (1/(2\alpha), 1]$,

$$ e_{n,s}^2(z_1, \dots, z_s) \le \Big( \frac{1}{n - 1} \Big( \prod_{j=1}^s \big( 1 + 2 \zeta(2\alpha\lambda) \gamma_j^\lambda \big) - 1 \Big) \Big)^{1/\lambda} . $$
:::

::: proof
*Plan.* Use induction on $s$. The new coordinate adds a term $\theta(z_s)$ to the squared error, and the chosen $z_s$ makes it smallest, so $\theta(z_s)^\lambda$ is at most its mean over all $z_s$. Bound the mean with the character sum, splitting the frequencies $h_s$ into multiples of $n$ and the rest; for prime $n$ the rest is spread evenly over the residues. The inequality $(\sum_k c_k)^\lambda \le \sum_k c_k^\lambda$ for $c_k \ge 0$ and $\lambda \le 1$ turns the sums into the stated form.

We use the inequality $(\sum_k c_k)^\lambda \le \sum_k c_k^\lambda$ for $c_k \ge 0$ and $\lambda \in (0, 1]$. It holds because both sides are homogeneous of degree $\lambda$, and for $\sum_k c_k = 1$ each $c_k \le 1$ gives $c_k^\lambda \ge c_k$. For $u \subseteq \{1, \dots, s\}$ write $\gamma_u = \prod_{j \in u} \gamma_j$ and $\kappa = 2 \zeta(2 \alpha \lambda)$, which is finite since $2\alpha\lambda > 1$. Expanding $r(h)$ by the set $u$ of nonzero coordinates of $h$, the first form of (1) reads

$$ e_{n,s}^2 = \sum_{\emptyset \ne u \subseteq \{1, \dots, s\}} \gamma_u \sum_{h \in (\mathbb{Z} \setminus 0)^u, \, h \cdot z_u \equiv 0} \ \prod_{j \in u} \lvert h_j \rvert^{-2\alpha} , $$

where $h \cdot z_u = \sum_{j \in u} h_j z_j$ and $\equiv$ is modulo $n$. The claim is $e_{n,s}^{2\lambda} \le \frac{1}{n-1} \sum_{\emptyset \ne u \subseteq \{1, \dots, s\}} \gamma_u^\lambda \kappa^{\lvert u \rvert}$, which is the theorem, since the sum is $\prod_{j \le s} (1 + \kappa \gamma_j^\lambda) - 1$.

*Case $s = 1$.* Here $z_1 = 1$, and $h_1 \equiv 0$ means $h_1 = mn$ with $m \ne 0$. So $e_{n,1}^2 = \gamma_1 \cdot 2\zeta(2\alpha) n^{-2\alpha}$. By the inequality, $(2 \zeta(2\alpha))^\lambda = (\sum_{h \ne 0} \lvert h \rvert^{-2\alpha})^\lambda \le \kappa$, and $n^{2\alpha\lambda} > n > n - 1$. So $e_{n,1}^{2\lambda} \le \gamma_1^\lambda \kappa/(n - 1)$.

*Step from $s - 1$ to $s$.* Split the sum over $u$ by whether $s \in u$: $e_{n,s}^2 = e_{n,s-1}^2 + \theta(z_s)$, where for $s \in u$ we write $v = u \setminus \{s\}$ and

$$ \theta(z_s) = \sum_{s \in u} \gamma_u \sum_{h_s \ne 0} \lvert h_s \rvert^{-2\alpha} \, T_v(-h_s z_s) , \qquad T_v(c) = \sum_{h \in (\mathbb{Z} \setminus 0)^v, \, h \cdot z_v \equiv c} \ \prod_{j \in v} \lvert h_j \rvert^{-2\alpha} . $$

For $v = \emptyset$, $T_\emptyset(c)$ is $1$ if $c \equiv 0$ and $0$ otherwise. The construction minimizes $e_{n,s}^2$, so it minimizes $\theta$. The minimum is at most the mean, so, with the inequality applied to all terms of $\theta$,

$$ \theta(z_s)^\lambda \le \frac{1}{n-1} \sum_{y=1}^{n-1} \theta(y)^\lambda \le \sum_{s \in u} \gamma_u^\lambda \sum_{h_s \ne 0} \lvert h_s \rvert^{-2\alpha\lambda} \, \frac{1}{n-1} \sum_{y=1}^{n-1} T_v^{(\lambda)}(-h_s y) , $$

where $T_v^{(\lambda)}$ is $T_v$ with $2\alpha$ replaced by $2\alpha\lambda$. Now split $h_s$.

- If $n$ divides $h_s$, then $T_v^{(\lambda)}(-h_s y) = T_v^{(\lambda)}(0)$ for all $y$, and $\sum_{h_s = mn, \, m \ne 0} \lvert h_s \rvert^{-2\alpha\lambda} = \kappa n^{-2\alpha\lambda} \le \kappa/(n - 1)$.
- If $n$ does not divide $h_s$, then $y \mapsto -h_s y$ is a bijection of the nonzero residues modulo $n$, because $n$ is prime. So the mean over $y$ is $\frac{1}{n-1} \sum_{c=1}^{n-1} T_v^{(\lambda)}(c)$, and the sum over these $h_s$ of $\lvert h_s \rvert^{-2\alpha\lambda}$ is at most $\kappa$.

Both parts together give at most $\frac{\kappa}{n-1} \sum_{c=0}^{n-1} T_v^{(\lambda)}(c)$. The last sum runs over all $h \in (\mathbb{Z} \setminus 0)^v$ with no condition, so it is $\kappa^{\lvert v \rvert}$. Hence $\theta(z_s)^\lambda \le \frac{1}{n-1} \sum_{s \in u} \gamma_u^\lambda \kappa^{\lvert u \rvert}$. Last, by the inequality and the induction hypothesis,

$$ e_{n,s}^{2\lambda} \le e_{n,s-1}^{2\lambda} + \theta(z_s)^\lambda \le \frac{1}{n-1} \sum_{\emptyset \ne u \subseteq \{1, \dots, s-1\}} \gamma_u^\lambda \kappa^{\lvert u \rvert} + \frac{1}{n-1} \sum_{s \in u \subseteq \{1, \dots, s\}} \gamma_u^\lambda \kappa^{\lvert u \rvert} . $$

The two sums together run over all nonempty $u \subseteq \{1, \dots, s\}$, which is the claim for $s$.
:::

Take $\lambda$ close to $1/(2\alpha)$. Then the bound is of order $n^{-1/\lambda}$, close to $n^{-2\alpha}$ for $e_n^2$ and to $n^{-\alpha}$ for $e_n$. The constant does not depend on $d$ when $\sum_j \gamma_j^\lambda < \infty$, since then the product converges as $d \to \infty$. This is the first result in this chapter whose error bound does not grow with the dimension.

## A CBC vector for 31 points

Take $n = 31$, $d = 4$, $\alpha = 1$ and $\gamma_j = 1/j^2$. The program runs the construction and finds $z = (1, 12, 7, 5)$, with

| $s$ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $z_s$ | 1 | 12 | 7 | 5 |
| $e_{31,s}^2$ | $0.003423$ | $0.029596$ | $0.080526$ | $0.127999$ |

For $s = 1$ the value is $2 \zeta(2)/31^2$, as in the proof. The bound of @thm:qmcd-cbc for $s = 4$ is smallest at $\lambda = 1$ among the grid $\lambda = 0.501, \dots, 1$, where it is $0.395705$. A full search over all $30^3 = 27000$ vectors with $z_1 = 1$ finds the same smallest value $0.127999$. The vector $(1, 19, 7, 26)$ attains it too; it differs from the CBC vector by $z_j \mapsto n - z_j$ in two coordinates, which keeps the error, since $\omega(1 - x) = \omega(x)$.

::: pitfall pit:qmcd-lattice-periodic (Lattice rules want periodic integrands)
The error formula needs an absolutely convergent Fourier series. A smooth $f$ with $f(x) \ne f(x + e_j)$ on the faces of the cube has coefficients that decay only like $1/\lvert h_j \rvert$, and the rule loses its high order. Make $f$ periodic first, for example by the change of variables of [@dick2013, Section 5.10], or use the random shift of @sec:qmcd-randomized. For nonperiodic $f$ with square-integrable mixed first derivatives, a randomly shifted CBC lattice rule has a mean square error of order close to $n^{-2}$ [@dick2013, Theorem 5.8].
:::

::: check chk:qmcd-lattice

1. List the points of the lattice rule with $n = 5$ and $z = (1, 2)$, and find a nonzero $h \in L^\perp$ with small entries.
2. Why does the rule with $z = (1, 1)$ integrate the real part of $e^{2 \pi i (x_1 - x_2)}$ wrongly?
3. In the proof of @thm:qmcd-cbc, where does the assumption that $n$ is prime enter?
:::
