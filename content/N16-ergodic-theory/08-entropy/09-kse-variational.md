---
title: The variational principle
---

Let $X$ be a compact metric space and $T : X \to X$ continuous. Then $T$ has two kinds of entropy. The [[topological-entropy|topological entropy]] $h(T)$ of @def:chao-entropy counts orbits and needs no measure. For each $\mu \in M(X, T)$ there is the number $h_\mu(T)$. It may be much smaller than $h(T)$, since a measure can neglect most of the orbits.

Recall that $s(n, \varepsilon)$ is the largest size of an $(n, \varepsilon)$-separated set $E$: for two points $x \neq y$ of $E$ there is a $j < n$ with $d(T^j x, T^j y) \ge \varepsilon$. The upper limit of $\frac1n \log s(n, \varepsilon)$ for $n \to \infty$ increases to $h(T)$ as $\varepsilon \to 0$.

::: theorem thm:kse-variational (Variational principle)
Let $T : X \to X$ be a continuous map of a compact metric space. Then
$$ h(T) = \sup \{ h_\mu(T) : \mu \in M(X, T) \} . $$ {#eq:kse-variational}
This is the **variational principle for entropy**.
:::

::: proof
*No measure has more entropy than $h(T)$.* Let $\mu \in M(X, T)$ and let $\xi = \{ A_1, \dots, A_k \}$ be a finite partition into Borel sets. By @thm:rmk-regular there are compact sets $K_i \subseteq A_i$ such that $K_0 = X \setminus (K_1 \cup \dots \cup K_k)$ has $\mu(K_0) \log k \le 1$. Let $\eta = \{ K_0, K_1, \dots, K_k \}$. The cell $K_i$ with $i \ge 1$ lies in $A_i$, so only $K_0$ contributes to $H(\xi \mid \eta)$. By part 1 of @thm:kse-entropy-rules this entropy is at most $\mu(K_0) \log k \le 1$.

The sets $U_i = K_0 \cup K_i$ with $1 \le i \le k$ are open, since their complements are unions of finitely many compact sets. They cover $X$. Let $\varepsilon$ be a Lebesgue number of this cover (@thm:cpt-lebesgue-number): each open ball of radius $\varepsilon$ lies in one of the $U_i$, so it meets at most two cells of $\eta$. Let $E$ be an $(n, \varepsilon)$-separated set of the size $s(n, \varepsilon)$. Since $E$ cannot be made larger, for each $x$ there is a $y \in E$ with $d(T^j x, T^j y) < \varepsilon$ for all $j < n$. For a fixed $y$ these points $x$ lie in at most $2^n$ cells of $\eta_0^{n-1}$. So $\eta_0^{n-1}$ has at most $2^n s(n, \varepsilon)$ nonempty cells, and
$$ h_\mu(T, \xi) \le h_\mu(T, \eta) + 1 \le \log 2 + h(T) + 1 . $$ {#eq:kse-goodwyn}
Hence $h_\mu(T) \le h(T) + \log 2 + 1$ for each map $T$ and each $\mu \in M(X, T)$. Use this for $T^m$. An $(n, \varepsilon)$-separated set for $T^m$ is $(mn, \varepsilon)$-separated for $T$, so $h(T^m) \le m \, h(T)$. With part 1 of @prop:kse-rules, $m \, h_\mu(T) = h_\mu(T^m) \le m \, h(T) + \log 2 + 1$. Divide by $m$ and let $m \to \infty$.

*Some measures come close to $h(T)$.* Let $\varepsilon > 0$. We find a $\mu \in M(X, T)$ with $h_\mu(T) \ge \limsup_n \frac1n \log s(n, \varepsilon)$, and this is enough. Let $E_n$ be an $(n, \varepsilon)$-separated set of the size $s(n, \varepsilon)$. Let $\nu_n$ give each point of $E_n$ the same mass, and let
$$ \mu_n = \frac1n \sum_{i=0}^{n-1} T^i_* \nu_n . $$ {#eq:kse-misiurewicz-measure}
Choose integers $n_1 < n_2 < \dots$ such that $\frac1n \log s(n, \varepsilon)$ tends to its upper limit along them, and such that $\mu_{n_l}$ converges weakly to a probability $\mu$. This is possible by @thm:wconv-prokhorov. For $f \in C(X)$ the integrals of $f \circ T$ and of $f$ for $\mu_n$ differ by at most $\frac2n \lVert f \rVert_\infty$. So $\mu$ is invariant (@prop:uqe-integrals).

Next we need a finite partition $\xi$ into sets of a diameter below $\varepsilon$ whose boundaries are null sets for $\mu$. For a point $x$ the boundary of the ball of radius $t$ lies in the sphere $\{ d(x, \cdot) = t \}$. These spheres are disjoint, so only countably many of them have positive measure. Choose for each $x$ a radius $t < \frac\varepsilon2$ whose sphere has the measure $0$. Finitely many of these balls cover $X$, and we make them disjoint by taking away from each the earlier ones. Let $\xi$ have $k$ cells.

Two points in one cell of $\xi_0^{n-1}$ have a distance below $\varepsilon$ at all times $j < n$. So a cell contains at most one point of $E_n$, and $H_{\nu_n}(\xi_0^{n-1}) = \log s(n, \varepsilon)$. The index says for which measure we take the entropy.

Fix $q \ge 1$ and let $n > q$. For each $i$ with $0 \le i < q$ cover the times $0, \dots, n - 1$ by blocks of length $q$ that start at $i, i + q, i + 2q, \dots$ and lie in $[0, n)$. At most $2q$ times remain, and each of them adds at most $\log k$. By @eq:kse-subadditive
$$ \log s(n, \varepsilon) = H_{\nu_n}(\xi_0^{n-1}) \le \sum_{r} H_{\nu_n}\big( T^{-(i + rq)} \xi_0^{q-1} \big) + 2q \log k , $$
where the sum runs over the blocks (@fig:kse-tiling). The entropy of $T^{-p}\xi_0^{q-1}$ for $\nu_n$ is the entropy of $\xi_0^{q-1}$ for $T^p_* \nu_n$. Add these inequalities for $i = 0, \dots, q - 1$. Each time $p \le n - q$ is the start of exactly one block. So
$$ q \log s(n, \varepsilon) \le \sum_{p=0}^{n-1} H_{T^p_* \nu_n}(\xi_0^{q-1}) + 2q^2 \log k \le n \, H_{\mu_n}(\xi_0^{q-1}) + 2q^2 \log k . $$ {#eq:kse-tiling}
The last step holds since $\phi$ is concave and $\mu_n$ is the mean of the measures $T^p_* \nu_n$.

Divide by $qn$ and let $n = n_l$ tend to infinity. The boundary of a cell of $\xi_0^{q-1}$ lies in the union of the sets $T^{-j}(\partial A)$ with $A \in \xi$ and $j < q$. These are null sets for the invariant measure $\mu$. So $\mu_{n_l}(C) \to \mu(C)$ for each cell $C$ by @thm:wconv-portmanteau, and
$$ \limsup_n \frac1n \log s(n, \varepsilon) \le \frac1q H_\mu(\xi_0^{q-1}) . $$
Now let $q \to \infty$. The right side tends to $h_\mu(T, \xi) \le h_\mu(T)$.
:::

::: figure fig:kse-tiling {fig=n16-kse-tiling width=0.85}
The times $0, \dots, n - 1$ for $n = 23$ and the blocks of length $q = 5$, for each start $i$. The remaining points are the times that no block covers. Each time $p \le n - q$ is the start of one block in one of the rows.
:::

::: definition def:kse-maximal-entropy (Measure of maximal entropy)
A measure $\mu \in M(X, T)$ with $h_\mu(T) = h(T)$ is a **measure of maximal entropy**.
:::

The supremum need not be attained.

::: example ex:kse-no-maximum (A system without a measure of maximal entropy)
For $n \ge 2$ let $X_n$ be the set of the sequences of $0$s and $1$s without $n$ successive $1$s, with a metric of diameter at most $1$. Let $X$ consist of a fixed point $p$ and one copy of each $X_n$. In the copy of $X_n$ divide the distances by $n$. Each point of it has the distance $\frac1n$ from $p$, and points of the copies of $X_n$ and $X_m$ with $n \ne m$ have the distance $\frac1n + \frac1m$. Then $X$ is a compact metric space, and the shifts of the copies give a continuous map $T$ with $T(p) = p$.

*The topological entropy is $\log 2$.* Take the words of length $kn$ with a $0$ at each of the places $n, 2n, \dots, kn$ and free symbols at the other places. They belong to sequences of $X_n$, and there are $2^{k(n-1)}$ of them. So $h(T) \ge (1 - \frac1n) \log 2$ for each $n$. Conversely, let $\varepsilon > 0$. The copies with $\frac1n < \varepsilon$ stay in the ball of radius $\varepsilon$ around $p$. In each of the finitely many other copies at most $c \, 2^k$ points are enough to be $\varepsilon$-close to each orbit for $k$ steps, with $c$ independent of $k$. So $h(T) \le \log 2$.

*No measure has this entropy.* Let $\nu$ be invariant. If $\nu = \delta_p$, its entropy is $0$. Else $a = \nu(X_n) > 0$ for some $n$. Let $\nu_n$ be the restriction to $X_n$, divided by $a$. The first symbol gives a generator of $X_n$ with two cells, and at most $2^n - 1$ words of length $n$ occur. By @prop:kse-rate $h_{\nu_n}(T) \le \frac1n \log(2^n - 1) < \log 2$. By @exr:kse-affine and @thm:kse-variational $h_\nu(T) \le a h_{\nu_n}(T) + (1 - a) \log 2 < \log 2$.
:::

## Subshifts of finite type

Let $A$ be an irreducible matrix of $0$s and $1$s with the rows $i = 1, \dots, k$. The space $\Sigma_A$ of @def:symb-sft consists of the one-sided sequences $x$ with $A_{x_n x_{n+1}} = 1$ for all $n$. Its topological entropy is $\log \lambda$, where $\lambda$ is the Perron value of $A$ (@thm:chao-sft-entropy). Which measure has this entropy? By @thm:man-perron-frobenius for $A$ and its transpose there are vectors $r > 0$ and $l > 0$ with $Ar = \lambda r$ and $lA = \lambda l$. We scale them so that $\sum_i l_i r_i = 1$, and put
$$ P_{ij} = \frac{A_{ij} r_j}{\lambda r_i} , \qquad \pi_i = l_i r_i . $$ {#eq:kse-parry}
The rows of $P$ have the sum $1$ because $Ar = \lambda r$, and $\pi P = \pi$ because $lA = \lambda l$.

::: definition def:kse-parry (Parry measure)
The **Parry measure** of $\Sigma_A$ is the measure of the Markov shift for $P$ and $\pi$ in @eq:kse-parry.
:::

::: proposition prop:kse-parry (The measure of maximal entropy)
Let $A$ be irreducible. The Parry measure is the only measure of maximal entropy of the shift on $\Sigma_A$.
:::

::: proof
Let $\nu$ be an invariant probability on $\Sigma_A$, and let $\xi$ be the partition by $x_0$. Write $\nu(i)$ and $\nu(ij)$ for the measures of the cylinders of the words $i$ and $ij$. By @prop:kse-rate and the chain rule
$$ h_\nu(\sigma) = \lim_{n \to \infty} \big( H(\xi_0^n) - H(\xi_0^{n-1}) \big) \le H(\xi_0^1) - H(\xi) = -\sum_{i,j} \nu(ij) \log \frac{\nu(ij)}{\nu(i)} , $$ {#eq:kse-parry-one}
because the differences decrease. For each $i$ with $\nu(i) > 0$ the numbers $\frac{\nu(ij)}{\nu(i)}$ form a probability vector, and it is $0$ where $P_{ij} = 0$. Gibbs's inequality (@prop:ldev-gibbs) gives
$$ -\sum_{i,j} \nu(ij) \log \frac{\nu(ij)}{\nu(i)} \le -\sum_{i,j} \nu(ij) \log P_{ij} = \log \lambda + \sum_{i,j} \nu(ij) (\log r_i - \log r_j) = \log \lambda . $$ {#eq:kse-parry-two}
The last sum is $0$, since $\nu(i) = \sum_j \nu(ij)$ and, as $\nu$ is invariant, $\nu(j) = \sum_i \nu(ij)$.

Now let $h_\nu(\sigma) = \log \lambda$. Then both inequalities are equalities. Equality in @eq:kse-parry-two gives $\nu(ij) = \nu(i) P_{ij}$ for all $i, j$. So the vector of the $\nu(i)$ is stationary for $P$. The matrix $P$ is irreducible, so this vector is $\pi$ (@thm:man-perron-frobenius). Equality in @eq:kse-parry-one says that all differences are equal. The difference $H(\xi_0^n) - H(\xi_0^{n-1})$ is the entropy of $x_n$ given $x_0, \dots, x_{n-1}$, and by part 4 of @thm:kse-entropy-rules the conditional law of $x_n$ depends on $x_{n-1}$ only. So the cylinder of $x_0 \dots x_n$ has the measure $\pi_{x_0} P_{x_0 x_1} \cdots P_{x_{n-1} x_n}$, and $\nu$ is the Parry measure. For the Parry measure itself all inequalities are equalities.
:::

::: example ex:kse-golden-shift (The golden mean shift)
Let $A$ have the rows $(1, 1)$ and $(1, 0)$: no two ones in a row. With $\varphi = \frac{1 + \sqrt 5}{2}$ we get $\lambda = \varphi$ and $r = l = (\varphi, 1)$, up to a factor. So $P$ has the rows $(\frac1\varphi, \frac{1}{\varphi^2}) = (0.6180, 0.3820)$ and $(1, 0)$, and $\pi = (0.7236, 0.2764)$. The entropy is $\log \varphi = 0.4812$. An invariant Markov measure on $\Sigma_A$ has the rows $(p, 1 - p)$ and $(1, 0)$ and the entropy $\frac{H(p, 1 - p)}{2 - p}$. @fig:kse-variational shows this function.
:::

::: figure fig:kse-variational {fig=n16-kse-variational width=0.75}
The entropy of the Markov measures on the golden mean shift. The maximum is $\log \varphi = 0.4812$ at $p = \frac1\varphi = 0.6180$, and it equals the topological entropy.
:::

::: check chk:kse-variational
1. What are the Parry measure and its entropy for the full shift on $k$ symbols?
2. The rotation of the circle by $\alpha$ has the topological entropy $0$ (@prop:chao-rotation). What does this say about its invariant measures?
3. In the second half of the proof, where do we use that $\mu(\partial A) = 0$?
:::
