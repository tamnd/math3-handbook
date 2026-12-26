---
title: The exterior algebra
---

So far we have wedged vectors. A $k$-vector and an $l$-vector can also be wedged, and the result is a $(k + l)$-vector. With this product the exterior powers of all degrees form one algebra.

::: proposition prop:wedge-product-exists (Wedge of a $k$-vector and an $l$-vector) {lean="none: Mathlib has the wedge map of exterior powers, but this library has not stated its uniqueness for the book's exterior power yet"}
Let $k, l \ge 0$. There is exactly one bilinear map $\Lambda^k V \times \Lambda^l V \to \Lambda^{k+l} V$, written $(\alpha, \beta) \mapsto \alpha \wedge \beta$, with
$$ (v_1 \wedge \dots \wedge v_k) \wedge (w_1 \wedge \dots \wedge w_l) = v_1 \wedge \dots \wedge v_k \wedge w_1 \wedge \dots \wedge w_l $$
for all $v_1, \dots, v_k, w_1, \dots, w_l \in V$. For $k = 0$ or $l = 0$ it is the multiplication by a scalar.
:::

::: proof
For fixed $w_1, \dots, w_l$, the map $(v_1, \dots, v_k) \mapsto v_1 \wedge \dots \wedge v_k \wedge w_1 \wedge \dots \wedge w_l$ is $k$-linear and alternating, so @def:wedge-exterior-power gives a linear map $L_w$ on $\Lambda^k V$. For fixed $\alpha$, the map $(w_1, \dots, w_l) \mapsto L_w(\alpha)$ is $l$-linear and alternating, and the universal property gives a linear map $M_\alpha$ on $\Lambda^l V$. Set $\alpha \wedge \beta = M_\alpha(\beta)$. The map is unique because the wedges span $\Lambda^k V$ and $\Lambda^l V$.
:::

::: definition def:wedge-exterior-product (Exterior product) {lean="none: the definition is the map of the statement on the wedge of a k-vector and an l-vector, which this library has not stated yet"}
The map of @prop:wedge-product-exists is the **exterior product**, or wedge product, of a $k$-vector and an $l$-vector.
:::

::: proposition prop:wedge-product-rules (Rules of the wedge product) {lean="none: the statement uses the wedge of a k-vector and an l-vector, which this library has not stated yet"}
Let $\alpha \in \Lambda^k V$, $\beta \in \Lambda^l V$ and $\gamma \in \Lambda^m V$.

1. The product is associative: $(\alpha \wedge \beta) \wedge \gamma = \alpha \wedge (\beta \wedge \gamma)$.
2. The product is graded commutative: $\beta \wedge \alpha = (-1)^{kl} \, \alpha \wedge \beta$.
3. If $k$ is odd and $1 + 1 \ne 0$ in $F$, then $\alpha \wedge \alpha = 0$.
4. For subsets $S$ and $T$ of $\{1, \dots, n\}$, $e_S \wedge e_T = 0$ if $S$ and $T$ meet. Otherwise $e_S \wedge e_T = (-1)^m e_{S \cup T}$, where $m$ is the number of pairs $(s, t)$ with $s \in S$, $t \in T$ and $s > t$.
:::

::: proof
All three products in parts 1 and 2 are bilinear or trilinear, and the wedges span each $\Lambda^j V$, so it is enough to take wedges $\alpha = v_1 \wedge \dots \wedge v_k$, $\beta = w_1 \wedge \dots \wedge w_l$ and $\gamma = x_1 \wedge \dots \wedge x_m$. Both sides of part 1 are then the wedge of all $k + l + m$ vectors in their order. For part 2, move $w_1$ to the front of $v_1 \wedge \dots \wedge v_k \wedge w_1 \wedge \dots \wedge w_l$ by $k$ swaps of neighbours, then $w_2$ to the second place by $k$ swaps, and so on. Each swap changes the sign, and there are $kl$ of them. Part 3 follows from part 2 with $\beta = \alpha$: $\alpha \wedge \alpha = -\alpha \wedge \alpha$, so $2\, \alpha \wedge \alpha = 0$. For part 4, a common index gives a repeated vector, and the wedge is 0. If $S$ and $T$ are disjoint, sort the indices of $e_{s_1} \wedge \dots \wedge e_{s_k} \wedge e_{t_1} \wedge \dots \wedge e_{t_l}$ by moving each $e_t$ to the left past the $e_s$ with $s > t$. This is one swap for each such pair.
:::

Part 4 is all that a computer needs. A $k$-vector is a list of $\binom{n}{k}$ numbers, and the function `Wedge` of `examples/A2/exterior` multiplies two lists with the signs of part 4. It finds $S \cup T$ with the function `merge` below, which merges two sorted lists and counts the pairs $s > t$ as it goes.

```go file=examples/A2/exterior/exterior.go region=merge
// merge sorts the concatenation of s and t. It returns the union, the
// sign of the sorting permutation, and false if s and t meet.
func merge(s, t []int) ([]int, float64, bool) {
    u := make([]int, 0, len(s)+len(t))
    sign := 1.0
    i, j := 0, 0
    for i < len(s) || j < len(t) {
        switch {
        case j == len(t) || (i < len(s) && s[i] < t[j]):
            u = append(u, s[i])
            i++
        case i == len(s) || t[j] < s[i]:
            // t[j] jumps over the len(s)-i elements of s still waiting.
            if (len(s)-i)%2 == 1 {
                sign = -sign
            }
            u = append(u, t[j])
            j++
        default:
            return nil, 0, false
        }
    }
    return u, sign, true
}
```

::: pitfall pit:wedge-square (A 2-vector times itself)
Part 3 of @prop:wedge-product-rules is for odd $k$ only. A wedge $u \wedge v$ has square 0, but a sum of wedges can have a nonzero square. For $\omega = e_1 \wedge e_2 + e_3 \wedge e_4$ in $\Lambda^2 F^4$,
$$ \omega \wedge \omega = e_1 \wedge e_2 \wedge e_3 \wedge e_4 + e_3 \wedge e_4 \wedge e_1 \wedge e_2 = 2\, e_1 \wedge e_2 \wedge e_3 \wedge e_4 , $$
by part 2. @sec:wedge-plucker uses this to show that $\omega$ is not a wedge of two vectors.
:::

## One algebra for all degrees

::: definition def:wedge-exterior-algebra (Exterior algebra)
Let $V$ be a vector space of dimension $n$. The **exterior algebra** of $V$ is the direct sum
$$ \Lambda V = \Lambda^0 V \oplus \Lambda^1 V \oplus \dots \oplus \Lambda^n V $$
with the product that extends the wedge product of @def:wedge-exterior-product by bilinearity: $(\sum_k \alpha_k) \wedge (\sum_l \beta_l) = \sum_{k, l} \alpha_k \wedge \beta_l$, where $\alpha_k \wedge \beta_l = 0$ when $k + l > n$. An element of $\Lambda^k V$ is homogeneous of degree $k$.
:::

::: lean def:wedge-exterior-algebra
:::

By @prop:wedge-product-rules the product on $\Lambda V$ is associative and bilinear, and $1 \in \Lambda^0 V$ is a unit. So $\Lambda V$ is an associative algebra with unit. Its dimension is $2^n$, with the basis $e_S$, one for each subset of $\{1, \dots, n\}$ (@fig:wedge-subsets). The elements of even degree commute with everything, by part 2.

## Independence in one test

Part 4 of @prop:wedge-alternating-rules says that a wedge of dependent vectors is 0. The converse holds, and it turns a question about all combinations of the vectors into one computation.

::: theorem thm:wedge-independence (Independence by one wedge) {lean="none: this library has only one direction, not that independent vectors have a nonzero wedge"}
Let $V$ have finite dimension. Vectors $v_1, \dots, v_k \in V$ are linearly independent if and only if $v_1 \wedge \dots \wedge v_k \ne 0$.
:::

::: proof
If the vectors are dependent, their wedge is 0 by part 4 of @prop:wedge-alternating-rules. If they are independent, extend them to a basis $v_1, \dots, v_n$ of $V$. By @thm:wedge-basis for this basis, $v_1 \wedge \dots \wedge v_k = e_{\{1, \dots, k\}}$ is a basis element of $\Lambda^k V$, so it is not 0.
:::

In coordinates, $[v_1 \; \cdots \; v_k]$ has rank $k$ if and only if one of its $k \times k$ minors is not 0.

::: corollary cor:wedge-span (Membership in a span) {lean="none: the statement uses the wedge of a vector and a k-vector, which this library has not stated yet"}
Let $v_1, \dots, v_k$ be linearly independent and $\omega = v_1 \wedge \dots \wedge v_k$. A vector $v$ lies in the span of $v_1, \dots, v_k$ if and only if $v \wedge \omega = 0$.
:::

::: proof
The vector $v$ is in the span if and only if $v, v_1, \dots, v_k$ are dependent, because $v_1, \dots, v_k$ are independent. By @thm:wedge-independence this holds if and only if $v \wedge v_1 \wedge \dots \wedge v_k = 0$.
:::

::: example ex:wedge-plane-equation (The equation of a plane from a wedge)
In @ex:wedge-r3, $\omega = u \wedge v = e_1 \wedge e_2 + 3\, e_1 \wedge e_3 + 6\, e_2 \wedge e_3$ for $u = (1, 2, 0)$ and $v = (0, 1, 3)$. For $w = (x, y, z)$, part 4 of @prop:wedge-product-rules gives $w \wedge e_1 \wedge e_2 = z\, e_{123}$, $w \wedge e_1 \wedge e_3 = -y\, e_{123}$ and $w \wedge e_2 \wedge e_3 = x\, e_{123}$, where $e_{123} = e_1 \wedge e_2 \wedge e_3$. So
$$ w \wedge \omega = (6x - 3y + z)\, e_1 \wedge e_2 \wedge e_3 , $$
and by @cor:wedge-span the plane spanned by $u$ and $v$ is $6x - 3y + z = 0$. The vector $(6, -3, 1)$ is the cross product $u \times v$, which @sec:wedge-volume explains.
:::

::: check chk:wedge-algebra
1. Write $(e_1 + e_4) \wedge e_2 \wedge e_3$ in the basis $e_S$ of $\Lambda^3 F^4$.
2. Find $e_{\{2, 4\}} \wedge e_{\{1, 3\}}$ in $\Lambda F^4$.
3. Are $(1, 1, 0)$, $(0, 1, 1)$ and $(1, 0, -1)$ linearly independent? Answer with one wedge.
4. What is the dimension of $\Lambda F^5$, and of the part of even degree?
:::
