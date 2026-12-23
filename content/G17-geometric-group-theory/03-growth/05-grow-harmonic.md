---
title: Harmonic functions on a group
---

For a solvable group we knew a homomorphism to $\mathbb{Z}$. For an arbitrary infinite group of polynomial growth we do not know one, and we have to find it. Kleiner's idea is to look for a larger class of functions first [@kleiner2010]. A homomorphism $f \colon G \to \mathbb{R}$ satisfies $f(xs) + f(xs^{-1}) = 2f(x)$. So $f(x)$ is the mean of the values at the neighbours of $x$. We keep only this property.

From now on the sides matter. The neighbours of $x$ are the $xs$, on the right. The group acts on functions from the left, by $(g \cdot f)(x) = f(g^{-1}x)$.

::: definition def:grow-harmonic (Harmonic function on a group)
Let $S$ be a finite symmetric generating set of $G$. A **harmonic function on a group** $G$ with respect to $S$ is a function $f \colon G \to \mathbb{R}$ with
$$ f(x) = \frac{1}{|S|} \sum_{s \in S} f(xs) \qquad \text{for all } x \in G . $$ {#eq:grow-harmonic}
:::

The function $f$ is Lipschitz with the constant $L$ if $|f(xs) - f(x)| \leq L$ for all $x \in G$ and $s \in S$. Then $|f(x) - f(y)| \leq L \, d(x, y)$ along a geodesic. We write $\operatorname{Lip}(f)$ for the least such $L$, and
$$ |\nabla f|^2(x) = \sum_{s \in S} |f(xs) - f(x)|^2 . $$ {#eq:grow-gradient}
If $f$ is harmonic, then so is $g \cdot f$, and $\operatorname{Lip}(g \cdot f) = \operatorname{Lip}(f)$. The reason is that $g^{-1}(xs) = (g^{-1}x)s$. So $G$ acts by linear maps on the space of the harmonic Lipschitz functions.

::: lemma lem:grow-maximum (Maximum principle)
1. A harmonic function that has a greatest value is constant. So a harmonic function with finitely many values is constant.
2. Let $G$ be infinite and $n \geq 1$. If $f \colon B(n) \to \mathbb{R}$ satisfies @eq:grow-harmonic for all $x \in B(n - 1)$, then $f$ takes its greatest value at an element of length $n$.
:::

::: proof
Let $f(x) = m$ be the greatest value. The mean of the numbers $f(xs) \leq m$ is $m$, so they are all equal to $m$. In part 1 we go on from $x$ along the edges and reach each element. In part 2 we do the same as long as we are in $B(n - 1)$. There is a path from $x$ to an element outside $B(n - 1)$. The first element on it that is not in $B(n - 1)$ has the length $n$, and $f$ has the value $m$ there.
:::

::: example ex:grow-harmonic (The plane and the Heisenberg group)
Let $S = \{ x^{\pm 1}, y^{\pm 1} \}$ in both groups.

On $\mathbb{Z}^2$ the functions $1$, $p$, $q$, $pq$ and $p^2 - q^2$ of $(p, q)$ are harmonic (@fig:grow-harmonic). The first three are Lipschitz, and the last two are not. There are no other Lipschitz ones except the combinations $\alpha + \beta p + \gamma q$. Indeed, for harmonic $f$ the difference $u(p, q) = f(p + 1, q) - f(p, q)$ is harmonic, since $\mathbb{Z}^2$ is abelian. If $f$ is Lipschitz, then $u$ is bounded, and a bounded harmonic function on $\mathbb{Z}^2$ is constant (@exr:grow-bounded-harmonic). The same holds for the other direction. So the harmonic Lipschitz functions form a space of dimension $3$.

On $H(\mathbb{Z})$ the four neighbours of $(p, q, r)$ are $(p \pm 1, q, r)$ and $(p, q \pm 1, r \pm p)$. So the functions $p$, $q$ and $r$ are harmonic. But $r$ is not Lipschitz, since it changes by $p$ along an edge.
:::

::: figure fig:grow-harmonic {fig=g17-grow-harmonic width=1.0}
Harmonic functions on $\mathbb{Z}^2$. (a) The values of $pq$. At $(2, 1)$ the value $2$ is the mean of the four values $3$, $1$, $4$ and $0$ around it. (b) The harmonic function on $B(10)$ with the values $1$, $0$, $-1$ on the sphere for $q > 0$, $q = 0$, $q < 0$, computed by @alg:grow-harmonic. Blue is positive and red is negative, and a larger dot has a larger modulus.
:::

## The averaging operator

Let $\ell^2(G)$ be the Hilbert space of the functions $f \colon G \to \mathbb{C}$ with $\|f\|^2 = \sum |f(x)|^2 < \infty$. For $g \in G$ let $(\rho(g)f)(x) = f(xg)$. This is a unitary operator, $\rho(gh) = \rho(g)\rho(h)$, and the adjoint of $\rho(g)$ is $\rho(g^{-1})$. Let
$$ A = \frac{1}{|S|} \sum_{s \in S} \rho(s) , \qquad \Delta = 1 - A . $$
Since $S$ is symmetric, $A$ and $\Delta$ are self-adjoint. From $\|\rho(s)f - f\|^2 = 2\|f\|^2 - 2 \operatorname{Re} \langle f, \rho(s)f \rangle$ we get
$$ \langle f, \Delta f \rangle = \frac{1}{2|S|} \sum_{s \in S} \| \rho(s)f - f \|^2 \geq 0 . $$ {#eq:grow-energy}
So $\Delta$ is positive. A function is harmonic if $\Delta f = 0$. But in $\ell^2(G)$ this gives nothing new.

::: lemma lem:grow-laplacian (The operator $\Delta$)
Let $G$ be infinite.

1. $\Delta$ is injective on $\ell^2(G)$.
2. If $G$ has subexponential growth, then for each $\epsilon > 0$ there is $f \in \ell^2(G)$ with $\|f\| = 1$ and $\langle f, \Delta f \rangle < \epsilon$.
:::

::: proof
*1.* If $\Delta f = 0$, then $\rho(s)f = f$ for all $s \in S$ by @eq:grow-energy. So $f$ is constant, and a constant function on an infinite group is in $\ell^2(G)$ only if it is $0$.

*2.* Let $1_{B(n)}$ be the function with the value $1$ on $B(n)$ and $0$ elsewhere. Its norm squared is $b(n)$. The function $\rho(s)1_{B(n)}$ belongs to the set $B(n)s^{-1}$, which lies in $B(n + 1)$ and also has $b(n)$ elements. So at most $b(n + 1) - b(n)$ elements are in $B(n)s^{-1}$ and not in $B(n)$, and as many are in $B(n)$ and not in $B(n)s^{-1}$. By @eq:grow-energy the function $f = b(n)^{-1/2} \, 1_{B(n)}$ has
$$ \langle f, \Delta f \rangle \leq \frac{1}{2|S|} \cdot |S| \cdot \frac{2(b(n + 1) - b(n))}{b(n)} = \frac{b(n + 1)}{b(n)} - 1 . $$
If this were at least $\epsilon$ for all $n$, then $b(n) \geq (1 + \epsilon)^n$, and $G$ would have exponential growth.
:::

## Existence

The functions of part 2 are almost harmonic for the norm, but they are flat. We need functions with a slope that is not small. The square root of $\Delta$ makes the balance, since $\|\sqrt\Delta f\|^2 = \langle f, \Delta f \rangle$ is the sum of the squares of the slopes.

::: theorem thm:grow-harmonic-exists (Harmonic Lipschitz functions exist)
Let $G$ be an infinite finitely generated group with subexponential growth, and $S$ a finite symmetric generating set. Then there is a harmonic Lipschitz function $F \colon G \to \mathbb{R}$ that is not constant.
:::

::: proof
*Step 1: functions with slope $1$ and small $\Delta f$.* By @prop:gelf-square-root there is a positive operator $R$ on $\ell^2(G)$ with $R^2 = \Delta$. So $\|Rf\|^2 = \langle f, \Delta f \rangle$. If $Rf = 0$, then $\Delta f = 0$ and $f = 0$. So $R$ is self-adjoint and injective, and by @prop:sptr-kernel-range its range is dense. We claim that for each $k \geq 1$ there is $f_k$ with
$$ \| R f_k \| = 1 , \qquad \| \Delta f_k \| \leq \frac1k . $$ {#eq:grow-sequence}
Suppose that there is none for some $k$. For $h = Rf \neq 0$ in the range this says that $\|Rh\| = \|\Delta f\| > \frac1k \|h\|$. The range is dense and $R$ is continuous, so $\|Rh\| \geq \frac1k \|h\|$ for all $h \in \ell^2(G)$. Then $\langle h, \Delta h \rangle = \|Rh\|^2 \geq k^{-2} \|h\|^2$ for all $h$, against part 2 of @lem:grow-laplacian.

*Step 2: functions on $G$.* By @eq:grow-energy the sum of the numbers $\| \rho(s) f_k - f_k \|^2$ over $s \in S$ is $2|S| \cdot \|Rf_k\|^2 = 2|S|$. So for each $k$ one of them is at least $2$. One $s_0 \in S$ occurs for infinitely many $k$, and we keep only these $k$. Let $v_k$ be the unit vector in the direction of $\rho(s_0) f_k - f_k$, and
$$ F_k(g) = \operatorname{Re} \langle v_k, \rho(g) f_k - f_k \rangle \qquad \text{for } g \in G . $$
Then $F_k(1) = 0$ and $F_k(s_0) = \| \rho(s_0) f_k - f_k \| \geq \sqrt2$. For $s \in S$ we have
$$ F_k(gs) - F_k(g) = \operatorname{Re} \langle v_k, \rho(g) (\rho(s) f_k - f_k) \rangle . $$
Since $\rho(g)$ is unitary, the modulus of this number is at most $\| \rho(s) f_k - f_k \| \leq \sqrt{2|S|}$. The mean over $s$ is $-\operatorname{Re} \langle v_k, \rho(g) \Delta f_k \rangle$, and its modulus is at most $\| \Delta f_k \| \leq \frac1k$.

*Step 3: a limit.* For each $g$ the numbers $F_k(g)$ are bounded by $\sqrt{2|S|} \, |g|$. Let $g_1, g_2, \dots$ be a list of the elements of $G$. Choose a subsequence of the $F_k$ that converges at $g_1$, a subsequence of it that converges at $g_2$, and so on. The diagonal sequence converges at each $g$ to a number $F(g)$. The three facts of Step 2 go to the limit. So $\operatorname{Lip}(F) \leq \sqrt{2|S|}$, $F$ is harmonic, $F(1) = 0$ and $F(s_0) \geq \sqrt2$.
:::

The function $F$ comes from a limit, and we do not know a formula for it. It need not be a homomorphism. The next section shows that there are few such functions.

## Harmonic functions on a ball

On a ball we can compute. Choose any values on the sphere of radius $n$. There is exactly one function on $B(n)$ with these values that is harmonic at the points of $B(n - 1)$. To see this, let $E(f)$ be the sum of $|f(xs) - f(x)|^2$ over all $x \in B(n - 1)$ and $s \in S$, where an edge inside $B(n - 1)$ counts one half for each direction. $E$ is a quadratic function of the values inside, and it is least where all its partial derivatives are $0$. This is @eq:grow-harmonic. There is a least value, and two solutions have a difference with the values $0$ on the sphere, which is $0$ by @lem:grow-maximum.

::: algorithm alg:grow-harmonic (Harmonic extension)
*Input:* the elements of $B(n)$ with their neighbours, and values $f(x)$ for $|x| = n$. *Output:* the harmonic function on $B(n)$ with these values.

1. Choose start values for $|x| < n$. Compute $r(x) = \sum_s (f(xs) - f(x))$ for these $x$, and let $p = r$.
2. While $\|r\|$ is larger than a given bound, move $f$ in the direction $p$ to the place where $E$ is least, compute the new $r$, and take a new direction $p$ by the rule of the [[conjugate-gradient|conjugate gradients]].
:::

One round of step 2 needs about $|S| \, b(n - 1)$ operations. Without errors of rounding the method would end after at most $b(n - 1)$ rounds. In practice far fewer are enough.

```go file=examples/G17/growth/harmonic.go region=harmonic
// Extend changes f[0], ..., f[m-1] so that f is harmonic at these points.
// The other values stay. next[x] has the places of the points xs. It makes
// the sum of the squares (f(xs) - f(x))^2 least by conjugate gradients.
func Extend(next [][]int, m int, f []float64, eps float64) {
    slope := func(f []float64) []float64 {
        r := make([]float64, m)
        for x := range r {
            for _, y := range next[x] {
                r[x] += f[y] - f[x]
            }
        }
        return r
    }
    r := slope(f)
    p := make([]float64, len(f)) // the direction of a step, 0 on the sphere
    copy(p, r)
    for size := dot(r, r); size > eps*eps; {
        q := slope(p)
        step := -size / dot(q, p[:m])
        for x := range r {
            f[x] += step * p[x]
            r[x] += step * q[x]
        }
        last := size
        size = dot(r, r)
        for x := range r {
            p[x] = r[x] + size/last*p[x]
        }
    }
}
```

If we give the values of $r$ on the sphere of $B(9)$ in $H(\mathbb{Z})$, the program finds $r$ on the whole ball, as it must.

::: check chk:grow-harmonic
1. Is $p^2 + q^2$ harmonic on $\mathbb{Z}^2$? Is $p^3 - 3pq^2$?
2. Which harmonic functions does a finite group have?
3. Let $u$ be harmonic on $G$ and $g \in G$. Is $x \mapsto u(xg)$ always harmonic?
:::
