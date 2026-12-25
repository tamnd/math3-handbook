---
title: Kleiner's theorem
---

On $\mathbb{Z}^2$ the harmonic Lipschitz functions have dimension $3$. This section shows that the dimension is finite in each group of polynomial growth. The idea is a game with two inequalities. The first one says that a function with a small gradient is near its mean. The second one says that a harmonic function cannot have a large gradient without being large itself. For a sum over a finite set $E \subseteq G$ we write $\sum_E f = \sum_{x \in E} f(x)$.

::: lemma lem:grow-poincare (Poincaré's inequality)
Let $R \geq 1$ be an integer, $f \colon G \to \mathbb{R}$, and let $m$ be the mean of $f$ over $B(R)$. Then
$$ \sum_{B(R)} |f - m|^2 \leq 2R^2 \, \frac{b(2R)}{b(R)} \sum_{B(2R)} |\nabla f|^2 . $$ {#eq:grow-poincare}
:::

::: proof
Expand the squares to see that
$$ \sum_{x \in B(R)} |f(x) - m|^2 = \frac{1}{2b(R)} \sum_{x, y \in B(R)} |f(y) - f(x)|^2 . $$
Write $y = xg$. Then $g \in B(2R)$. For each such $g$ fix a word $s_1 \cdots s_k$ of length $k = |g| \leq 2R$, and let $g_i = s_1 \cdots s_i$. By the inequality of Cauchy and Schwarz
$$ |f(xg) - f(x)|^2 \leq k \sum_{i=1}^{k} |f(xg_{i-1}s_i) - f(xg_{i-1})|^2 \leq k \sum_{i=1}^{k} |\nabla f|^2(xg_{i-1}) . $$
Let $x$ and $xg$ both lie in $B(R)$. The point $xg_{i-1}$ has the distance $i - 1$ from $x$ and at most $k - i + 1$ from $xg$. The smaller of these numbers is at most $\frac{k}{2} \leq R$, so $xg_{i-1} \in B(2R)$. For fixed $g$ and $i$ the map $x \mapsto xg_{i-1}$ is injective. So the sum over all these $x$ is at most $k^2 \sum_{B(2R)} |\nabla f|^2 \leq 4R^2 \sum_{B(2R)} |\nabla f|^2$. There are $b(2R)$ elements $g$. Multiply by $\frac{1}{2b(R)}$.
:::

The factor $b(2R)/b(R)$ is bounded if the growth is polynomial and the radius is good. In a free group of rank $2$ it is about $3^R$, and the inequality says little.

::: lemma lem:grow-reverse-poincare (Reverse inequality for harmonic functions)
Let $R \geq 1$ be an integer and let $f \colon G \to \mathbb{R}$ be harmonic. Then
$$ \sum_{B(R)} |\nabla f|^2 \leq \frac{|S|}{R^2} \sum_{B(2R + 1)} f^2 . $$ {#eq:grow-reverse}
:::

::: proof
Let $\chi(x) = 1$ for $|x| \leq R + 1$, $\chi(x) = 0$ for $|x| \geq 2R + 1$, and $\chi(x) = (2R + 1 - |x|)/R$ between them. Along an edge $\chi$ changes by at most $\frac1R$. For $x \in G$ and $s \in S$ write $a = f(x)$, $a' = f(xs)$, $c = \chi(x)$ and $c' = \chi(xs)$. Multiply out to check
$$ (c'a' - ca)^2 = (a' - a)(c'^2a' - c^2a) + aa'(c' - c)^2 . $$ {#eq:grow-product-rule}
We sum this over all pairs $(x, s)$. All sums are finite. Let $h = \chi^2 f$. The first term on the right gives
$$ \sum_{x, s} (f(xs) - f(x))(h(xs) - h(x)) = -2 \sum_x h(x) \sum_s (f(xs) - f(x)) = 0 . $$
Here the part with $h(xs)$ becomes the part with $-h(x)$ if we replace $(x, s)$ by $(xs, s^{-1})$, and the last sum is $0$ since $f$ is harmonic. In the second term $c' \neq c$ only if both $x$ and $xs$ lie in $B(2R + 1)$. With $aa' \leq \frac12(a^2 + a'^2)$ this term is at most
$$ \frac{1}{R^2} \sum_{\substack{x, s \\ x, xs \in B(2R + 1)}} \frac12 \big( f(x)^2 + f(xs)^2 \big) \leq \frac{|S|}{R^2} \sum_{B(2R + 1)} f^2 . $$
On the left side of @eq:grow-product-rule we keep only the $x \in B(R)$. There $c = c' = 1$, so we get $\sum_{B(R)} |\nabla f|^2$.
:::

We tested both lemmas in $H(\mathbb{Z})$ with eight harmonic functions on $B(9)$, five of them with random values on the sphere. For these the left side of @eq:grow-reverse was never more than $0.028$ of the right side.

## The space has finite dimension

::: theorem thm:grow-kleiner (Kleiner's theorem)
Let $b(n) \leq Cn^d$ for all $n \geq 1$. Then the harmonic Lipschitz functions on $G$ form a vector space of finite dimension. The dimension is at most a number that depends only on $d$ and $|S|$.
:::

*Plan.* Let $W$ be a space of such functions with the finite dimension $D$. For $f \in W$ let $Q_R(f) = \sum_{B(R)} f^2$. Cover $B(R)$ by $N$ small balls (@fig:grow-covering). If $f$ has the mean $0$ on each of them, the two lemmas make $Q_R(f)$ much smaller than $Q_{8R}(f)$. These are only $N$ conditions. So if $D$ is much more than $N$, then $Q_{8R}$ is much larger than $Q_R$ in most directions of $W$. But polynomial growth says that $Q_{8R}$ cannot be so large at all scales $R$. Hence $D$ is at most $2N$.

::: figure fig:grow-covering {fig=g17-grow-covering width=1.0}
The covering in the proof for $\mathbb{Z}^2$, with $R = 16$ and $r = 2$. (a) Disjoint balls $B(x_i, r)$ with centres in $B(R)$. No other such ball fits between them. (b) The balls $B(x_i, 2r)$ cover $B(R)$. A point can lie in several of them, but the number is bounded.
:::

::: proof
*Step 1: the covering.* Let $r \geq 1$ and $R = lr$ with integers $r$ and $l \geq 4$. Choose as many points $x_1, \dots, x_N$ in $B(R)$ as possible such that the balls $B(x_i, r)$ are disjoint. They lie in $B(R + r)$, so $N \leq b(2R)/b(r)$. For $x \in B(R)$ the ball $B(x, r)$ meets some $B(x_i, r)$, so $x \in B(x_i, 2r)$. So the balls $B(x_i, 2r)$ cover $B(R)$. If $x$ lies in $B(x_i, 4r)$ for $q$ different $i$, then $q$ disjoint balls $B(x_i, r)$ lie in $B(x, 5r)$. So $q \leq b(5r)/b(r)$.

Let $f$ be harmonic with mean $0$ on each $B(x_i, 2r)$, and let $K_1 \geq b(8r)/b(r)$. The group acts by isometries, so @lem:grow-poincare holds for balls around $x_i$. With the radius $2r$ we get
$$ Q_R(f) \leq \sum_{i=1}^{N} \sum_{B(x_i, 2r)} f^2 \leq \sum_{i=1}^{N} 8r^2 K_1 \sum_{B(x_i, 4r)} |\nabla f|^2 \leq 8r^2 K_1^2 \sum_{B(2R)} |\nabla f|^2 , $$
since $B(x_i, 4r) \subseteq B(R + 4r) \subseteq B(2R)$, and each point is counted at most $K_1$ times. By @lem:grow-reverse-poincare with the radius $2R$, and since $4R + 1 \leq 8R$,
$$ Q_R(f) \leq 8r^2 K_1^2 \cdot \frac{|S|}{4R^2} \, Q_{8R}(f) = \frac{2 K_1^2 |S|}{l^2} \, Q_{8R}(f) . $$ {#eq:grow-small-form}

*Step 2: the constants.* We may enlarge $C$ and assume $C \geq 1$. Let
$$ K_1 = 2^{12(d+1)} , \qquad K_3 = 2^{12(d+3)} , \qquad l = 2^a , \qquad K_2 = 2^{4(a+1)(d+1)} , $$
where $a \geq 2$ is the least integer with $2K_1^2|S| \, l^{-2} \leq K_3^{-2}$. All these numbers depend only on $d$ and $|S|$. We show $D \leq 2K_2$ for each space $W$ of harmonic Lipschitz functions of finite dimension $D$. Then the whole space has a dimension of at most $2K_2$.

*Step 3: good scales.* The quadratic forms $Q_R$ on $W$ grow with $R$. The spaces $\{ f \in W : Q_R(f) = 0 \}$ become smaller with $R$, and only $f = 0$ lies in all of them. So there is $j_0$ such that $Q_R$ is positive definite on $W$ for $R \geq 2^{j_0}$. Fix a basis of $W$, and let $h(R) > 0$ be the determinant of the matrix of $Q_R$ for $R \geq 2^{j_0}$. For $j \geq j_0$ let
$$ u_j = \log_2 b(2^j) , \qquad v_j = \frac1D \log_2 h(2^j) . $$
Both sequences are nondecreasing. For $u_j$ we have $u_j \leq dj + \log_2 C$. The functions of the basis satisfy $|f(x)| \leq c(1 + |x|)$ with some $c$. So the entries of the matrix of $Q_R$ are at most $c^2(1 + R)^2 b(R)$, and $h(R) \leq D! \, \big( c^2 (1 + R)^2 b(R) \big)^D$. Hence $v_j \leq (d + 2)j + c'$ with some $c'$ that does not depend on $j$.

Let $w_j$ be a nondecreasing sequence with $w_j \leq ej + c''$. For integers $p \geq 1$ and $n$ the sum of the differences $w_{j+p} - w_j$ over $j_0 \leq j < j_0 + n$ is at most $p(w_{j_0+n+p} - w_{j_0})$, since it splits into $p$ telescoping sums. This is at most $pen$ plus a constant. So for large $n$ the part of these $j$ with $w_{j+p} - w_j > 4p(e + 1)$ is less than $\frac14$. We use this three times.

- $u_{j+3} - u_j \leq 12(d + 1)$, so $b(8r) \leq K_1 b(r)$ for $r = 2^j$.
- $u_{j+a+1} - u_j \leq 4(a + 1)(d + 1)$, so $N \leq b(2R)/b(r) \leq K_2$ for $R = 2^a r$.
- $v_{j+a+3} - v_{j+a} \leq 12(d + 3)$, so $h(8R) \leq K_3^D \, h(R)$.

Each of the three fails for less than a quarter of the $j$ (for the last one shift $j_0$ by $a$). So there is $j \geq j_0$ with all three. Fix this $j$.

*Step 4: comparing determinants.* Choose a basis $e_1, \dots, e_D$ of $W$ that is orthonormal for $Q_{8R}$ and orthogonal for $Q_R$, and let $\lambda_i = Q_R(e_i)$. Then $0 < \lambda_i \leq 1$ and
$$ \lambda_1 \lambda_2 \cdots \lambda_D = \frac{h(R)}{h(8R)} \geq K_3^{-D} . $$
Let $E$ be the span of the $e_i$ with $\lambda_i > K_3^{-2}$. For $f \neq 0$ in $E$ we have $Q_R(f) > K_3^{-2} Q_{8R}(f)$. Let $W_0$ be the space of the $f \in W$ with mean $0$ on each of the $N$ balls $B(x_i, 2r)$. By @eq:grow-small-form and the choice of $a$ we have $Q_R(f) \leq K_3^{-2} Q_{8R}(f)$ on $W_0$. So $E \cap W_0 = 0$. The codimension of $W_0$ is at most $N$, so $\dim E \leq N$. If $D > N$, at least $D - N$ of the $\lambda_i$ are at most $K_3^{-2}$. Then $K_3^{-D} \leq K_3^{-2(D - N)}$, so $D \geq 2(D - N)$, which says $D \leq 2N$. In each case $D \leq 2N \leq 2K_2$.
:::

Look at the places where the growth of the group enters. It gives the good scales for the balls, and it bounds the determinant. The harmonic functions enter only by @eq:grow-reverse and by the bound $|f(x)| \leq c(1 + |x|)$. With $c(1 + |x|)^k$ in its place the same proof works. So the harmonic functions of a given polynomial growth have finite dimension too.

The bound is far from the truth. For $\mathbb{Z}^2$ with $d = 2$ and $|S| = 4$ it is $2^{1189}$, and the dimension is $3$. We need only that the dimension is finite.

::: check chk:grow-kleiner
1. Compute both sides of @eq:grow-poincare for $G = \mathbb{Z}$, $S = \{ \pm 1 \}$, $f(x) = x$ and $R = 1$.
2. Find a function on $\mathbb{Z}$ for which @eq:grow-reverse fails. Why is this no contradiction?
3. We have $b(n) \leq Cn^d$ for all $n$. Why does this not give a bound for $b(8r)/b(r)$ for each $r$?
:::
