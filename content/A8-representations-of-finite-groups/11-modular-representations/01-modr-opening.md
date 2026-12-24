---
title: When p divides the order
---

Maschke's theorem (@thm:msk-maschke) needs $|G|$ to be invertible in $k$. In this chapter $k$ is a field of characteristic $p$ with $p \mid |G|$. A representation of $G$ over such a field is a [[modular-representation|modular representation]]. What is left of the theory of Chapters 2 to 4?

## The permutation module of $S_3$

Let $S_3$ permute the coordinates of $k^3$. It keeps the line $L$ spanned by $u = (1, 1, 1)$ and the plane $V_0$ of the vectors with coordinate sum $0$. The vector $u$ has the sum $3$.

Let $U$ be a submodule that is not $0$ and not $L$. Then $U$ contains a vector $v$ with two different coordinates, say $v_1 \ne v_2$. With $s = (1\,2)$, the vector $v - sv = (v_1 - v_2)(1, -1, 0)$ lies in $U$, so $(1, -1, 0) \in U$. Its images under $S_3$ span $V_0$, so $V_0 \subseteq U$. So each submodule is $0$, $L$, or contains $V_0$.

For $p = 2$, the sum $3$ is $1$, so $u \notin V_0$ and $k^3 = L \oplus V_0$. The submodules are $0$, $L$, $V_0$ and $k^3$, and $V_0$ is simple. For $p = 3$, the sum $3$ is $0$, so $L \subset V_0$. The submodules form the chain $0 \subset L \subset V_0 \subset k^3$, and $L$ has no complement (@fig:modr-opening). The factors are the trivial module, the sign module, since $s$ acts on $V_0/L$ as $-1$, and the trivial module again.

So for $p = 3$ the module $k^3$ is not a sum of simple modules, and it is not simple. Over $\mathbb{F}_2$ the same module splits, but the group algebra $\mathbb{F}_2[S_3]$ still does not, by @prop:msk-converse.

## The cyclic group of order $p$

For $G = C_p$ the failure is complete. Recall the Jordan blocks of A4, @thm:canf-jordan.

::: proposition prop:modr-cyclic-p (The modules of $C_p$ in characteristic $p$) {lean="none: the statement needs the structure of the modules over k[x]/((x - 1)^p), which is long and left to a later pass"}
Let $G = \langle g \rangle$ have order $p$, and let $\operatorname{char} k = p$.

1. $k[G] \cong k[x]/((x - 1)^p)$, with $g \mapsto x$.
2. For $1 \le j \le p$, let $J_j = k[x]/((x - 1)^j)$. Each finite dimensional $k[G]$-module is a direct sum of modules $J_j$, and the numbers of summands of each dimension are unique.
3. The submodules of $J_j$ are the $(x - 1)^i J_j$ with $0 \le i \le j$, and they form a chain. So $J_j$ is indecomposable, and it is simple only for $j = 1$.
:::

::: proof
1. The algebra $k[G]$ has the basis $1, g, \dots, g^{p-1}$ with $g^p = 1$, so $k[G] \cong k[x]/(x^p - 1)$. The binomial coefficients $\binom{p}{i}$ with $0 < i < p$ are divisible by $p$, so $(x - 1)^p = x^p - 1$ in $k[x]$.

2. Let $g$ act on $V$ by the matrix $A$. By part 1, $(A - I)^p = 0$, so the characteristic polynomial of $A$ is $(x - 1)^n$, which splits. By A4, @thm:canf-jordan, $A$ is similar to a sum of Jordan blocks $J_e(1)$, unique up to order, with $e \le p$ since $(A - I)^p = 0$. The block $J_e(1)$ is the matrix of $x$ on $J_e$ in the basis $(x - 1)^{e-1}, \dots, (x - 1), 1$.

3. Let $N$ be the action of $x - 1$ on $J_j$. Then $\ker N^d = (x - 1)^{j-d} J_j$ has dimension $d$. Let $U$ be a submodule of dimension $d$. Then $N$ is nilpotent on $U$, so $N^d U = 0$ and $U \subseteq \ker N^d$. The dimensions agree, so $U = \ker N^d$. Two nonzero submodules both contain $\ker N$, so they meet, and $J_j$ is indecomposable. For $j \ge 2$, the line $\ker N$ is a proper submodule.
:::

@fig:modr-jordan shows the case $p = 5$. The package `examples/A8/modular` checks part 3 by brute force for $p \le 5$. Its main tool finds the submodule spanned by one vector.

::: algorithm alg:modr-spin (Spinning a vector)
Input: matrices $A_1, \dots, A_r$ over $\mathbb{F}_p$ for the generators of $G$, and a vector $v$. Output: a basis of the submodule spanned by $v$.

1. Put $v$ on a stack, and start with the empty basis.
2. Take a vector $w$ off the stack. If $w$ is not in the span of the basis, add it, and put $A_1w, \dots, A_rw$ on the stack.
3. Repeat step 2 until the stack is empty.
:::

```go file=examples/A8/modular/modular.go region=spin
todo := [][]int{v}
for len(todo) > 0 {
    w := todo[len(todo)-1]
    todo = todo[:len(todo)-1]
    if insert(&rows, &piv, w, p) {
        for _, g := range gens {
            todo = append(todo, apply(g, w, p))
        }
    }
}
```

The span of the result contains $v$ and is mapped into itself by each $A_i$, and each vector added lies in every submodule that contains $v$.

::: figure fig:modr-jordan {fig=a8-modr-jordan width=0.95}
The five modules $J_1, \dots, J_5$ of $\mathbb{F}_5[C_5]$, with $J_5 = \mathbb{F}_5[C_5]$. Each dot is a basis vector $(x - 1)^i$, and $x - 1$ moves a dot one step down. The nonzero submodules of $J_5$ are its five lower segments, and they form a chain.
:::

::: algorithm alg:modr-jordan (Submodules of $J_j$)
Input: $p$ and $j \le p$. Output: for each $d$, the number of vectors that span a submodule of dimension $d$, and whether each such submodule is the span of the first $d$ basis vectors.

1. For each nonzero $v \in \mathbb{F}_p^j$, spin $v$ with @alg:modr-spin and let $d$ be the dimension of the result.
2. Test that all its basis vectors vanish past position $d$.
:::

```go file=examples/A8/modular/modular.go region=jordan
for {
    i := 0
    for i < k && v[i] == p-1 {
        v[i] = 0
        i++
    }
    if i == k {
        break
    }
    v[i]++
    S := Spin(g, v, p)
    d := len(S)
    count[d]++
    for _, row := range S {
        for j := d; j < k; j++ {
            ok = ok && row[j] == 0
        }
    }
}
```

The count is $p^d - p^{d-1}$ for each $d$, the number of vectors of $\ker N^d$ outside $\ker N^{d-1}$.

## Two generators

The modules of $C_p$ are classified because $k[C_p]$ is a quotient of the principal ideal domain $k[x]$, so A4, @thm:snf-structure applies. The Klein group is different. Over $\mathbb{F}_2$, put $x = a - 1$ and $y = b - 1$. Then $\mathbb{F}_2[C_2 \times C_2] \cong \mathbb{F}_2[x, y]/(x^2, y^2)$, and @exr:modr-klein builds an indecomposable module of each even dimension. So the structure theorem of A4 Chapter 9 has no analogue for this algebra.

::: check chk:modr-opening
1. Over $\mathbb{F}_5$, is $L = k(1, 1, 1)$ a summand of the permutation module of $S_3$?
2. How many vectors of $J_3$ over $\mathbb{F}_3$ span all of $J_3$?
3. Why does $J_2$ over $\mathbb{F}_2$ have only one submodule of dimension $1$?
:::
