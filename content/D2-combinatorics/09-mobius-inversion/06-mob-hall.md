---
title: Hall's theorem and necklaces
---

The recursion computes $\mu(s, t)$ from the values below $t$. P. Hall found a formula that looks at the interval $[s, t]$ as a whole: $\mu(s, t)$ is an alternating count of its chains. The second half of the section returns to the necklaces of Chapter 7. Möbius inversion on the divisors counts the necklaces that are not periodic, the Lyndon words and the irreducible polynomials over $\mathbb{F}_p$.

## Chains and the Möbius function

::: theorem thm:mob-hall (Hall's theorem) {lean="none: needs chains in the incidence algebra, long"}
Let $s < t$ in a locally finite poset, and let $c_i$ be the number of chains $s = u_0 < u_1 < \dots < u_i = t$ of length $i$. Then
$$ \mu(s, t) = -c_1 + c_2 - c_3 + \dots = \sum_{i \ge 1} (-1)^i c_i . $$ {#eq:mob-hall}
:::

::: proof
Let $\eta = \zeta - \delta$. By @prop:mob-zeta-powers, $\eta^i(s, t) = c_i$. Let $\ell$ be the length of the longest chain from $s$ to $t$. Then $\eta^i(u, v) = 0$ for $i > \ell$ and all $u \le v$ in $[s, t]$. Let $\nu = \sum_{i=0}^{\ell} (-1)^i \eta^i$, where $\eta^0 = \delta$. The sum telescopes:
$$ \zeta \nu = (\delta + \eta) \sum_{i=0}^{\ell} (-1)^i \eta^i = \delta + (-1)^{\ell} \eta^{\ell + 1} , $$
and the last term is 0 on each pair $u \le v$ in $[s, t]$. So $\zeta \nu$ agrees with $\delta$ on $[s, t]$. By @eq:mob-inverse with $f = \zeta$, these equations fix the values of the inverse of $\zeta$ on $[s, t]$ one by one. So $\nu$ agrees with $\mu$ on $[s, t]$, and at $(s, t)$ this is @eq:mob-hall.
:::

@fig:mob-hall-chains checks the theorem on the poset of @fig:mob-recursion. In the Boolean lattice $B_k$, a chain of length $i$ from $\varnothing$ to $[k]$ adds the elements of $[k]$ in $i$ nonempty groups, in order. So $c_i = i! \, S(k, i)$, and the theorem says $\sum_i (-1)^i i! \, S(k, i) = (-1)^k$. The chains of length $i$ are the ordered set partitions of Chapter 8 with $i$ blocks.

::: figure fig:mob-hall-chains {fig=d2-mob-hall-chains width=1.0}
The 7 chains from $\hat{0}$ to $\hat{1}$ in the poset of @fig:mob-recursion, each drawn as a coloured path. The chain of length 1 has the sign $-1$, the 4 chains of length 2 have $+1$ and the 2 chains of length 3 have $-1$. The sum $-1 + 4 - 2 = 1$ is $\mu(\hat{0}, \hat{1})$.
:::

Hall's theorem has a meaning in topology. The chains of the open interval $\{u : s < u < t\}$ form a space built of simplices, and $\mu(s, t)$ is its reduced Euler characteristic. A later volume on posets and lattices uses this view. Here we use the theorem to count, and to bound: $\lvert \mu(s, t) \rvert$ is at most the number of chains from $s$ to $t$.

## Primitive words and Lyndon words

Fix an alphabet of $k$ letters $0 < 1 < \dots < k - 1$. As in Chapter 7, a rotation of a word $w_1 w_2 \cdots w_n$ is a word $w_{j+1} \cdots w_n w_1 \cdots w_j$, and a necklace is a class of words under rotation.

::: definition def:mob-lyndon (Primitive words and Lyndon words)
A word $w$ of length $n \ge 1$ is primitive if it is not a power $u^m = u u \cdots u$ of a shorter word $u$ with $m \ge 2$. A **primitive necklace** is the class of a primitive word under rotation. A **Lyndon word** is a primitive word that is smaller in the dictionary order than each of its other rotations.
:::

::: lean def:mob-lyndon
:::

The words $0001$, $0011$ and $0111$ are Lyndon words. The word $0101 = (01)^2$ is not primitive, and $0010$ is primitive but not a Lyndon word, since its rotation $0001$ is smaller. @fig:mob-lyndon shows the binary necklaces of length 4.

::: figure fig:mob-lyndon {fig=d2-mob-lyndon width=1.0}
The 6 binary necklaces of length 4, each drawn as four beads on a circle with its rotations listed below. The 3 primitive necklaces are coloured, with their Lyndon words $0001$, $0011$ and $0111$ at the top. The necklaces $0000$, $1111$ and $0101$ are powers of shorter words, and they have fewer than 4 rotations.
:::

::: lemma lem:mob-primitive (Primitive roots) {lean="none: primitive roots of words, long"}
Each word $w$ of length $n \ge 1$ is $u^{n/d}$ for exactly one primitive word $u$, whose length $d$ divides $n$. A primitive word of length $n$ has $n$ different rotations, and they are all primitive.
:::

::: proof
Let $\rho$ rotate a word by one place. The proof of @thm:smb-cycle shows that the $j$ with $\rho^j w = w$ are the multiples of the least such $d > 0$, that $d \mid n$, and that $w$ is a block $u$ of $d$ letters repeated $n/d$ times. If $u = v^e$ with $e \ge 2$, then $\rho^{d/e} w = w$, against the choice of $d$. So $u$ is primitive. If $w = (u')^{n/d'}$ with $u'$ primitive, then $\rho^{d'} w = w$, so $d \mid d'$, and $u' = u^{d'/d}$. As $u'$ is primitive, $d' = d$ and $u' = u$.

A word $w$ has exactly $d$ different rotations, so a primitive word has $n$. A rotation of $u^m$ is $(u')^m$, with $u'$ a rotation of $u$, so the rotations of a primitive word are primitive.
:::

::: theorem thm:mob-lyndon-count (Counting Lyndon words) {lean="none: rests on lem:mob-primitive and Lyndon factorization"}
The number of Lyndon words of length $n$ over $k$ letters is
$$ M_k(n) = \frac{1}{n} \sum_{d \mid n} \mu(d) \, k^{n/d} . $$ {#eq:mob-lyndon}
It is also the number of primitive necklaces of length $n$ over $k$ letters.
:::

::: proof
Let $P(n)$ be the number of primitive words of length $n$. By @lem:mob-primitive, each of the $k^n$ words is $u^{n/d}$ for exactly one primitive $u$ of a length $d \mid n$. So $k^n = \sum_{d \mid n} P(d)$, and @eq:mob-classical gives $P(n) = \sum_{d \mid n} \mu(n/d) \, k^d$. By the lemma, each primitive necklace holds $n$ primitive words, so there are $P(n)/n$ primitive necklaces. Each has exactly one Lyndon word, its smallest member, because the $n$ rotations are different. The change $d \mapsto n/d$ gives @eq:mob-lyndon.
:::

For $k = 2$ and $n = 6$, $M_2(6) = (64 - 8 - 4 + 2)/6 = 9$. A necklace of length $n$ is the class of $u^{n/d}$ for a primitive necklace of $u$, of a length $d \mid n$. So the number of all necklaces is $\sum_{d \mid n} M_k(d)$, which for $k = 2$ and $n = 6$ is $2 + 1 + 2 + 9 = 14$, as @eq:smb-necklaces found with Euler's function.

## Duval's algorithm

The Lyndon words build all words. By a theorem of K.-T. Chen, R. H. Fox and R. C. Lyndon, each word is a product $w = \ell_1 \ell_2 \cdots \ell_m$ of Lyndon words with $\ell_1 \ge \ell_2 \ge \dots \ge \ell_m$ in the dictionary order, in exactly one way. This is the [Lyndon factorization]{.idx}, and we use it without proof. J.-P. Duval gave an algorithm in 1983 that finds it in linear time [@duval1983].

::: algorithm alg:mob-duval (Duval's algorithm)
1. input: a word $w_0 w_1 \cdots w_{n-1}$
2. $i \gets 0$
3. while $i < n$:
4. | $j \gets i + 1$, $k \gets i$
5. | while $j < n$ and $w_k \le w_j$:
6. | | if $w_k < w_j$ then $k \gets i$ else $k \gets k + 1$
7. | | $j \gets j + 1$
8. | while $i \le k$:
9. | | output the factor $w_i \cdots w_{i + j - k - 1}$, and $i \gets i + j - k$
10. return the factors in the order of output
:::

In the loop of lines 5 to 7, the part $w_i \cdots w_{j-1}$ is a power of a Lyndon word of length $j - k$, followed by a prefix of that word. Line 8 outputs the copies of the Lyndon word, and the rest is read again. Each letter is compared a bounded number of times, so the algorithm uses $O(n)$ comparisons. A word is a Lyndon word exactly when the algorithm returns one factor. `LyndonWords` in `examples/D2/poset` lists the Lyndon words with this test, and its test checks @eq:mob-lyndon for $k \le 3$ and $n \le 10$:

```go file=examples/D2/poset/poset.go region=duval
i := 0
for i < n {
    j, k := i+1, i
    for j < n && w[k] <= w[j] {
        if w[k] < w[j] {
            k = i
        } else {
            k++
        }
        j++
    }
    for i <= k {
        out = append(out, w[i:i+j-k])
        i += j - k
    }
}
```

## Irreducible polynomials

The same count appears in algebra. A polynomial over $\mathbb{F}_p$ is monic if its leading coefficient is 1, and irreducible if it has degree at least 1 and is not a product of two polynomials of smaller degree. We take from algebra the fact that each monic polynomial is a product of monic irreducible ones in exactly one way, up to the order of the factors.

::: corollary cor:mob-irreducible-count (Irreducible polynomials) {lean="none: the count of irreducible polynomials over `F_p` is not in Mathlib; long"}
Let $I_n$ be the number of monic irreducible polynomials of degree $n$ over $\mathbb{F}_p$. Then
$$ p^n = \sum_{d \mid n} d \, I_d \quad \text{and} \quad I_n = \frac{1}{n} \sum_{d \mid n} \mu(d) \, p^{n/d} = M_p(n) . $$
In particular $I_n \ge 1$ for each $n \ge 1$.
:::

::: proof
Let $\mathcal{I}$ be the class of the monic irreducible polynomials, with the degree as size. By unique factorization, the monic polynomials are the multisets of elements of $\mathcal{I}$, and there are $p^n$ of degree $n$. By @thm:smb-multiset,
$$ \frac{1}{1 - p x} = \exp \Bigl( \sum_{m \ge 1} \frac{I(x^m)}{m} \Bigr) . $$
Take the logarithm of both sides with @lem:smb-exp-log. The left side gives $\sum_n p^n x^n / n$, and the coefficient of $x^n$ on the right is $\sum_{d \mid n} I_d / (n/d)$. Multiply by $n$ to get $p^n = \sum_{d \mid n} d \, I_d$. Then @eq:mob-classical gives $n I_n = \sum_{d \mid n} \mu(n/d) \, p^d$, which is $n M_p(n)$.

For $n \ge 2$, the term $d = n$ is $p^n$, and the other terms have $d \le n/2$. Their absolute values add up to at most $p + p^2 + \dots + p^{\lfloor n/2 \rfloor} < p^{\lfloor n/2 \rfloor + 1} \le p^n$. So $n I_n > 0$. For $n = 1$, $I_1 = p$.
:::

For $p = 2$ the counts $I_1, \dots, I_6$ are $2, 1, 2, 3, 6, 9$, the same as the binary Lyndon words. The only irreducible polynomial of degree 2 over $\mathbb{F}_2$ is $x^2 + x + 1$. A later volume on algebra builds a field with $p^n$ elements from an irreducible polynomial of degree $n$, and this corollary shows that one exists for each $n$.

::: check chk:mob-hall
1. Count the chains from $\hat{0}$ to $\hat{1}$ in $\Pi_3$, and check @eq:mob-hall.
2. List the binary Lyndon words of length 5, and compare their number with @eq:mob-lyndon.
3. Find $I_4$ for $p = 3$.
:::
