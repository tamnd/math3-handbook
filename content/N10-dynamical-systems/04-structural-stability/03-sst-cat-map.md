---
title: The cat map
---

The maps of @sec:sst-persistence have finitely many periodic points, and their stability is a statement about these points. A map with infinitely many periodic points, all of them hyperbolic and dense, can also be stable. The first example is a linear map of the torus, which stretches in one direction and shrinks in another at every point. Arnold and Avez drew its action on the picture of a cat, and it has been called the cat map since.

## A linear map of the torus

The torus $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ is the unit square with opposite edges glued (@fig:spq-torus). A matrix $A$ with integer entries maps $\mathbb{Z}^2$ into itself, so $A(x + m) = Ax + Am$ with $Am \in \mathbb{Z}^2$ for $m \in \mathbb{Z}^2$. So $A$ induces a map of the torus.

::: definition def:sst-cat-map (Hyperbolic toral automorphism)
Let $A$ be a $2 \times 2$ integer matrix with $\det A = \pm 1$ and no eigenvalue of modulus $1$. The map $f_A \colon T^2 \to T^2$, $f_A(x + \mathbb{Z}^2) = Ax + \mathbb{Z}^2$, is a **hyperbolic toral automorphism**. The **cat map** is $f_A$ for
$$ A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \qquad A^{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix} . $$ {#eq:sst-cat-matrix}
:::

Since $\det A = \pm 1$, the inverse $A^{-1}$ also has integer entries, so $f_A$ is a diffeomorphism of the torus with the inverse $f_{A^{-1}}$. Its lift is the linear map $A$, and its derivative at every point is $A$. For the cat map the trace is $3$ and the determinant $1$, so the eigenvalues are
$$ \lambda = \frac{3 + \sqrt5}{2} = 2.618 , \qquad \lambda^{-1} = \frac{3 - \sqrt5}{2} = 0.382 , $$
with the eigenvectors $e_u = (1, s)$ and $e_s = (1, -1/s)$, where $s = (\sqrt5 - 1)/2 = 0.618$. So every point is hyperbolic in the sense that the derivative expands $e_u$ by $\lambda$ and contracts $e_s$ by $\lambda^{-1}$. @fig:sst-cat-map shows how $A$ acts on the square: it shears the square into a parallelogram of area $1$, which the gluing cuts into pieces and puts back.

::: figure fig:sst-cat-map {fig=n10-sst-cat-map panels=2 width=1.0}
The cat map. (a) The unit square (grey) and its image under $A$, the parallelogram with the corners $(0, 0)$, $(2, 1)$, $(3, 2)$ and $(1, 1)$. (b) The lines $x = 1$, $x = 2$ and $y = 1$ cut the parallelogram into four pieces; moved back by integer vectors, they tile the square again. This is $f_A$ on $T^2$.
:::

## Periodic points

A periodic point of $f_A$ is a solution of $A^k x \equiv x$ modulo $\mathbb{Z}^2$. Counting the solutions is a question about lattices.

::: lemma lem:sst-lattice-count (Counting by a determinant)
Let $B$ be a $2 \times 2$ integer matrix with $\det B \ne 0$. The number of points $x \in T^2$ with $Bx \in \mathbb{Z}^2$ is $|\det B|$.
:::

::: proof
The map $x \mapsto Bx$ is a bijection from the set of solutions $x \in \mathbb{R}^2$ onto $\mathbb{Z}^2$, and it maps $\mathbb{Z}^2$ onto $B\mathbb{Z}^2$. So the solutions in $T^2$ correspond to the cosets of $B\mathbb{Z}^2$ in $\mathbb{Z}^2$. Replacing $B$ by $BU$, with $U$ an integer matrix of determinant $\pm 1$, changes neither $B\mathbb{Z}^2 = BU\mathbb{Z}^2$ nor $|\det B|$. The column operations "swap two columns", "change the sign of a column" and "add an integer multiple of one column to the other" are of this form. By the Euclidean algorithm on the first row they bring $B$ to the form
$$ \begin{pmatrix} a & 0 \\ c & d \end{pmatrix} , \qquad a, d > 0 . $$
Now every $(i, j) \in \mathbb{Z}^2$ differs from exactly one point $(i', j')$ with $0 \le i' < a$ and $0 \le j' < d$ by an element $k(a, c) + l(0, d)$ of $B\mathbb{Z}^2$. First $k$ is fixed by $0 \le i - ka < a$, then $l$ by $0 \le j - kc - ld < d$. So there are $ad = |\det B|$ cosets.
:::

::: proposition prop:sst-cat-periodic (Periodic points of the cat map)
The periodic points of the cat map are the points of $T^2$ with rational coordinates, so they are dense. The number of fixed points of $f_A^k$ is
$$ |\det(A^k - I)| = \lambda^k + \lambda^{-k} - 2 , $$ {#eq:sst-cat-count}
which is $1, 5, 16, 45, 121$ for $k = 1, \ldots, 5$. Every periodic point is hyperbolic.
:::

::: proof
Let $x = (a/N, b/N)$ with integers $a, b$ and $N \ge 1$. The finite set $G_N$ of the points $(i/N, j/N)$ of $T^2$ is mapped into itself by $f_A$ and by $f_A^{-1}$, so $f_A$ permutes it. Every point of a finite set permuted by a bijection is periodic. Conversely, $f_A^k(x) = x$ means $(A^k - I)x = m$ for some $m \in \mathbb{Z}^2$. The eigenvalues $\lambda^k$ and $\lambda^{-k}$ of $A^k$ differ from $1$, so $A^k - I$ is an invertible integer matrix, and $x = (A^k - I)^{-1} m$ has rational coordinates by Cramer's rule.

By @lem:sst-lattice-count with $B = A^k - I$, the number of fixed points of $f_A^k$ is $|\det(A^k - I)| = |(\lambda^k - 1)(\lambda^{-k} - 1)| = \lambda^k + \lambda^{-k} - 2$. The trace $t_k = \lambda^k + \lambda^{-k}$ of $A^k$ satisfies $t_0 = 2$, $t_1 = 3$ and $t_{k+1} = 3t_k - t_{k-1}$, since $\lambda$ and $\lambda^{-1}$ are the roots of $z^2 = 3z - 1$. This gives $t_k = 3, 7, 18, 47, 123$. The derivative of $f_A^k$ is $A^k$, which is hyperbolic.
:::

For $k = 1$ the only fixed point is $0$, and for $k = 2$ the four points of prime period $2$ form two orbits (@exr:sst-cat-period-two). The count grows like $\lambda^k$, so $f_A$ has exponentially many periodic points of large period, in contrast with the maps of @thm:sst-interval.

The grid $G_N$ is a finite picture of the torus. A digital image of $N \times N$ pixels, moved by $f_A$, is scrambled, and it returns after the period of $f_A$ on $G_N$, the least $k$ with $A^k \equiv I$ modulo $N$. The matrix $A$ is the square of $M = \left(\begin{smallmatrix} 1 & 1 \\ 1 & 0 \end{smallmatrix}\right)$, whose powers are
$$ M^k = \begin{pmatrix} F_{k+1} & F_k \\ F_k & F_{k-1} \end{pmatrix} $$
with the Fibonacci numbers $F_0 = 0$, $F_1 = 1$, $F_{k+1} = F_k + F_{k-1}$. So $M^k \equiv I$ modulo $N$ exactly when $F_k \equiv 0$ and $F_{k+1} \equiv 1$, and the order of $M$ modulo $N$ is the period $\pi(N)$ of the Fibonacci numbers modulo $N$, the Pisano period. The order of $A = M^2$ is $\pi(N)/2$ when $\pi(N)$ is even, and $\pi(N)$ otherwise. @alg:sst-cat-period follows the orbits on the grid, and @fig:sst-cat-periods plots the result.

::: algorithm alg:sst-cat-period (The period of the cat map on a grid)
1. input: $N \ge 1$
2. for each point $(i, j)$ of $\{0, \ldots, N - 1\}^2$ not yet seen: follow its orbit under $(i, j) \mapsto (2i + j, \, i + j) \bmod N$ until it returns, mark its points as seen, and record its length $k$
3. return the least common multiple of the recorded lengths, and the number of orbits of each length
:::

```go file=examples/N10/torus/torus.go region=period
seen := make([]bool, n*n)
lengths := map[int]int{}
period := 1
for s := 0; s < n*n; s++ {
    if seen[s] {
        continue
    }
    i, j, k := s/n, s%n, 0
    for {
        seen[i*n+j] = true
        i, j = Cat(i, j, n)
        k++
        if i*n+j == s {
            break
        }
    }
    lengths[k]++
    period = period / gcd(period, k) * k
}
```

The package `torus` also computes the order of $A$ modulo $N$ and the Pisano period, and its tests check that the three agree for $3 \le N \le 120$. On the grid of $5 \times 5$ points the fixed point $0$ is one orbit, and the other $24$ points form two orbits of length $2$ and two of length $10$, so the period is $10$. A picture of $101 \times 101$ pixels returns after $25$ steps, and one of $100 \times 100$ pixels only after $150$.

::: figure fig:sst-cat-periods {fig=n10-sst-cat-periods width=0.7}
The period of the cat map on the grid of $N \times N$ points, computed by @alg:sst-cat-period, for $N = 2, \ldots, 120$, with the line $3N$ (dashed). The period never exceeds $3N$, and it equals $3N$ only at $N = 10$ and $N = 50$. It can be much smaller: $25$ for $N = 101$ and $12$ for $N = 144$.
:::

## Dense stable and unstable lines

The line through $0$ in the direction $e_u$ is mapped onto itself by $A$, and $A$ stretches it by $\lambda$. Its image in the torus consists of points whose backward orbits under $f_A$ tend to $0$, so it lies in the unstable set of the fixed point $0$. Similarly the image of the line in the direction $e_s$ lies in the stable set. These lines have irrational slopes, and they wind around the torus without closing up (@fig:sst-cat-lines).

::: proposition prop:sst-cat-dense-lines (The lines are dense)
The images in $T^2$ of the lines $\{ t e_u : t \ge 0 \}$ and $\{ t e_s : t \ge 0 \}$ are dense in $T^2$.
:::

::: proof
Take the unstable line, with the slope $s = (\sqrt5 - 1)/2$, which is irrational. Let $(a, b) \in [0, 1)^2$ and $\varepsilon > 0$. For each integer $n \ge 0$ the line contains the point $(a + n)e_u = (a + n, \, (a + n)s)$, which in $T^2$ is $(a, \, as + ns)$. The numbers $ns$ modulo $1$ form the orbit of $0$ under the rotation $R_s$, which is dense in the circle by @thm:orb-irrational-rotation. So there is an $n$ with $as + ns$ within $\varepsilon$ of $b$ modulo $1$, and then the line passes within $\varepsilon$ of $(a, b)$. The stable line has the slope $-1/s = -(1 + s)$, which is also irrational, and the same proof applies.
:::

::: figure fig:sst-cat-lines {fig=n10-sst-cat-lines panels=2 width=1.0}
The unstable line $t e_u$ (accent) and the stable line $t e_s$ (dashed) of the cat map through $0$, wrapped on the torus. (a) For $0 \le t \le 3$ a few pieces; some points of the square are farther than $0.2$ from the unstable piece. (b) For $0 \le t \le 30$ every point of a $20 \times 20$ grid of the square lies within $0.03$ of the unstable piece. The stable line is drawn for $0 \le t \le 1.2$ in (a) and $0 \le t \le 6$ in (b).
:::

The stable and unstable sets of $0$ cross each other at a dense set of points (@exr:sst-homoclinic-dense). Each crossing other than $0$ is a homoclinic point of $0$ in the sense of Chapter 3, and the crossings are transverse, since $e_u$ and $e_s$ are not parallel.

## Structural stability

The proof of the Hartman-Grobman theorem in Chapter 2 compared a hyperbolic linear map $A$ of $\mathbb{R}^n$ with a perturbation $A + F$, where $F$ is bounded with a small Lipschitz constant. A map of the torus near $f_A$ has a lift of exactly this form, with a periodic $F$. The same contraction builds the conjugacy, and it is periodic too.

::: theorem thm:sst-cat-map (The cat map is structurally stable)
Every hyperbolic toral automorphism $f_A$ is structurally stable. More precisely, there is an $\varepsilon > 0$ such that every $C^1$ diffeomorphism $g$ of $T^2$ with $d_1(f_A, g) < \varepsilon$ is conjugate to $f_A$ by a homeomorphism $h$ of $T^2$ with $h \circ g = f_A \circ h$. The conjugacy $h$ has a lift of the form $I + u$ with $u$ bounded and periodic.
:::

::: proof
Use the adapted norm of @thm:hgr-adapted-norm for $A$, and let $\delta_0$ be the constant of @lem:hgr-unique. Since all norms on $\mathbb{R}^2$ are equivalent, there is an $\varepsilon > 0$ such that every map $\Phi$ with $\sup \lVert D\Phi \rVert < \varepsilon$ in the Euclidean norm has the Lipschitz constant at most $\delta_0$ in the adapted norm. Let $g$ be a diffeomorphism with $d_1(f_A, g) < \varepsilon$. It has a lift $G = A + \Phi$ with $\Phi$ periodic, that is, $\Phi(x + m) = \Phi(x)$ for $m \in \mathbb{Z}^2$. So $\Phi$ is bounded, and its Lipschitz constant is at most $\delta_0$.

Let $P \subseteq C_b$ be the set of the periodic maps in $C_b$, a closed subspace. Apply @lem:hgr-unique to $f = G$ and $g = A$, with the perturbations $\Phi$ and $0$. Its operator $T$ of @eq:hgr-operator maps $P$ into $P$. Indeed, if $u \in P$, then $\Phi(x) - 0$ is periodic, and from $G(x + m) = G(x) + Am$ we get $G^{-1}(y + m) = G^{-1}(y) + A^{-1}m$ with $A^{-1}m \in \mathbb{Z}^2$. So $u \circ G$, $u \circ G^{-1}$ and $\Phi \circ G^{-1}$ are periodic. The fixed point of the contraction $T$ is the limit of the iterates $T^k(0) \in P$, so it lies in $P$. So $H = I + u$ with $u$ periodic satisfies $H \circ G = A \circ H$. Since $H(x + m) = H(x) + m$, it induces a continuous map $h$ of $T^2$ with $h \circ g = f_A \circ h$.

In the same way, @lem:hgr-unique with $f = A$ and $g = G$ gives $K = I + v$, $v$ periodic, with $K \circ A = G \circ K$. The composite $H \circ K = I + v + u \circ K$ is $I$ plus a bounded map, and $H \circ K \circ A = H \circ G \circ K = A \circ H \circ K$. The identity also satisfies this equation, so by the uniqueness in @lem:hgr-unique, with both perturbations $0$, $H \circ K = I$. Likewise $K \circ H \circ G = K \circ A \circ H = G \circ K \circ H$, and uniqueness with both perturbations $\Phi$ gives $K \circ H = I$. So $h$ is a homeomorphism of $T^2$ with the inverse induced by $K$.
:::

The conjugacy is near the identity: $\lVert u \rVert_\infty \le \lVert T(0) \rVert_\infty / (1 - \kappa)$, where $\kappa < 1$ is the contraction constant, and $T(0)$ is built from $\Phi$ only, so $u \to 0$ as $g \to f_A$. The proof used nothing about the cat map but the hyperbolicity of $A$ and the integer entries of $A$ and $A^{-1}$.

A conjugacy near the identity is unique, for a reason that is worth isolating. Points of the torus that are different are pulled apart by the cat map, forwards or backwards in time.

::: definition def:sst-expansive (Expansive map)
A homeomorphism $f$ of a compact metric space $X$ is an **expansive map** if there is a $c > 0$ such that for any two points $x \ne y$ of $X$ there is an $n \in \mathbb{Z}$ with $d(f^n(x), f^n(y)) > c$. The number $c$ is an expansive constant of $f$.
:::

::: proposition prop:sst-expansive (The cat map is expansive)
With the distance $d(x, y) = \min_{m \in \mathbb{Z}^2} |\tilde x - \tilde y - m|$ on $T^2$, where $\tilde x$ and $\tilde y$ are any lifts and $|\cdot|$ is the Euclidean norm, the cat map is expansive with the constant $c = \frac14$.
:::

::: proof
Suppose $d(f_A^n(x), f_A^n(y)) \le \frac14$ for all $n \in \mathbb{Z}$. For each $n$ there is a vector $v_n \in \mathbb{R}^2$ with $|v_n| \le \frac14$ that represents $f_A^n(x) - f_A^n(y)$. Since $Av_n$ represents $f_A^{n+1}(x) - f_A^{n+1}(y)$, the vector $Av_n - v_{n+1}$ lies in $\mathbb{Z}^2$. The matrix $A$ is symmetric, so its Euclidean norm is $\lambda$, and $|Av_n - v_{n+1}| \le \frac{\lambda}{4} + \frac14 = 0.905 < 1$. The only integer vector of norm less than $1$ is $0$, so $v_{n+1} = Av_n$ for all $n$, and $v_n = A^n v_0$. Write $v_0 = a e_u + b e_s$. Then $A^n v_0 = a \lambda^n e_u + b \lambda^{-n} e_s$ is bounded for $n \to \infty$ only if $a = 0$, and for $n \to -\infty$ only if $b = 0$. So $v_0 = 0$ and $x = y$.
:::

Now let $h_1$ and $h_2$ both satisfy $h_i \circ g = f_A \circ h_i$, with $d(h_1(z), h_2(z)) \le \frac14$ for all $z$. For each $z$ and each $n \in \mathbb{Z}$, $f_A^n(h_i(z)) = h_i(g^n(z))$. So the orbits of $h_1(z)$ and $h_2(z)$ stay within $\frac14$ of each other, and $h_1(z) = h_2(z)$ by @prop:sst-expansive.

::: check chk:sst-cat-map
1. Compute $f_A(0.3, 0.9)$ and $f_A^{-1}(0.3, 0.9)$ for the cat map.
2. Find $\det(A^3 - I)$ from $A^3$, and check @eq:sst-cat-count for $k = 3$.
3. Is the map of the torus given by $\left(\begin{smallmatrix} 1 & 1 \\ 0 & 1 \end{smallmatrix}\right)$ a hyperbolic toral automorphism? Which of its points are periodic?
:::
