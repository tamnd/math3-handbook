---
title: The limit case
---

## What is true for $p = n$

In the limit case $p = n \ge 2$ we have $\frac1n - \frac1n = 0$, and one would guess $q = \infty$. The guess is false. The function $\log \log \frac{e}{|x|}$ of @ex:esb-loglog has the energy $2\pi$ on the unit disc and is not bounded. But @thm:esm-embedding puts it in every $L^q$ with $q < \infty$. There must be something between "all $q < \infty$" and "bounded". To find it we ask how fast the constant grows for $q \to \infty$.

Let $\varphi$ be a test function on $U$. Go from $x$ to infinity in the direction $\xi$, and take the mean over all directions as in @lem:esm-riesz-potential. This gives
$$ |\varphi(x)| \le \frac{1}{n \omega_n} \int_U \frac{|\nabla \varphi(y)|}{|x - y|^{n-1}} \, dy . $$ {#eq:esm-representation}

::: lemma lem:esm-potential-growth (The growth of the constant)
Let $n \ge 2$, let $U \subset \mathbb{R}^n$ be open with $|U| < \infty$, let $f \in L^n(U)$, $f \ge 0$, and $n \le q < \infty$. Then
$$ \lVert I_1 f \rVert_{L^q(U)} \le \omega_n^{1 - 1/n} \, q^{1 - 1/n + 1/q} \, |U|^{1/q} \, \lVert f \rVert_{L^n(U)} . $$ {#eq:esm-potential-growth}
:::

::: proof
Let $\frac1s = 1 - \frac1n + \frac1q$, so $1 \le s < \frac{n}{n-1}$, and let $k(z) = |z|^{1-n}$. We write
$$ f(y) \, k(x-y) = \big( f(y)^n k(x-y)^s \big)^{1/q} \cdot \big( k(x-y)^s \big)^{1 - 1/n} \cdot \big( f(y)^n \big)^{1/n - 1/q} . $$
The three exponents $\frac1q$, $1 - \frac1n$ and $\frac1n - \frac1q$ have the sum $1$. Hölder's inequality for three factors gives
$$ I_1 f(x) \le \Big( \int_U f(y)^n k(x-y)^s \, dy \Big)^{1/q} \Big( \int_U k(x-y)^s \, dy \Big)^{1 - 1/n} \lVert f \rVert_{L^n(U)}^{1 - n/q} . $$
Let $M$ be the supremum over $x \in \mathbb{R}^n$ of $\int_U k(x-y)^s \, dy$. We raise the inequality to the power $q$ and integrate over $x \in U$ with Tonelli's theorem. The result is
$$ \lVert I_1 f \rVert_{L^q(U)} \le M^{1/q + 1 - 1/n} \lVert f \rVert_{L^n(U)} = M^{1/s} \, \lVert f \rVert_{L^n(U)} . $$

*The number $M$.* Let $B_R(x)$ be the ball with $|B_R| = |U|$. The parts $U \setminus B_R(x)$ and $B_R(x) \setminus U$ have the same measure, and $k(x-y)$ is smaller on the first. So $\int_U k(x-y)^s \, dy \le \int_{B_R} |z|^{-(n-1)s} \, dz$. From $n - (n-1)s = ns \big( \frac1s - 1 + \frac1n \big) = \frac{ns}{q}$ and $R^n = |U| / \omega_n$ we get
$$ M \le n \omega_n \frac{q}{ns} R^{ns/q} = \frac qs \, \omega_n^{1 - s/q} \, |U|^{s/q} . $$
Since $s \ge 1$, the power $\frac1s$ of this is at most $q^{1/s} \, \omega_n^{1/s - 1/q} \, |U|^{1/q}$. This is the claim.
:::

The important part of the constant is $q^{1 - 1/n}$. Norms in $L^q$ that grow like $q$ go with an integrable $e^{c|u|}$, because $q^q$ is about $e^q \, q!$. Here the growth is slower, so a higher power of $|u|$ fits into the exponential function.

::: theorem thm:esm-trudinger (Trudinger's inequality)
Let $n \ge 2$. There are constants $c > 0$ and $C$ that depend only on $n$ with the following property. For each bounded open $U \subset \mathbb{R}^n$ and each $u \in W_0^{1,n}(U)$ with $\lVert \nabla u \rVert_{L^n(U)} \le 1$ we have **Trudinger's inequality**
$$ \int_U \exp \big( c \, |u|^{n/(n-1)} \big) \, dx \le C \, |U| . $$ {#eq:esm-trudinger}
:::

::: proof
The plan: write the exponential function as a series and bound each term by the lemma. The powers of $q$ meet the factorials.

*Test functions.* Let $n' = \frac{n}{n-1}$ and $A = \frac{1}{n \omega_n^{1/n}}$. For a test function $\varphi$ with $\lVert \nabla \varphi \rVert_{L^n} \le 1$, @eq:esm-representation and the lemma give
$$ \lVert \varphi \rVert_{L^q(U)} \le A \, q^{1 - 1/n + 1/q} \, |U|^{1/q} , \qquad q \ge n . $$ {#eq:esm-growth}
For an integer $m \ge n - 1$ take $q = m n' \ge n$. Then $q \big( 1 - \frac1n \big) = m$, and so
$$ \frac{1}{|U|} \int_U |\varphi|^{m n'} \, dx \le A^{m n'} (m n')^{m+1} . $$
Since $m^m \le e^m m!$, the term with the number $m$ in the series of $\exp(c |\varphi|^{n'})$ satisfies
$$ \frac{c^m}{m!} \cdot \frac{1}{|U|} \int_U |\varphi|^{m n'} \, dx \le n' m \, \big( c \, e \, n' A^{n'} \big)^m . $$
Choose $c = \frac{1}{2 e n' A^{n'}}$. Then the terms are at most $n' m 2^{-m}$, and their sum is at most $2 n'$. For $0 \le m < n - 1$ we have $m n' < n$, and Hölder's inequality and @eq:esm-growth for $q = n$ bound the mean of $|\varphi|^{m n'}$ by $(A n)^{m n'}$. These are finitely many terms that depend only on $n$. The series has terms $\ge 0$, so we may integrate it term by term (@thm:mct-monotone). This proves the claim for $\varphi$.

*Limits.* Let $\varphi_j \to u$ in $W^{1,n}(U)$ with test functions $\varphi_j$. We divide $\varphi_j$ by the maximum of $1$ and $\lVert \nabla \varphi_j \rVert_{L^n}$, which tends to $1$. For a subsequence the new functions converge to $u$ almost everywhere, and Fatou's lemma (@thm:mct-fatou) gives the claim for $u$.
:::

For a general $u \in W_0^{1,n}(U)$, $u \ne 0$, use the theorem for $u / \lVert \nabla u \rVert_{L^n}$.

::: example ex:esm-trudinger-plane (The constants in the plane)
For $n = 2$ we have $n' = 2$ and $A^2 = \frac{1}{4\pi}$, so $c = \frac{4\pi}{4e} = \frac\pi e = 1.156$. The term $m = 0$ is $1$, and the others have a sum of at most $4$. So $C = 5$. For $u \in H_0^1(U)$ with the energy $\int_U |\nabla u|^2 \, dx = 2\pi$ and $t > 0$, Chebyshev's inequality for $u / \sqrt{2\pi}$ gives
$$ |\{ |u| > t \}| \le 5 \, |U| \, e^{-t^2/(2e)} . $$ {#eq:esm-gauss-tail}
The function $u = \log \log \frac{e}{|x|}$ on the unit disc has this energy. Here $\{u > t\}$ is the disc of radius $e^{1 - e^t}$, so $|\{u > t\}| = \pi e^{2 - 2e^t}$. This is much smaller than the bound for large $t$, as @fig:esm-trudinger shows.
:::

::: figure fig:esm-trudinger {fig=n11-esm-trudinger width=0.8}
The part of the unit disc where $u > t$, on a logarithmic scale, for functions with the energy $2\pi$ and boundary values $0$. Solid lines: $u = \log\log \frac{e}{|x|}$, and $w_k = \min(\log \frac{1}{|x|}, \log k) / \sqrt{\log k}$ for $\log k = 1, 4, 9$. Each $w_k$ stops at its maximum $\sqrt{\log k}$, and the end points lie on the dashed curve $e^{-2t^2}$. The upper curve is the bound $5 e^{-t^2/(2e)}$ of the theorem.
:::

The functions $w_k$ of the figure show two limits. A larger power of $|u|$ than $\frac{n}{n-1}$ is not possible (@exr:esm-trudinger-sharp). And in the plane the constant $c$ cannot be larger than $4\pi$. Moser proved that $c = 4\pi$ is allowed, and he found the best constant for every $n$ [@moser1971].

::: check chk:esm-limit
Which power of $|u|$ stands in the exponent for $n = 3$? What does the theorem become for $n \to \infty$?
:::
