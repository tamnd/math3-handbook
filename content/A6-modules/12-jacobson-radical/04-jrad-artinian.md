---
title: The radical of an Artinian ring
---

## The radical is nilpotent

In the examples of Section 12.2 the radicals of the finite rings were nilpotent, and the radical $(x)$ of $k[[x]]$, which is not Artinian, was not even nil. The descending chain condition explains the difference.

::: theorem thm:jrad-artinian-nilpotent (The radical of an Artinian ring is nilpotent)
Let $R$ be a left Artinian ring and $J = J(R)$. Then $J^k = 0$ for some $k$. So $J$ is the largest nilpotent left ideal of $R$, and also the largest nil left ideal.
:::

::: proof
The chain $J \supseteq J^2 \supseteq J^3 \supseteq \cdots$ of left ideals stops, so there is a $k$ with $J^k = J^{k+1} = \cdots$. Let $I = J^k$, so that $I^2 = I$, and suppose $I \neq 0$. The set of left ideals $L$ with $IL \neq 0$ contains $R$, so it has a minimal element $L$ (@def:flen-artinian-module). Since $IL \neq 0$, there is $a \in L$ with $Ia \neq 0$. Now $Ia$ is a left ideal inside $L$, and $I(Ia) = I^2 a = Ia \neq 0$. By minimality $Ia = L$, so $a = xa$ for some $x \in I \subseteq J$. Then $(1 - x)a = 0$, and $1 - x$ is a unit by @thm:jrad-characterizations, so $a = 0$. This contradicts $Ia \neq 0$. So $J^k = 0$.

A nilpotent left ideal is nil, and a nil left ideal lies in $J$ by @prop:jrad-nil-in-radical. Since $J$ is nilpotent, it is the largest left ideal of both kinds.
:::

So in a left Artinian ring the radical consists of nilpotent elements. Each simple module is killed by $J$, so the simple $R$-modules are the simple $R/J$-modules. The next theorem shows that $R/J$ is semisimple, so Chapter 11 lists them.

## The quotient is semisimple

::: theorem thm:jrad-semisimple-quotient (The quotient by the radical)
Let $R$ be a left Artinian ring and $J = J(R)$.

1. $R/J$ is a semisimple ring.
2. $R$ is semisimple exactly when $J = 0$.
:::

::: proof
1. The ring $R/J$ is left Artinian, as a quotient of $R$ (@prop:flen-extension). Let $L/J$ be a nilpotent left ideal of $R/J$, with $L^m \subseteq J$. With $J^k = 0$ from @thm:jrad-artinian-nilpotent, $L^{mk} \subseteq J^k = 0$, so $L$ is nilpotent and $L \subseteq J$. So $L/J = 0$, and $R/J$ is semisimple by @thm:artw-no-nilpotent.

2. If $J = 0$, then $R \cong R/J$ is semisimple by 1. If $R$ is semisimple, then $J$ is a nilpotent left ideal by @thm:jrad-artinian-nilpotent, so $J = 0$ by @thm:artw-no-nilpotent.
:::

So a ring is semisimple exactly when it is left Artinian with $J(R) = 0$, since a semisimple ring has finite length (@cor:ssm-ring-finite). Both conditions are needed: $\mathbb{Z}$ has $J = 0$ and is not Artinian, and $T_2(k)$ is Artinian with $J \neq 0$.

By @thm:artw-artin-wedderburn, $R/J \cong M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r)$, and $R$ has exactly $r$ simple modules. Three examples:

- $T_n(k)/J \cong k^n$, so $T_n(k)$ has $n$ simple modules $S_1, \dots, S_n$. Each is $k$, on which $a$ acts as its diagonal entry $a_{ii}$.
- $\mathbb{F}_p[C_p]/J \cong \mathbb{F}_p$, so the only simple module is $\mathbb{F}_p$ with $g$ acting as $1$.
- $\mathbb{F}_2[C_6]/J \cong \mathbb{F}_2[t]/(t^3 - 1) \cong \mathbb{F}_2 \times \mathbb{F}_4$, since $t^3 - 1 = (t - 1)(t^2 + t + 1)$. So there are two simple modules, of dimensions $1$ and $2$.

## Algebras of finite dimension

Let $A$ be an algebra of finite dimension over a field $k$. Then $A$ is left Artinian, since a left ideal is a subspace.

::: proposition prop:jrad-finite-dimensional (The radical of an algebra)
Let $A$ be an algebra of finite dimension over a field $k$.

1. $x \in J(A)$ exactly when $ax$ is nilpotent for each $a \in A$.
2. If $\operatorname{char} k = 0$, then $x \in J(A)$ exactly when $\operatorname{tr}(L_{ax}) = 0$ for each $a \in A$, where $L_y : A \to A$ is the map $z \mapsto yz$.
:::

::: proof
1. If $x \in J(A)$, then $ax \in J(A)$ is nilpotent by @thm:jrad-artinian-nilpotent. Conversely, if each $ax$ is nilpotent, then $Ax$ is a nil left ideal. It lies in $J(A)$ by @prop:jrad-nil-in-radical, and $x = 1 \cdot x \in J(A)$.

2. If $x \in J(A)$, then $ax$ is nilpotent, so $L_{ax}$ is nilpotent and has trace $0$. Conversely, let $I$ be the set of $x$ with $\operatorname{tr}(L_{ax}) = 0$ for all $a$. It is a subspace, and a left ideal, since $\operatorname{tr}(L_{a(bx)}) = \operatorname{tr}(L_{(ab)x}) = 0$. Let $y \in I$. Since $L_{y^j} = L_y^j$, taking $a = y^{j-1}$ gives $\operatorname{tr}(L_y^j) = 0$ for all $j \geq 1$. Let $\mu_1, \dots, \mu_s$ be the distinct nonzero eigenvalues of $L_y$ in an algebraic closure, with multiplicities $c_1, \dots, c_s$. Then $\sum_i c_i \mu_i^j = 0$ for $j = 1, \dots, s$. The matrix $(\mu_i^j)$ is a Vandermonde matrix times the diagonal of the $\mu_i$, so it is invertible, and each $c_i = 0$ in $k$. In characteristic $0$ this forces $s = 0$. So $L_y$ is nilpotent, and $y = L_y^N(1) = 0$ for large $N$. So $I$ is nil, and $I \subseteq J(A)$ by @prop:jrad-nil-in-radical.
:::

Part 2 fails in characteristic $p$. In $\mathbb{F}_2[C_2]$ the map $L_1$ is the identity of a plane, with trace $2 = 0$, and $L_g$ swaps the basis $1, g$, with trace $0$. So all traces vanish, while $J = \mathbb{F}_2(1 + g)$ is a line.

The proposition gives a way to compute $J(A)$.

::: algorithm alg:jrad-radical (The radical of a small algebra)
Input: an algebra $A$ over $\mathbb{Q}$ or a small field $\mathbb{F}_p$, by its structure constants $e_i e_j = \sum_l c_{ijl} e_l$. Output: a basis of $J(A)$.

1. over $\mathbb{Q}$: form the matrix $T_{ij} = \operatorname{tr}(L_{e_i e_j})$, and return a basis of the kernel $\{ x : Tx = 0 \}$
2. over $\mathbb{F}_p$: list the elements $x$ of $A$ that are nilpotent; keep those with $ax$ nilpotent for each $a \in A$, or all of them when $A$ is commutative; return a basis of the set kept
3. check that the result is a subspace, a two-sided ideal and nilpotent
:::

Since $\operatorname{tr}(L_{ax})$ is linear in $a$ and in $x$, step 1 needs only $a = e_i$, and $\operatorname{tr}(L_{e_i x}) = \sum_j T_{ij} x_j$. The function `RadicalQ` of `examples/A6/radical` does step 1:

```go file=examples/A6/radical/radical.go region=trace
// T[i][j] = tr(L_{e_i e_j}), the sum over k of the e_k-coefficient
// of (e_i e_j) e_k.
t := make([][]*big.Rat, a.N)
for i := range a.N {
    t[i] = zeroRat(a.N)
    for j := range a.N {
        for k := range a.N {
            prod := a.Mul(a.Table[i][j], unitRat(a.N, k))
            t[i][j].Add(t[i][j], prod[k])
        }
    }
}
basis := kernelQ(t) // the x with T x = 0
```

The function `RadicalFp` does step 2 over $\mathbb{F}_p$, by a search over all $p^{\dim A}$ elements. In dimension $N$ an element $y$ is nilpotent exactly when $y^{N+1} = 0$.

```go file=examples/A6/radical/radical.go region=search
all := a.Elements()
comm := a.Commutative()
var rad [][]int
for _, x := range all {
    if !a.IsNilpotent(x) {
        continue // each element of J(A) is nilpotent
    }
    in := true
    if !comm { // else r x is nilpotent with x
        for _, r := range all {
            if !a.IsNilpotent(a.Mul(r, x)) {
                in = false
                break
            }
        }
    }
    if in {
        rad = append(rad, x)
    }
}
```

Both functions end with step 3, and the tests show that the check rejects a set that is not an ideal, a set that is not a subspace and the whole algebra. For $T_4(\mathbb{Q})$ the program finds $\dim J = 6$. For the symmetric group $S_3$ it finds $\dim J(\mathbb{F}_3[S_3]) = 4$, and $J(\mathbb{F}_2[S_3])$ of dimension $1$, spanned by the sum of the group. So the semisimple quotient $\mathbb{F}_2[S_3]/J$ has dimension $5$, and $\mathbb{F}_3[S_3]/J$ has dimension $2$.

::: check chk:jrad-artinian
1. Find the least $k$ with $J^k = 0$ for $R = \mathbb{Z}/72$, and the simple modules of $R$.
2. Show that $J(k[[x]])$ is not nilpotent. Which condition of @thm:jrad-artinian-nilpotent fails?
3. Compute $\operatorname{tr}(L_1)$, $\operatorname{tr}(L_g)$ and $\operatorname{tr}(L_{g^2})$ in $\mathbb{F}_3[C_3]$. Does part 2 of @prop:jrad-finite-dimensional hold there?
:::
