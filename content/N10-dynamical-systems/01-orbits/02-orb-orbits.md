---
title: Orbits
---

The orbit of a point is the list of its states, one for each step. This section names the orbits and the sets that orbits do not leave, and it carries the $\omega$-limit sets of N4 over to maps. It ends with a program that finds the cycle at the end of an orbit.

## Forward and backward orbits

::: definition def:orb-forward-orbit (Orbits)
Let $f \colon X \to X$ be a map and $x \in X$. The **forward orbit** of $x$ is the set $O^+(x) = \{ f^n(x) : n \ge 0 \}$. If $f$ is a homeomorphism, the **backward orbit** of $x$ is $O^-(x) = \{ f^{-n}(x) : n \ge 0 \}$, and the orbit of $x$ is $O(x) = O^+(x) \cup O^-(x)$.
:::

We also call the sequence $x_n = f^n(x)$ the orbit of $x$ under $f$, and we draw it as a time series, the points $(n, x_n)$, as in @fig:orb-opening. The set forgets the order, and the sequence keeps it. When $f$ is not one to one, a point can have many preimages, or none, and there is no backward orbit. Two forward orbits can then merge: for the tent map, $T(\frac14) = T(\frac34) = \frac12$.

The orbits of a homeomorphism behave like the orbits of a flow (@def:exu-orbit). If two of them meet, they are equal, since $f^m(x) = f^n(y)$ gives $y = f^{m - n}(x)$. So the orbits cut $X$ into disjoint pieces.

::: example ex:orb-squaring
Let $f(x) = x^2$ on $\mathbb{R}$. Then $f^n(x) = x^{2^n}$. For $|x| < 1$ the orbit tends to $0$, for $|x| > 1$ it tends to $\infty$, the point $1$ is fixed, and $-1$ goes to $1$ in one step. The orbit of $x \in (0, 1)$ decreases, and the number of correct digits of $0$ doubles at each step: $0.5, 0.25, 0.0625, 0.0039, 1.5 \cdot 10^{-5}$.
:::

## Invariant sets

A set $A \subseteq X$ is *forward invariant* under $f$ if $f(A) \subseteq A$, and it is *invariant* if $f(A) = A$. These are the words of N4 for flows (@def:exu-invariant), with the time-$n$ maps in place of the time-$t$ maps. A forward orbit is forward invariant, and an orbit of a homeomorphism is invariant. For the logistic map with $0 < \mu \le 4$ the interval $[0, 1]$ is forward invariant, since $\mu x (1 - x) \le \mu/4 \le 1$ there. For $\mu = 4$ it is invariant, since $f_4(\frac12) = 1$ and the image of $[0, 1]$ is connected.

The closure of an invariant set is invariant when $X$ is compact: by continuity $f(\overline{A}) \subseteq \overline{f(A)} = \overline{A}$, and $f(\overline{A})$ is a compact set that contains $f(A) = A$, so it contains $\overline{A}$.

## Limit sets

The $\omega$-limit set of a point, from @def:pbt-omega-limit of N4, has a version for maps.

::: definition def:orb-omega-limit (Limit set of a map)
Let $f \colon X \to X$ be continuous and $x \in X$. The $\omega$-limit set $\omega(x)$ is the set of points $q \in X$ for which there are integers $n_k \to \infty$ with $f^{n_k}(x) \to q$.
:::

For a homeomorphism the $\alpha$-limit set $\alpha(x)$ is the $\omega$-limit set of $x$ for $f^{-1}$. A point $q$ lies in $\omega(x)$ when the orbit of $x$ comes back near $q$ again and again, at arbitrarily late times. In @fig:orb-opening, $\omega(0.2)$ is the fixed point for $\mu = 2.8$ and the two points of the $2$-cycle for $\mu = 3.3$. For the squaring map of @ex:orb-squaring, $\omega(x) = \{ 0 \}$ for $|x| < 1$ and $\omega(x)$ is empty for $|x| > 1$.

::: remark
The proofs of @thm:pbt-limit-set carry over to maps, with integer times. They give
$$ \omega(x) = \bigcap_{N \ge 0} \overline{ \{ f^n(x) : n \ge N \} } , $$ {#eq:orb-omega-intersection}
so $\omega(x)$ is closed. If the forward orbit of $x$ lies in a compact set $K$, then $\omega(x)$ is a nonempty compact subset of $K$, it is invariant, and the distance from $f^n(x)$ to $\omega(x)$ tends to $0$. For invariance, if $f^{n_k}(x) \to q$ then $f^{n_k + 1}(x) \to f(q)$, and a subsequence of $f^{n_k - 1}(x)$ converges to a point $r$ with $f(r) = q$. One property is lost: $\omega(x)$ need not be connected. The flow of N4 moves continuously from one point of the limit set to the next, and a map jumps, as the $2$-cycle for $\mu = 3.3$ shows.
:::

## Finding the cycle at the end of an orbit

A point whose forward orbit is finite runs, after some steps, into a cycle: there are a first $\mu \ge 0$ and a least $\lambda \ge 1$ with $f^{\mu + \lambda}(x) = f^\mu(x)$. The number $\mu$ is the preperiod and $\lambda$ is the period. The doubling map and the tent map send the rational numbers of $[0, 1]$ with the denominator $q$ to rational numbers whose denominator divides $q$. There are finitely many of them, so every rational point has a finite orbit. To find $\mu$ and $\lambda$ one could store the orbit and look for the first repetition. Floyd's method needs no memory. A slow pointer moves one step at a time and a fast one two steps, until they meet inside the cycle.

::: algorithm alg:orb-orbit (The cycle of an orbit, by Floyd's method)
1. input: a map $f$ on a set whose points compare exactly, a point $x_0$ and a bound $M$
2. $s \leftarrow f(x_0)$, $r \leftarrow f(f(x_0))$, $k \leftarrow 1$
3. while $s \ne r$: if $k > M$, stop with an error; otherwise $s \leftarrow f(s)$, $r \leftarrow f(f(r))$, $k \leftarrow k + 1$
4. $s \leftarrow x_0$, $\mu \leftarrow 0$; while $s \ne r$: $s \leftarrow f(s)$, $r \leftarrow f(r)$, $\mu \leftarrow \mu + 1$
5. $\lambda \leftarrow 1$, $r \leftarrow f(s)$; while $r \ne s$: $r \leftarrow f(r)$, $\lambda \leftarrow \lambda + 1$
6. return $\mu$ and $\lambda$
:::

After step 3 we have $f^k(x_0) = f^{2k}(x_0)$, so $k \ge \mu$ and $\lambda$ divides $k$. In step 4 the pointer $r$ starts at $f^k(x_0)$, and after $\mu$ steps it is at $f^{k + \mu}(x_0) = f^\mu(x_0)$, since $\lambda$ divides $k$. So both pointers first meet at $f^\mu(x_0)$. Step 5 counts the cycle. The function `Floyd` of the Go package `iterate` follows the algorithm, for any map on a type whose values compare exactly.

```go file=examples/N10/iterate/iterate.go region=floyd
slow, fast := f(x0), f(f(x0))
for k := 1; slow != fast; k++ {
    if k > maxSteps {
        return 0, 0, ErrNoCycle
    }
    slow, fast = f(slow), f(f(fast))
}
// Now f^k(x0) = f^{2k}(x0), so lambda divides k. Restart one pointer
// at x0 and move both by one step: they meet at f^mu(x0).
slow = x0
for slow != fast {
    slow, fast = f(slow), f(fast)
    mu++
}
lambda = 1
for fast = f(slow); slow != fast; fast = f(fast) {
    lambda++
}
return mu, lambda, nil
```

The tests of the package run `Floyd` on the doubling map for every rational $p/q$ with $q \le 200$, in lowest terms. Write $q = 2^e q'$ with $q'$ odd. The preperiod is $e$, and the period is the order of $2$ modulo $q'$, the least $\lambda \ge 1$ with $2^\lambda \equiv 1 \pmod{q'}$. For example $\frac{1}{12}$ has the preperiod $2$ and the period $2$: its orbit is $\frac1{12}, \frac16, \frac13, \frac23, \frac13, \ldots$. For the tent map the tests find the preperiod $1$ and the period $3$ for $\frac17$, whose orbit is $\frac17, \frac27, \frac47, \frac67, \frac27, \ldots$.

::: check chk:orb-orbits
1. Find the orbit of $\frac15$ under $D$ and under $T$. What are the preperiod and the period in each case?
2. Find $\omega(x)$ for every $x \in \mathbb{R}$ under $f(x) = x/2$ and under $f(x) = -x$.
3. Is $[0, \frac12]$ forward invariant under the tent map? Is $\{ 0, \frac23 \}$ invariant?
:::
