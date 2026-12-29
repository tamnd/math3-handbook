---
title: Linear extensions
---

## Ranks in a partial order

Let $P$ be a finite set with $n \ge 2$ elements and a partial order $<$. A linear extension of $P$ is a bijection $\sigma : P \to \{1, \dots, n\}$ such that $a < b$ implies $\sigma(a) < \sigma(b)$. It lists the elements in an order that respects $<$. Fix an element $z \in P$, and let $N_i$ be the number of linear extensions with $\sigma(z) = i$.

For an example, let $P = \{0, 1, \dots, 5\}$ with the relations $0 < 1 < 2$, $3 < 4 < 5$ and $0 < 4$. @fig:alfe-poset shows its diagram and two of its $16$ linear extensions. For $z = 4$ the numbers $N_1, \dots, N_6$ are $0, 0, 6, 6, 4, 0$, and for $z = 1$ they are $0, 4, 6, 4, 2, 0$. In both cases $N_i^2 \ge N_{i-1} N_{i+1}$. The program below counts the extensions by a recursion over the sets of elements that come first.

::: figure fig:alfe-poset {fig=g26-alfe-poset width=0.9}
(a) The diagram of the order on $\{0, \dots, 5\}$ with $0 < 1 < 2$, $3 < 4 < 5$ and $0 < 4$. A line goes up from $a$ to $b$ when $a < b$ and no element lies between them. (b) Two linear extensions, $0, 3, 4, 1, 5, 2$ and $0, 1, 3, 2, 4, 5$, with the element $4$ in places $3$ and $5$.
:::

```go file=examples/G26/alexandrov/alexandrov.go region=extensions
// ExtensionRows counts the linear extensions of the poset on 0, ..., n-1
// with the relations less[k][0] < less[k][1]. It returns the total and the
// row N with N[i-1] the number of extensions that put z in place i.
func ExtensionRows(n int, less [][2]int, z int) (int64, []int64) {
    pred := make([]int, n) // pred[v]: the set of elements directly below v
    for _, r := range less {
        pred[r[1]] |= 1 << r[0]
    }
    full := 1<<n - 1
    // f[S]: the number of ways to list S first; g[S]: to list the rest last.
    f := make([]int64, 1<<n)
    g := make([]int64, 1<<n)
    f[0] = 1
    for S := 0; S <= full; S++ {
        if f[S] == 0 {
            continue
        }
        for v := 0; v < n; v++ {
            if S>>v&1 == 0 && pred[v]&^S == 0 {
                f[S|1<<v] += f[S]
            }
        }
    }
    g[full] = 1
    for S := full; S >= 0; S-- {
        for v := 0; v < n; v++ {
            if S>>v&1 == 0 && pred[v]&^S == 0 {
                g[S] += g[S|1<<v]
            }
        }
    }
    N := make([]int64, n)
    for S := 0; S <= full; S++ {
        if S>>z&1 == 0 && pred[z]&^S == 0 && f[S] > 0 {
            k := 0
            for v := 0; v < n; v++ {
                k += S >> v & 1
            }
            N[k] += f[S] * g[S|1<<z]
        }
    }
    return f[full], N
}
```

::: theorem thm:alfe-stanley (Stanley's inequality) {lean="none: Mathlib has no mixed volumes"}
For $1 < i < n$, $N_i^2 \ge N_{i-1} N_{i+1}$. The sequence $N_1, \dots, N_n$ has no internal zeros.
:::

Stanley proved this theorem in 1981 [@stanley1981] with the method below. The inequality is [@shenfeldvanhandel2023, Theorem 15.1], and the zeros are described in [@shenfeldvanhandel2023, Lemma 15.2]. We give our own proof.

## Sections of the order polytope

We work in the space $\mathbb{R}^{P \setminus \{z\}}$ of dimension $n - 1$. For $0 \le s \le 1$ let $K_s$ be the set of points $t$ with
$$ 0 \le t_a \le 1 , \quad t_a \le t_b \text{ for } a < b , \quad t_a \le s \text{ for } a < z , \quad t_b \ge s \text{ for } z < b , $$
for all $a, b \ne z$. It is the section at $t_z = s$ of the order polytope, the set of $t \in [0, 1]^P$ with $t_a \le t_b$ for $a < b$. The set $K_s$ is a bounded polyhedron, so it is a polytope by @thm:pltp-main. It contains the point with all coordinates $s$.

::: lemma lem:alfe-sections (The sections are a Minkowski segment) {lean="none: Mathlib has no Minkowski sums of polytopes in this form"}
For $0 \le s \le 1$,

1. $K_s = (1 - s) K_0 + s K_1$;
2. $\displaystyle \operatorname{vol}(K_s) = \sum_{i=1}^n N_i \, \frac{s^{i-1} (1 - s)^{n-i}}{(i - 1)! \, (n - i)!}$.
:::

::: proof

1. Let $w \in K_0$ and $y \in K_1$, and let $t = (1 - s) w + s y$. The relations $0 \le t_a \le 1$ and $t_a \le t_b$ are linear, so they hold. For $a < z$ we have $w_a = 0$ and $y_a \le 1$, so $t_a \le s$. For $z < b$ we have $w_b \ge 0$ and $y_b = 1$, so $t_b \ge s$. Conversely let $t \in K_s$ with $0 < s < 1$, and let $w_a = \max\{(t_a - s)/(1 - s), 0\}$ and $y_a = \min\{t_a / s, 1\}$. If $t_a \ge s$, then $(1 - s) w_a + s y_a = (t_a - s) + s = t_a$. If $t_a < s$, it is $0 + t_a$. Both maps are increasing from $[0, 1]$ to $[0, 1]$. The first one maps all $t_a \le s$ to $0$, so $w \in K_0$. The second one maps all $t_b \ge s$ to $1$, so $y \in K_1$.
2. Remove from $K_s$ the points with two equal coordinates or with a coordinate equal to $s$. They lie in finitely many hyperplanes, so they have volume $0$. For each other point $t$, put $s$ at the place of $z$. The order of the $n$ numbers is a linear extension $\sigma$, since $a < b$ gives $t_a < t_b$. The points with the extension $\sigma$ and $\sigma(z) = i$ form the set where the coordinates below $s$ increase in the order of $\sigma$ from $0$ to $s$, and the others from $s$ to $1$. This set is a product of two simplices. The first one has dimension $i - 1$ and the volume $s^{i-1}/(i - 1)!$, since the $k!$ orders of the coordinates divide $[0, s]^k$ into $k!$ congruent parts. The second one has the volume $(1 - s)^{n-i}/(n - i)!$. Different extensions give disjoint sets.
:::

By @thm:brmk-sections, $\operatorname{vol}(K_s)^{1/(n-1)}$ is a concave function of $s$. This is a weaker statement than @thm:alfe-stanley.

::: proof (Proof of @thm:alfe-stanley)
For $n = 2$ there is nothing to prove, so let $n \ge 3$. By @eq:mixv-binomial in $\mathbb{R}^{n-1}$ and part 1 of @lem:alfe-sections,
$$ \operatorname{vol}(K_s) = \sum_{i=1}^n \binom{n-1}{i-1} s^{i-1} (1 - s)^{n-i} \, V(K_0[n - i], K_1[i - 1]) . $$
The polynomials $s^{i-1} (1 - s)^{n-i}$, $i = 1, \dots, n$, are linearly independent. Suppose $\sum_i c_i s^{i-1} (1 - s)^{n-i} = 0$, and let $i$ be the least index with $c_i \ne 0$. Divide by $s^{i-1}$ and let $s \to 0$; this gives $c_i = 0$, which is false. So we can compare the coefficients with part 2 of @lem:alfe-sections:
$$ N_i = (n - 1)! \, V(K_0[n - i], K_1[i - 1]) . $$ {#eq:alfe-stanley}
By @cor:alfe-log-concave with $m = n - 1$ in $\mathbb{R}^{n-1}$, the numbers $V(K_0[n - 1 - j], K_1[j])$, $j = 0, \dots, n - 1$, form a log-concave sequence without internal zeros. With $j = i - 1$ this is the claim.
:::

For the example with $z = 4$, part 2 of @lem:alfe-sections gives
$$ \operatorname{vol}(K_s) = \tfrac12 s^2 (1 - s)^3 + \tfrac12 s^3 (1 - s)^2 + \tfrac16 s^4 (1 - s) . $$
The element $4$ has two elements below it and one above it, so it can only take the places $3$, $4$ and $5$, and these are exactly the places with $N_i > 0$. @exr:alfe-zeros shows that this holds for every poset.

::: check chk:alfe-orders

1. For the chain $0 < 1 < 2$ and $z = 1$, describe $K_s$ and check part 2 of @lem:alfe-sections.
2. Let no two elements of $P$ be comparable. Find $N_i$.
3. In the proof of part 1 of @lem:alfe-sections, why do we need $0 < s < 1$?
:::
