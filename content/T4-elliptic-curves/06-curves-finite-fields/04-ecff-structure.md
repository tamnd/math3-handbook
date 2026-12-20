---
title: The group structure
---

The group $E(\mathbb{F}_q)$ is finite and abelian, so it is a product of cyclic groups by @thm:fab-structure. Chapter 2 promised that two factors suffice. This section proves it, and then finds orders of points fast with the help of Hasse's bound.

## Two cyclic factors

::: theorem thm:ecff-structure (The structure of the group)
Let $E$ be an elliptic curve over $\mathbb{F}_q$. There are integers $n_1, n_2 \ge 1$ with $n_1 \mid n_2$ and
$$ E(\mathbb{F}_q) \cong \mathbb{Z}/n_1 \times \mathbb{Z}/n_2 . $$
Moreover $p \nmid n_1$, $E[n_1] \subseteq E(\mathbb{F}_q)$ and $n_1 \mid q - 1$.
:::

::: proof
By @thm:fab-structure, $E(\mathbb{F}_q) \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ with $d_1 \mid d_2 \mid \dots \mid d_t$ and $d_1 \ge 2$. Suppose $t \ge 3$, and let $\ell$ be a prime dividing $d_1$. Then $\ell$ divides every $d_i$, and each factor has $\ell$ elements killed by $\ell$. So $E(\mathbb{F}_q)$ has at least $\ell^3$ points $P$ with $\ell P = O$. These lie in $E[\ell]$, which has $\ell^2$ points if $\ell \ne p$ and at most $p$ points if $\ell = p$, by @prop:ecff-degree (d). This is impossible, so $t \le 2$. With $n_1 = 1$ when $t \le 1$, we get the stated form.

If $p \mid n_1$, then $p \mid n_2$ and the points of order dividing $p$ form a group of order $p^2$, again impossible. So $p \nmid n_1$. The subgroup $\{P \in E(\mathbb{F}_q) : n_1P = O\}$ has $n_1^2$ elements, since $n_1 \mid n_2$. It lies in $E[n_1]$, which also has $n_1^2$ elements by @prop:ecff-degree (d). So $E[n_1] \subseteq E(\mathbb{F}_q)$.

For the last claim we use the Weil pairing of Chapter 9. For $p \nmid n$ it is a map $e_n$ from $E[n] \times E[n]$ to the group $\mu_n$ of $n$-th roots of 1 in $\overline{\mathbb{F}}_q$, with three properties. It is bilinear, it takes every value in $\mu_n$, and $e_n(\varphi P, \varphi Q) = e_n(P, Q)^q$. Chapter 9 defines $e_n$ and derives the last two properties from bilinearity, nondegeneracy and the compatibility with isogenies, which it cites [@silverman2009, Section III.8].

Take $n = n_1$. Every $P, Q \in E[n_1]$ lie in $E(\mathbb{F}_q)$, so $\varphi P = P$ and $\varphi Q = Q$. Then $\zeta = e_{n_1}(P, Q)$ satisfies $\zeta^q = \zeta$, so $\zeta \in \mathbb{F}_q$. As $\zeta$ runs over all of $\mu_{n_1}$, we get $\mu_{n_1} \subseteq \mathbb{F}_q^\times$. The polynomial $x^{n_1} - 1$ has the nonzero derivative $n_1x^{n_1 - 1}$, coprime to it, so it has $n_1$ distinct roots. So $\mu_{n_1}$ is a subgroup of order $n_1$ of $\mathbb{F}_q^\times$, and $n_1 \mid q - 1$ by Lagrange's theorem.
:::

The curve $y^2 = x^3 + 2$ over $\mathbb{F}_7$ has 9 points: $O$, $(0, 3)$, $(0, 4)$, and $(x, 1)$, $(x, 6)$ for $x = 3, 5, 6$. The addition formulas give $3P = O$ for each affine point $P$, so every affine point has order 3. So $E(\mathbb{F}_7) \cong \mathbb{Z}/3 \times \mathbb{Z}/3$, with $n_1 = 3$ dividing $7 - 1$ (@fig:ecff-structure). In contrast, $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$ gives the cyclic group $\mathbb{Z}/9$ (@prop:glaw-f5-cyclic), and here $n_1 = 1$.

::: figure fig:ecff-structure {fig=t4-ecff-structure width=0.6}
The 9 points of $y^2 = x^3 + 2$ over $\mathbb{F}_7$ arranged as $iP + jQ$ in a 3 by 3 rectangle, with $P = (0, 3)$ along the rows and $Q = (3, 1)$ along the columns. The corner $i = j = 0$ is $O$.
:::

## Orders in the Hasse interval

To find the order of a point $P \in E(\mathbb{F}_q)$ we need a multiple $M$ with $MP = O$. Lagrange's theorem gives $M = \#E(\mathbb{F}_q)$, which we may not know. Hasse's bound tells us where it is. Put $W = \lfloor 2\sqrt{q} \rfloor$. The *Hasse interval* is $[q + 1 - W, q + 1 + W]$, and it contains $2W + 1$ integers. Baby steps and giant steps (@alg:ord-bsgs) search it in about $2\sqrt{2W} \approx 4q^{1/4}$ steps.

::: algorithm alg:ecff-order (The order of a point in the Hasse interval)
Input: an elliptic curve $E$ over $\mathbb{F}_q$ and a point $P \in E(\mathbb{F}_q)$.
1. $W \gets \lfloor 2\sqrt{q} \rfloor$, $L \gets q + 1 - W$, and $m$ the least integer with $m^2 \ge 2W + 1$
2. for $j = 0, \dots, m - 1$, store $jP$ with $j$ in a table
3. $Q \gets LP$ and $G \gets mP$
4. for $k = 0, \dots, m - 1$:
5. | if $-Q = jP$ is in the table, set $M \gets L + km + j$ and go to 7
6. | $Q \gets Q + G$
7. for each prime $\ell$ dividing $M$, counted with multiplicity: if $(M/\ell)P = O$, set $M \gets M/\ell$
8. return $M$
:::

::: proposition prop:ecff-bsgs-order (Orders by baby steps and giant steps)
Let $P \in E(\mathbb{F}_q)$. Then @alg:ecff-order returns the order of $P$, after at most $2m$ additions and two multiplications in steps 1 to 6. If the order exceeds $4\sqrt{q}$, then the value $M$ of step 5 equals $\#E(\mathbb{F}_q)$.
:::

::: proof
Put $N = \#E(\mathbb{F}_q)$. By @thm:ecff-hasse, $N = L + t$ with $0 \le t \le 2W$. Since $t < m^2$, write $t = km + j$ with $0 \le k, j < m$. At step $k$ we have $Q = (L + km)P$, and $NP = O$ gives $-Q = jP$. So step 5 succeeds at the latest at this $k$, with some $M$ such that $MP = O$.

The order $d$ of $P$ divides $M$. Step 7 divides $M$ by a prime $\ell$ only when $(M/\ell)P = O$, so $d$ still divides the final value $M_f$. Suppose $M_f \ne d$. Then some prime $\ell$ divides $M_f/d$, so $d$ divides $M_f/\ell$. If every check of $\ell$ in step 7 had divided, $\ell$ would not divide $M_f$. So some check of $\ell$ failed, at a value $M'$ that is a multiple of $M_f$. But $(M'/\ell)P = (M'/M_f) \cdot (M_f/\ell)P = O$, so that check would have divided. This contradiction shows $M_f = d$.

Steps 2 and 4 to 6 make at most $2m$ additions, and step 3 makes the two multiplications. Last, two multiples of $d$ in the Hasse interval differ by a multiple of $d$, and by at most $2W \le 4\sqrt{q}$. If $d > 4\sqrt{q}$, there is only one, and both $M$ and $N$ are multiples of $d$ in the interval. So $M = N$.
:::

Take $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$ and $P = (6, 18)$. Here $W = 20$, $L = 82$ and $m = 7$, since $7^2 \ge 41$. The baby steps are $0, P, \dots, 6P$, and the giant steps are $82P$, $89P$, $96P$, $103P$. At $k = 3$ we find $-103P = 2P$, so $M = 105$ (@fig:ecff-bsgs). Step 7 checks $35P$, $21P$ and $15P$, none of them $O$, so $P$ has order 105. Since $105 > 4\sqrt{101} \approx 40.2$, the group has exactly 105 points. The point $(0, 1)$ is less useful: it has order 21, and the interval holds two multiples of 21, namely 84 and 105.

::: figure fig:ecff-bsgs {fig=t4-ecff-bsgs width=0.95}
The Hasse interval $[82, 122]$ for $p = 101$ and the point $P = (6, 18)$ on $y^2 = x^3 + x + 1$. The giant steps land at $82, 89, 96, 103$. The baby steps $0, \dots, 6$, drawn after $103$, reach $105 = 103 + 2$, where $105P = O$.
:::

```go file=examples/T4/ecfp/order.go region=order
// Multiple finds M in the Hasse interval with MP = O. It stores the baby
// steps jP for 0 <= j < m, with m^2 >= 2W + 1, and walks the giant steps
// Q = (p + 1 - W + km)P for 0 <= k < m until -Q is a baby step jP. Then
// (p + 1 - W + km + j)P = O. It uses about 2m additions and two products.
func Multiple(E *ellcurve.Curve[*big.Int], p int64, P ellcurve.Point[*big.Int]) (int64, error) {
    lo, hi := Hasse(p)
    m := isqrt(hi - lo)
    if m*m < hi-lo+1 {
        m++
    }
    baby := map[string]int64{}
    R := E.O()
    for j := range m {
        if _, ok := baby[key(R)]; !ok {
            baby[key(R)] = j
        }
        var err error
        if R, err = E.Add(R, P); err != nil {
            return 0, err
        }
    }
    Q, err := E.Mul(lo, P)
    if err != nil {
        return 0, err
    }
    G, err := E.Mul(m, P)
    if err != nil {
        return 0, err
    }
    for k := range m {
        if j, ok := baby[key(E.Neg(Q))]; ok {
            return lo + k*m + j, nil
        }
        if Q, err = E.Add(Q, G); err != nil {
            return 0, err
        }
    }
    return 0, ErrNoMultiple
}

// Order is the order of P: it takes a multiple M from Multiple and divides
// out each prime l of M while (M/l)P is still O.
func Order(E *ellcurve.Curve[*big.Int], p int64, P ellcurve.Point[*big.Int]) (int64, error) {
    M, err := Multiple(E, p, P)
    if err != nil {
        return 0, err
    }
    for _, l := range factor.Factor(uint64(M)) {
        R, err := E.Mul(M/int64(l), P)
        if err != nil {
            return 0, err
        }
        if R.Inf {
            M /= int64(l)
        }
    }
    return M, nil
}
```

## The two invariants

The exponent $n_2$ is the largest order of a point. A few random points find it with high probability.

::: algorithm alg:ecff-structure (The invariants from random points)
Input: a curve $y^2 = x^3 + ax + b$ over $\mathbb{F}_p$, $p \ge 5$, and a number $t$ of trials.
1. $N \gets \#E(\mathbb{F}_p)$ by @alg:ecff-count
2. $n_2 \gets 1$
3. repeat $t$ times: pick a uniform random point $P$, then set $n_2 \gets \operatorname{lcm}(n_2, d)$ for the order $d$ of $P$ (@alg:ecff-order)
4. return $n_1 = N/n_2$ and $n_2$
:::

The Go function `Random` draws $x \in \mathbb{F}_p$, or a symbol that stands for $O$, and a sign. It tries again when they give no point, or when $O$ or a point with $y = 0$ comes with the second sign.

The lcm always divides the exponent $n_2$. For a prime $\ell \mid n_2$, the points whose order has a smaller power of $\ell$ than $n_2$ are those killed by $n_2/\ell$. They form a proper subgroup, of index at least $\ell$. So all $t$ points miss the full power of $\ell$ with probability at most $\ell^{-t}$, and the answer is wrong with probability at most $\sum_{\ell \mid n_2} \ell^{-t}$. The Go function `Structure` finds $\mathbb{Z}/2 \times \mathbb{Z}/510$ for $y^2 = x^3 - x$ over $\mathbb{F}_{1019}$ with 30 points.

::: check chk:ecff-structure
1. Can $E(\mathbb{F}_5)$ be $\mathbb{Z}/3 \times \mathbb{Z}/3$? Can $E(\mathbb{F}_7)$?
2. For $q = 10007$, find $W$ and $m$ in @alg:ecff-order.
3. Why is $E(\mathbb{F}_q)$ cyclic when $\#E(\mathbb{F}_q)$ is squarefree?
:::
