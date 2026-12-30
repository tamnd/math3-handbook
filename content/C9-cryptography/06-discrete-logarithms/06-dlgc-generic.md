---
title: Generic algorithms
---

How fast can anyone find $x$ from $g^x$? This section looks at the methods that use only the group law, and so work in every group. Three of them need about $\sqrt{q}$ operations in a group of order $q$. Then Shoup's theorem shows that no method of this kind can do much better. The next section shows a method that is not of this kind.

## Three square-root methods

The baby-step giant-step method of T1 (@alg:ord-bsgs) stores the baby steps $g^j$ for $0 \le j < m$ with $m = \lceil \sqrt{q} \rceil$, and then computes the giant steps $h g^{-im}$ until one of them is in the table. It uses at most $2m$ operations and a table of $m$ elements. For $q$ near $2^{256}$ the table would hold about $2^{128}$ elements, which no machine can store.

The rho method of T4 needs almost no memory. It walks through elements of the form $g^{a_i} h^{b_i}$, where each step depends only on the element, until an element repeats. A repeat $g^{a_i} h^{b_i} = g^{a_j} h^{b_j}$ gives $(a_i - a_j) \equiv x (b_j - b_i) \pmod q$, which gives $x$ when $b_i \ne b_j$. If the walk behaves like a random map, the number of distinct elements before the first repeat has the mean $\sqrt{\pi q/2} + O(1)$ by @thm:eccr-rho-bound. For the running group this is $\sqrt{\pi \cdot 1019/2} \approx 40.0$. The walk is not a random map, so we measure it. @fig:dlgc-generic shows the mean over 300 walks for ten prime orders from $2^{11}$ to $2^{20}$. Each walk multiplies by one of 32 fixed elements $g^a h^b$, and a hash of the current element chooses which. All ten means lie within 5 percent of $\sqrt{\pi q/2}$.

```go file=examples/C9/dlog/dlog.go region=rho
// RhoLength runs a walk with 32 multipliers g^a h^b from a random start
// g^a0 h^b0 in the subgroup of order q modulo p, and returns the number of
// distinct elements before the first repeat: the length of the tail and the
// cycle of the rho.
func RhoLength(p, q, g, h int64, rnd *rand.Rand) int {
    var mult [32]int64
    for i := range mult {
        mult[i] = powMod(g, rnd.Int63n(q), p) * powMod(h, rnd.Int63n(q), p) % p
    }
    y := powMod(g, rnd.Int63n(q), p) * powMod(h, rnd.Int63n(q), p) % p
    seen := make(map[int64]bool)
    for !seen[y] {
        seen[y] = true
        y = y * mult[(uint64(y)*0x9E3779B1&0xFFFFFFFF)>>27] % p
    }
    return len(seen)
}
```

::: figure fig:dlgc-generic {fig=c9-dlgc-generic width=0.8}
The measured count of distinct elements before the first repeat of a rho walk, as the mean of 300 walks. The ten primes $q$ are the least ones above $2^{11}, \ldots, 2^{20}$ with $2q + 1$ also prime. The scales are logarithmic. The solid line is $\sqrt{\pi q/2}$, the mean for a random map. The dashed line is $\sqrt{q}$: by @thm:dlgc-generic-bound, a generic algorithm with fewer operations succeeds with probability at most about $\frac12$.
:::

Sometimes the logarithm is known to lie in a short interval $[\ell, u]$ of width $w = u - \ell$, for example when it has only a few bits. Then the rho method gains nothing, since it does not know where to look. The **kangaroo method** of Pollard [@pollard1978] uses about $2\sqrt{w}$ operations and little memory. It sends two kangaroos along the group. Each jump depends only on the place where the kangaroo stands, so two kangaroos that land on the same place follow the same path from then on. A tame kangaroo starts at the known place $g^u$, jumps for a while, and leaves a trap where it stops. A wild kangaroo starts at the unknown place $h = g^x$ and jumps in the same way. If it lands anywhere on the path of the tame kangaroo, it follows that path into the trap, and the two distances give $x$.

::: algorithm alg:dlgc-kangaroo (The kangaroo method)
1. input: $g$ of order $q$, an element $h = g^x$ with $\ell \le x \le u$, a number $k$ of jump sizes, a number $N$ of tame jumps
2. let $s_j = 2^j$ for $0 \le j < k$, and for an element $y$ let $j(y)$ be the residue of $y$ modulo $k$
3. $y := g^u$ and $d := 0$; repeat $N$ times: $d := d + s_{j(y)}$ and $y := y\, g^{s_{j(y)}}$
4. $\mathit{trap} := y$
5. $z := h$ and $D := 0$
6. while $D \le u - \ell + d$:
7. $\quad$ if $z = \mathit{trap}$: return $(u + d - D) \bmod q$
8. $\quad$ $D := D + s_{j(z)}$ and $z := z\, g^{s_{j(z)}}$
9. return failure, and try again with other jump sizes
:::

If the algorithm returns a value, it is right: then $g^{x + D} = z = \mathit{trap} = g^{u + d}$, so $x \equiv u + d - D \pmod q$. When $D > u - \ell + d$, the wild kangaroo stands at $x + D > u + d$, past the trap, and it can no longer land on it. Why does it meet the tame path at all? With a mean jump of size $\mu$, the tame kangaroo lands on about one place in every $\mu$. Once the wild kangaroo has reached the stretch of the tame path, each of its jumps lands on a tame place with probability about $1/\mu$. For a uniform $x$ the wild kangaroo starts about $w/2$ behind the tame one. So it needs about $w/(2\mu)$ jumps to reach the path and about $\mu$ more to land on it, while the tame kangaroo makes about $\mu$ jumps. The total $w/(2\mu) + 2\mu$ is smallest at $\mu = \sqrt{w}/2$, where it is $2\sqrt{w}$. This is a heuristic count and not a theorem, and so we measure again.

::: example ex:dlgc-kangaroo (A run of the kangaroos)
In the running group we look for $x$ with $4^x = 572$, and we only use $0 \le x \le 1018$. Take $k = 7$, so the jumps are $1, 2, 4, \ldots, 64$ with mean $127/7 \approx 18.1$, near $\sqrt{1018}/2 \approx 16$, and $N = 48$. The tame kangaroo starts at $4^{1018}$. After 48 jumps it has gone the distance $d = 1008$ and stands at $4^{2026} = 837$, the trap. The wild kangaroo starts at $572$. Its eleventh jump brings it to $4^{123 + 108} = 4^{231}$, and $231 \equiv 1250 \pmod{1019}$ is the fifth place of the tame kangaroo. From there it follows the tame path, and it reaches the trap after 54 jumps in all, at the distance $D = 884$. So
$$ x = (1018 + 1008 - 884) \bmod 1019 = 1142 \bmod 1019 = 123 , $$
after $48 + 54 = 102$ jumps. @fig:dlgc-kangaroos shows both paths. Over all 1019 targets the same settings find every logarithm, with a mean of $89.3$ jumps, which is $2.80\sqrt{q}$, and at most 123 jumps.
:::

::: figure fig:dlgc-kangaroos {fig=c9-dlgc-kangaroos width=0.7}
The kangaroos of @ex:dlgc-kangaroo. The places are the exponents modulo 1019, clockwise from 0 at the top, and a dot marks each landing place. The tame kangaroo (outer circle) starts at $4^{1018}$ and goes almost once round to the trap $837 = 4^{2026}$. The wild kangaroo (inner circle) starts at $h = 572 = 4^{123}$. At 231 it lands on a tame place, and from there it takes the same jumps to the trap.
:::

```go file=examples/C9/dlog/dlog.go region=kangaroo
// Kangaroo looks for x in [lo, hi] with g^x = h modulo p, where g has order
// q. The jumps are 1, 2, 4, ..., 2^(k-1), and an element y jumps by the entry
// y mod k. The tame kangaroo starts at g^hi and makes n jumps; its last place
// is the trap. The wild kangaroo starts at h and jumps until it lands on the
// trap or has gone past it. The result is x mod q, whether it was found, and
// the number of jumps of both kangaroos.
func Kangaroo(p, q, g, h, lo, hi int64, k, n int) (x int64, ok bool, jumps int) {
    step := make([]int64, k)
    mult := make([]int64, k)
    for j := range step {
        step[j] = int64(1) << j
        mult[j] = powMod(g, step[j], p)
    }
    y, d := powMod(g, hi, p), int64(0)
    for i := 0; i < n; i++ {
        j := y % int64(k)
        y, d = y*mult[j]%p, d+step[j]
    }
    trap, dtrap := y, d
    w, dw := h, int64(0)
    jumps = n
    for dw <= hi-lo+dtrap {
        if w == trap {
            return ((hi+dtrap-dw)%q + q) % q, true, jumps
        }
        j := w % int64(k)
        w, dw = w*mult[j]%p, dw+step[j]
        jumps++
    }
    return 0, false, jumps
}

func powMod(b, e, m int64) int64 {
    r := int64(1)
    b %= m
    for ; e > 0; e >>= 1 {
        if e&1 == 1 {
            r = r * b % m
        }
        b = b * b % m
    }
    return r
}
```

## Shoup's lower bound

The three methods above use the elements only through the group law and tests of equality. We now make this precise and prove that $\sqrt{q}$ operations are needed for every such method. The model is due to Shoup [@shoup1997].

Let $S$ be a set of bit strings with at least $q$ elements. An encoding is an injective map $\sigma : \mathbb{Z}/q\mathbb{Z} \to S$, and $\sigma(i)$ stands for the element $g^i$. A **generic algorithm** gets the two strings $\sigma(1)$ and $\sigma(x)$, which stand for $g$ and $h$. It may call an oracle that, given two strings $\sigma(i)$ and $\sigma(j)$ that it has received and a sign, returns $\sigma(i + j)$ or $\sigma(i - j)$. Each call counts as one group operation. The algorithm may compare the strings that it holds, and it may compute with them as it likes, but it learns nothing else about the group. In the generic discrete logarithm game, $\sigma$ is uniform among all injective maps, $x$ is uniform in $\mathbb{Z}/q\mathbb{Z}$, and the algorithm wins if it returns $x$. This is the **generic group model**. The baby-step giant-step, rho and kangaroo methods are generic algorithms: they only multiply elements and compare them, and a hash of an element is a function of its string.

::: theorem thm:dlgc-generic-bound (Shoup's bound)
Let $q$ be a prime. A generic algorithm that makes at most $m$ oracle calls finds the discrete logarithm in the generic group model with probability at most
$$ \frac{(m + 2)^2/2 + 1}{q} . $$ {#eq:dlgc-generic-bound}
So a generic algorithm that succeeds with probability at least $\frac12$ makes at least $\sqrt{q - 2} - 2$ oracle calls.
:::

The plan of the proof has three steps.

1. Each string that the algorithm holds stands for a polynomial $a + bX$ in an unknown $X$, evaluated at $X = x$. In a second game the oracle answers by these polynomials and never uses $x$, which it draws only at the end.
2. The two games differ only when two different polynomials take the same value at $x$. Their difference is a nonzero polynomial of degree at most 1. It has at most one root, so each pair costs at most $1/q$.
3. In the second game the answer is independent of $x$, so it is right with probability $1/q$.

::: proof
Step 1. In the game $\mathsf{G}_0$ the oracle keeps a list of pairs $(F_k, s_k)$, where $F_k = a_k + b_k X$ is a polynomial over $\mathbb{Z}/q\mathbb{Z}$ and $s_k$ is a string. It starts with $(1, s_1)$ and $(X, s_2)$, where $s_1$ is uniform in $S$. If $x = 1$ then $s_2 = s_1$, and otherwise $s_2$ is uniform among the other strings of $S$. On a call with $s_i$, $s_j$ and a sign it forms $F = F_i \pm F_j$. If $F(x) = F_k(x)$ for some $k$ on the list, it returns $s_k$. Otherwise it returns a string drawn uniformly from the strings of $S$ not yet used. In both cases it adds $(F, \cdot)$ to the list with the string returned. This is the generic game: drawing $\sigma$ value by value, as it is needed, gives the same law as drawing the uniform injective map first, and $F(x)$ is the exponent of the answer.

The game $\mathsf{G}_1$ is the same, except that the test is $F = F_k$ as polynomials, in place of $F(x) = F_k(x)$. It never looks at $x$, and it draws $x$ after the algorithm has returned its answer. Run both games with the same $x$, the same random choices of the algorithm and the same fresh strings. Let $E$ be the event that in $\mathsf{G}_1$ two different polynomials $F_j \ne F_k$ on the final list have $F_j(x) = F_k(x)$. If $E$ does not happen, then for every pair on the list the test of $\mathsf{G}_0$ and the test of $\mathsf{G}_1$ give the same result. So the two games give the same strings, the same list and the same answer. By the difference lemma (@lem:secd-difference), the probabilities of winning in the two games differ by at most $\Pr[E]$.

Step 2. The list has at most $m + 2$ entries, so it has at most $\binom{m+2}{2} = (m + 2)(m + 1)/2$ pairs. In $\mathsf{G}_1$ the list does not depend on $x$, and $x$ is uniform and drawn last. Fix a pair with $F_j \ne F_k$. Then $F_j - F_k = a + bX$ is not the zero polynomial. If $b = 0$, then $a \ne 0$ and there is no root. If $b \ne 0$, the only root is $-a/b$, since $q$ is prime and $b$ is invertible. So $\Pr[F_j(x) = F_k(x)] \le 1/q$, and the union bound gives $\Pr[E] \le (m + 2)(m + 1)/(2q)$.

Step 3. In $\mathsf{G}_1$ the answer of the algorithm is fixed before $x$ is drawn, so it equals $x$ with probability $1/q$. Hence the probability of winning in $\mathsf{G}_0$ is at most
$$ \frac{1}{q} + \frac{(m + 2)(m + 1)}{2q} \le \frac{(m + 2)^2/2 + 1}{q} . $$
For the last claim, a bound of at least $\frac12$ means $(m + 2)^2 \ge q - 2$.
:::

For $q = 1019$ the bound is $0.503$ at $m = 30$ and $0.9946$ at $m = 43$, so no generic algorithm with 43 operations is sure to win. The rho method needs about 40 steps on average, which is close to the bound. For $q$ near $2^{256}$ a generic algorithm needs about $2^{128}$ operations for a fair chance. This is the reason why groups of 256 bits are used for 128 bits of security. A bound of the same form holds for the computational problem (@exr:dlgc-generic-cdh).

The theorem says nothing about algorithms that look at the strings. In $(\mathbb{Z}/p\mathbb{Z})^\times$ an element is a number, and a number can be factored. That is the method of the next section. On the curves over prime fields that Chapter 7 recommends, no such method is known as of 2026, and the best known algorithms are generic ones. This is a fact about what is known at a date, not a theorem.

::: check chk:dlgc-generic
What does @eq:dlgc-generic-bound give for $q = 1019$ and $m = 20$ operations? How large is $\sqrt{\pi q/2}$ for $q = 1048889$, the largest order in @fig:dlgc-generic?
:::
