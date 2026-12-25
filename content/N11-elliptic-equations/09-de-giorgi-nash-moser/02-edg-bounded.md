---
title: Solutions are bounded
---

## Caccioppoli's inequality at every height

Fix $q > n$. The right side is $f - \operatorname{div} F$ with $f \in L^{q/2}(U)$ and $F \in L^q(U; \mathbb{R}^n)$. On a bounded $U$ this is an element of $H^{-1}(U)$: use @prop:ewk-dual for $F$, and @lem:edg-volume below for $f$. Recall from @sec:emx-weak-solutions that $-\operatorname{div}(A \nabla u) \le f - \operatorname{div} F$ in the weak sense means
$$ \int_U A \nabla u \cdot \nabla v \, dx \le \int_U ( f v + F \cdot \nabla v ) \, dx \qquad \text{for all } v \in H_0^1(U) , \ v \ge 0 . $$ {#eq:edg-subsolution}
On a ball $B_R$ we measure the data by the number
$$ N_R = R^{\delta} \, \lVert F \rVert_{L^q(B_R)} + R^{2\delta} \, \lVert f \rVert_{L^{q/2}(B_R)} , \qquad \delta = 1 - \frac nq . $$ {#eq:edg-data}
The powers of $R$ come from scaling. If $u$ solves the equation in $B_R$, then $\tilde u(x) = u(Rx)$ solves one in $B_1$ with $\tilde f(x) = R^2 f(Rx)$ and $\tilde F(x) = R F(Rx)$, and its number is the same. So we may always take $R = 1$. For smaller balls with the same center $N_r \le (r/R)^\delta N_R$.

::: lemma lem:edg-volume (Sobolev's inequality with the volume)
Let $1 \le s < \infty$ with $\frac1s \ge \frac12 - \frac1n$. Let $U$ be bounded, $v \in H_0^1(U)$ and $S = \{ v \ne 0 \}$. Then
$$ \lVert v \rVert_{L^s(U)} \le C \, |S|^{\frac1s + \frac1n - \frac12} \, \lVert \nabla v \rVert , $$ {#eq:edg-volume}
where $C$ depends only on $n$ and $s$.
:::

::: proof
Let first $s \ge 2$, and let $\frac1p = \frac1s + \frac1n$. Then $1 \le p \le 2$, $p < n$ and $p^* = s$. @thm:esm-sobolev for the extension of $v$ by $0$ gives $\lVert v \rVert_{L^s} \le C \lVert \nabla v \rVert_{L^p}$. By @lem:esb-truncation $\nabla v = 0$ almost everywhere outside $S$, so Hölder's inequality gives $\lVert \nabla v \rVert_{L^p} \le |S|^{1/p - 1/2} \lVert \nabla v \rVert$. For $s < 2$ use $\lVert v \rVert_{L^s} \le |S|^{1/s - 1/2} \lVert v \rVert$ and the case $s = 2$.
:::

The case $s = 2$ is @lem:emx-volume. A function that lives on a small set is small compared with its gradient, and this is the engine of the whole proof.

::: lemma lem:edg-caccioppoli (Caccioppoli's inequality above a level)
Let $u \in H^1(B_R)$ satisfy $-\operatorname{div}(A \nabla u) \le f - \operatorname{div} F$ in $B_R$. There is a constant $C_0$ that depends only on $n$, $q$, $a_0$ and $a_1$ with the following property. Let $k \in \mathbb{R}$, $w = (u - k)_+$ and $\eta \in C_c^\infty(B_R)$ with $0 \le \eta \le 1$. Then
$$ \int_{B_R} |\nabla (\eta w)|^2 \, dx \le C_0 \int_{B_R} w^2 |\nabla \eta|^2 \, dx + C_0 \, R^{-2\delta} N_R^2 \, |S|^{1 - 2/q} , \qquad S = \{ \eta > 0 , \, u > k \} . $$ {#eq:edg-caccioppoli}
:::

::: proof
The function $v = \eta^2 w \ge 0$ is in $H_0^1(B_R)$, and $\nabla u = \nabla w$ almost everywhere on $\{ u > k \}$. We put $v$ into @eq:edg-subsolution:
$$ a_0 \int \eta^2 |\nabla w|^2 \le 2 a_1 \int \eta w |\nabla w| |\nabla \eta| + \int_S |F| \big( \eta^2 |\nabla w| + 2 \eta w |\nabla \eta| \big) + \int |f| \, \eta w . $$
We estimate each term by a small part of the left side and by terms that are allowed. First,
$$ 2 a_1 \eta w |\nabla w| |\nabla \eta| \le \frac{a_0}{8} \eta^2 |\nabla w|^2 + \frac{8 a_1^2}{a_0} w^2 |\nabla \eta|^2 , \qquad |F| \, \eta^2 |\nabla w| \le \frac{a_0}{8} \eta^2 |\nabla w|^2 + \frac{2}{a_0} |F|^2 , $$
and $2 |F| \eta w |\nabla \eta| \le |F|^2 + w^2 |\nabla \eta|^2$. Hölder's inequality gives $\int_S |F|^2 \le \lVert F \rVert_{L^q}^2 |S|^{1 - 2/q}$. For the last term we use Hölder's inequality and @lem:edg-volume with $\frac1s = 1 - \frac2q$:
$$ \int |f| \, \eta w \le \lVert f \rVert_{L^{q/2}} \lVert \eta w \rVert_{L^s} \le C \lVert f \rVert_{L^{q/2}} |S|^{\frac12 + \frac1n - \frac2q} \lVert \nabla (\eta w) \rVert \le \frac{a_0}{8} \lVert \nabla (\eta w) \rVert^2 + C \lVert f \rVert_{L^{q/2}}^2 |S|^{1 + \frac2n - \frac4q} . $$
Here $\lVert \nabla(\eta w) \rVert^2 \le 2 \int \eta^2 |\nabla w|^2 + 2 \int w^2 |\nabla \eta|^2$. The small parts add up to $\frac{a_0}{2} \int \eta^2 |\nabla w|^2$, which is finite and goes to the left side. The power of $|S|$ is $|S|^{1 - 2/q} \, |S|^{2\delta/n} \le C |S|^{1 - 2/q} R^{2\delta}$, because $S \subset B_R$. Both data terms are now at most $C R^{-2\delta} N_R^2 |S|^{1 - 2/q}$.
:::

From here on we forget the equation. We say that $w \in H^1(B_R)$ *satisfies the level inequalities* in $B_R$ with the number $N \ge 0$ if for all $k \ge 0$ and all $\eta$ as above
$$ \int_{B_R} |\nabla (\eta (w - k)_+)|^2 \, dx \le C_0 \int_{B_R} (w - k)_+^2 |\nabla \eta|^2 \, dx + C_0 \, R^{-2\delta} N^2 \, |\{ \eta > 0 , \, w > k \}|^{1 - 2/q} . $$ {#eq:edg-levels}
By @lem:edg-caccioppoli a subsolution $u$ has this property with $N = N_R$, and so has $u - c$ for each constant $c$. The reason for a separate name is the boundary, where @sec:edg-boundary uses the same inequalities for a function that solves no equation.

## A race between two powers

Each step of the proof will bound a number by a power of the last one that is larger than $1$, with a factor that grows. The power wins, if the start is small enough.

::: lemma lem:edg-fast-convergence (Fast convergence)
Let $K > 0$, $b > 1$, $\beta > 0$, and let $y_j \ge 0$ with $y_{j+1} \le K b^j y_j^{1 + \beta}$ for all $j \ge 0$. If
$$ y_0 \le K^{-1/\beta} \, b^{-1/\beta^2} , $$ {#eq:edg-threshold}
then $y_j \le b^{-j/\beta} y_0$ for all $j$, and so $y_j \to 0$.
:::

The proof is an induction, and @exr:edg-sequence-proof asks for it.

::: example ex:edg-sequence (The threshold)
Let $y_{j+1} = 2 \cdot 2^j \, y_j^2$. Here $K = b = 2$ and $\beta = 1$, so the threshold is $\frac14$. Put $y_j = \frac14 2^{-j} z_j$. Then $z_{j+1} = z_j^2$. For $y_0 = \frac14$ we have $y_j = \frac14 2^{-j}$. For $y_0 < \frac14$ the sequence goes to $0$ much faster, and for $y_0 > \frac14$ it goes to $\infty$ (@fig:edg-sequence). So the lemma is sharp here.
:::

::: figure fig:edg-sequence {fig=n11-edg-sequence width=0.7}
The sequence of @ex:edg-sequence for $y_0 = 0.24$, $0.25$ and $0.26$. The vertical axis has a logarithmic scale.
:::

## The bound

The proof cuts $u$ at heights that increase, in balls that shrink (@fig:edg-levels).

::: theorem thm:edg-bounded (Local bound)
Let $u \in H^1(B_R)$ satisfy $-\operatorname{div}(A \nabla u) \le f - \operatorname{div} F$ in $B_R$. Then
$$ \sup_{B_{R/2}} u \le C \big( m_2(u_+, B_R) + N_R \big) , $$ {#eq:edg-bounded}
where $C$ depends only on $n$, $q$, $a_0$ and $a_1$. If $u$ is a weak solution of $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$, then $|u|$ has the same bound with $m_2(u, B_R)$. The proof uses only @eq:edg-levels, so the bound holds for each $w$ that satisfies the level inequalities, with $N$ in place of $N_R$.
:::

::: figure fig:edg-levels {fig=n11-edg-levels width=0.8}
The first steps of the iteration for a function $u$ on an interval. The balls $B_{r_j}$ shrink to half of the radius, and the heights $k_j$ increase to $k$. The shaded set lies below the graph and above $k_1$ in $B_{r_1}$. In the limit nothing is left.
:::

::: proof
*Plan.* We cut $u$ at heights $k_j$ that increase to $k$, in balls that shrink from $B_1$ to $B_{1/2}$. Let $y_j$ be the square integral above $k_j$. Caccioppoli's inequality bounds the energy at the step $j + 1$ by $y_j$, and @lem:edg-volume gains a power of the volume, which is again at most a power of $y_j$. So $y_{j+1}$ is bounded by a power of $y_j$ above $1$.

Let $R = 1$. For $k > 0$ and $j \ge 0$ let
$$ k_j = k (1 - 2^{-j}) , \qquad r_j = \tfrac12 + 2^{-j-1} , \qquad w_j = (u - k_j)_+ , \qquad y_j = \frac{1}{k^2} \int_{B_{r_j}} w_j^2 \, dx . $$
Let $\eta_j \in C_c^\infty(B_{r_j})$ with $0 \le \eta_j \le 1$, $\eta_j = 1$ on $B_{r_{j+1}}$ and $|\nabla \eta_j| \le C 2^j$. Let $S_j = \{ x \in B_{r_j} : u > k_{j+1} \}$. On $S_j$ we have $w_j > k_{j+1} - k_j = 2^{-j-1} k$, and therefore
$$ |S_j| \le \frac{4^{j+1}}{k^2} \int_{B_{r_j}} w_j^2 \, dx = 4^{j+1} y_j . $$ {#eq:edg-chebyshev}
We use @eq:edg-volume with $s = 2$ for $\eta_j w_{j+1}$, then @eq:edg-levels, and $w_{j+1} \le w_j$:
$$ k^2 y_{j+1} \le \lVert \eta_j w_{j+1} \rVert^2 \le C |S_j|^{2/n} \lVert \nabla (\eta_j w_{j+1}) \rVert^2 \le C |S_j|^{2/n} \big( 4^j k^2 y_j + N^2 |S_j|^{1 - 2/q} \big) . $$
Let $k \ge N$ and $k \ge \lVert u_+ \rVert_{L^2(B_1)}$. Then $y_j \le y_0 \le 1$. We divide by $k^2$ and use @eq:edg-chebyshev. With a number $b$ that depends only on $n$,
$$ y_{j+1} \le C b^j \big( y_j^{1 + 2/n} + y_j^{1 + 2/n - 2/q} \big) \le 2 C b^j \, y_j^{1 + \beta} , \qquad \beta = \frac2n - \frac2q > 0 . $$
Let $y_*$ be the threshold in @eq:edg-threshold for $2C$, $b$ and $\beta$, and let $k = \max(1, y_*^{-1/2}) \big( \lVert u_+ \rVert_{L^2(B_1)} + N \big)$. If $k = 0$, then $u \le 0$. Otherwise $y_0 = k^{-2} \lVert u_+ \rVert_{L^2(B_1)}^2 \le y_*$, so $y_j \to 0$. Since $y_j \ge k^{-2} \int_{B_{1/2}} (u - k)_+^2$ for all $j$, we have $u \le k$ almost everywhere in $B_{1/2}$. For a solution apply this to $u$ and to $-u$.
:::

This is **De Giorgi iteration**. The place where $q > n$ enters is $\beta > 0$. @exr:edg-loglog shows that this condition is sharp: for $f \in L^{n/2}$ a solution can be unbounded.

::: check chk:edg-bounded
1. Let $f = 0$ and $F = 0$ in @thm:edg-bounded. How do both sides change if we replace $u$ by $3u$, and if we replace it by $u(2x)$ on $B_{R/2}$?
2. Why is it not enough to use @prop:edq-caccioppoli once, with Sobolev's inequality?
3. $u$ is a subsolution with $u \le 1$ in $B_R$. Suppose that $u \le 0$ outside a set of measure $\varepsilon |B_R|$. What does the theorem say in $B_{R/2}$ if $N_R = 0$?
4. Let $n = 3$, $f = |x|^{-s}$ and $F = 0$. For which $s$ does the theorem apply?
:::
