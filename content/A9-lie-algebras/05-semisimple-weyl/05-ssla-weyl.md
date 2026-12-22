---
title: Weyl's theorem
---

We want a complement for every submodule. The Casimir element gives one when the quotient is a trivial module of dimension $1$. A module of linear maps then reduces the general case to this one.

## Submodules of codimension $1$

A semisimple algebra acts as $0$ on every module of dimension $1$. For $L = [L, L]$ (@cor:kill-ideals), and brackets act as $0$, since $\mathfrak{gl}_1$ is abelian. So for a submodule $W$ of codimension $1$ the quotient $V/W$ is always trivial, that is, $LV \subseteq W$.

::: lemma lem:ssla-codim-one (Submodules of codimension one)
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$. Let $V$ be an $L$-module of finite dimension, and let $W$ be a submodule with $\dim V/W = 1$. Then there is a trivial submodule $X$ of dimension $1$ with $V = W \oplus X$.
:::

::: proof
As we saw, $LV \subseteq W$. We use induction on $\dim W$, for all semisimple algebras at once. If $W = 0$, then $LV = 0$ and we take $X = V$.

*Case 1: $W$ is not irreducible.* Let $U$ be a submodule of $W$ with $0 \neq U \neq W$. Then $W/U$ has codimension $1$ in $V/U$, and $\dim W/U < \dim W$. By induction there is a submodule $\tilde X/U$ of $V/U$ of dimension $1$ with
$$ V/U = W/U \oplus \tilde X/U . $$
Now $U$ has codimension $1$ in $\tilde X$, and $\dim U < \dim W$. By induction again, $\tilde X = U \oplus X$ with a trivial submodule $X$ of dimension $1$. The sum of $W/U$ and $\tilde X/U$ is direct, so $W \cap \tilde X = U$. So $W \cap X \subseteq U \cap X = 0$. Since $\dim W + \dim X = \dim V$, we get $V = W \oplus X$.

*Case 2: $W$ is irreducible and $L$ acts as $0$ on $W$.* For $x, y \in L$ we have $xyV \subseteq xW = 0$. So $[x, y]V = 0$, and $LV = 0$, since $L = [L, L]$. Every complement of the space $W$ in $V$ is a trivial submodule.

*Case 3: $W$ is irreducible and $L$ does not act as $0$ on $W$.* Let $K$ be the kernel of the action on $V$. It is an ideal and $K \neq L$, so $L' = L/K$ is semisimple (@cor:kill-ideals, part 3). It has the same submodules in $V$, so we may assume that $V$ is faithful. The module $W$ need not be faithful, but this does not matter. Let $c = c_V$, which exists by @prop:ssla-trace-nondegenerate.

Since $LV \subseteq W$ and $c$ is a sum of products $x_iy_i$, also $cV \subseteq W$. On $W$, $c$ is a number $\lambda$: it commutes with $L$, and $W$ is irreducible. On $V/W$, $c$ is $0$. So the trace of $c$ on $V$ is $\lambda \dim W + 0$. By @prop:ssla-casimir-scalar it is $\dim L \neq 0$, so $\lambda \neq 0$.

Let $X = \ker c$. It is a submodule, and $W \cap X = 0$ because $\lambda \neq 0$. The image of $c$ is in $W$, and it contains $cW = W$. So $\dim X = \dim V - \dim W = 1$ and $V = W \oplus X$. The module $X$ has dimension $1$, so it is trivial.
:::

Only case 3 uses the Casimir element. It has the number $\lambda \neq 0$ on $W$ and $0$ on the quotient, so its kernel is the line that we look for (@fig:ssla-codim-one).

::: figure fig:ssla-codim-one {fig=a9-ssla-codim-one width=0.75}
A module $V$ with an irreducible submodule $W$ of codimension $1$, drawn as a plane. The operator $c$ multiplies $W$ by $\lambda \neq 0$ and sends every vector $v$ of $V$ into $W$. Its kernel $X$ is the invariant line outside $W$.
:::

## The general case

For $L$-modules $V$ and $W$, $L$ acts on the space $\operatorname{Hom}(V, W)$ of linear maps by
$$ (x\varphi)(v) = x\varphi(v) - \varphi(xv) . $$ {#eq:ssla-hom-action}
This is a module. We have $x\varphi = x_W\varphi - \varphi x_V$, so
$$ x(y\varphi) - y(x\varphi) = [x_W, y_W]\varphi + \varphi[x_V, y_V] - (\text{mixed terms}), $$
and the mixed terms $x_W\varphi y_V + y_W\varphi x_V$ appear in both $x(y\varphi)$ and $y(x\varphi)$, so they cancel. The sign of the second term needs care. In $x(y\varphi)$ the term $\varphi y_Vx_V$ appears, and in $y(x\varphi)$ the term $\varphi x_Vy_V$. The difference is $-\varphi[x_V, y_V]$. So the result is $[x, y]_W\varphi - \varphi[x, y]_V = [x, y]\varphi$.

By @eq:ssla-hom-action, $x\varphi = 0$ for all $x \in L$ exactly when $\varphi$ is a homomorphism of $L$-modules.

::: theorem thm:ssla-weyl (Weyl's theorem)
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$, and let $V$ be an $L$-module of finite dimension. Then every submodule $W$ of $V$ has a complement. So $V$ is a direct sum of irreducible submodules.
:::

This theorem is **Weyl's theorem on complete reducibility**.

::: proof
If $W = 0$, the complement is $V$. Let $W \neq 0$. In $\operatorname{Hom}(V, W)$ we take the subspaces
$$ \mathcal{V} = \{\varphi \mid \varphi|_W = a \operatorname{id}_W \text{ for some } a \in \mathbb{C}\}, \qquad \mathcal{W} = \{\varphi \mid \varphi|_W = 0\} . $$ {#eq:ssla-hom-spaces}
Let $\varphi \in \mathcal{V}$ with $\varphi|_W = a \operatorname{id}_W$. For $x \in L$ and $w \in W$, $(x\varphi)(w) = x(aw) - a(xw) = 0$. So $x\varphi \in \mathcal{W}$. This shows that $\mathcal{V}$ and $\mathcal{W}$ are submodules, and that $L\mathcal{V} \subseteq \mathcal{W}$. The map $\varphi \mapsto a$ from $\mathcal{V}$ to $\mathbb{C}$ has the kernel $\mathcal{W}$. It is surjective, since $\operatorname{id}_W$ extends to a linear map $V \to W$. So $\dim \mathcal{V}/\mathcal{W} = 1$.

By @lem:ssla-codim-one, $\mathcal{V} = \mathcal{W} \oplus \mathbb{C}\psi$ with $x\psi = 0$ for all $x \in L$. Since $\psi \notin \mathcal{W}$, we can multiply $\psi$ by a number so that $\psi|_W = \operatorname{id}_W$. Then $\psi : V \to W$ is a homomorphism of $L$-modules, and it is a projection onto $W$. So $\ker \psi$ is a submodule, and $V = W \oplus \ker \psi$.

The second claim follows by induction on $\dim V$. If $V$ is $0$ or irreducible, there is nothing to do. The module $0$ is the empty sum. If $V$ has a submodule $W$ with $0 \neq W \neq V$, then $V = W \oplus U$, and $W$ and $U$ are direct sums of irreducible submodules by induction.
:::

::: figure fig:ssla-hom-trick {fig=a9-ssla-hom-trick width=0.9}
On the left, the module $\mathcal{V}$ of the maps $\varphi : V \to W$ that are a number $a$ on $W$. The maps with $a = 0$ form $\mathcal{W}$. The lemma gives the invariant line $\mathbb{C}\psi$, which meets the level $a = 1$ in the point $\psi$. On the right, this $\psi$ is a projection of $V$ onto $W$, and its kernel is the complement.
:::

In @fig:ssla-hom-trick the lemma works in the space on the left, and the theorem is about the space on the right. The proof did not use the results of Section 5.2.

The theorem is the statement of A6 about modules over a ring. Let $R \subseteq \operatorname{End}(V)$ be the algebra of all sums of products of operators $x_V$, together with $\operatorname{id}$. The $R$-submodules of $V$ are the $L$-submodules. So $V$ is a [[semisimple-module|semisimple module]] over $R$ in the sense of A6 (@def:ssm-semisimple-module, @thm:ssm-equivalent), and the results of A6 about such modules hold for $V$.

::: example ex:ssla-weyl-v1-v1 (The proof for $V(1) \otimes V(1)$)
Take $W = \mathbb{C}w$ in $V = V(1) \otimes V(1)$, with $w = v_0 \otimes v_1 - v_1 \otimes v_0$ as in @ex:ssla-v1-v1. The invariant projection is
$$ \psi(a \otimes b) = \tfrac12\det(a, b)w, $$
where $\det(a, b)$ is the determinant of the matrix with the columns $a, b$. It is the identity on $W$, since $\psi(w) = \tfrac12(1 + 1)w$. It is invariant because $\det(xa, b) + \det(a, xb) = \operatorname{tr}(x)\det(a, b) = 0$ for $x \in \mathfrak{sl}_2$. Its kernel is the space of the symmetric tensors, which is $U \cong V(2)$.

The Casimir element finds the same two submodules. It is $0$ on $W$ and $4$ on $U$, so $U$ is its eigenspace for $4$.
:::

## Finding a complement

An invariant projection is a solution of linear equations. So we can find a complement with a computer, or learn that there is none.

::: algorithm alg:ssla-complement (A complement of a submodule)
Input: the matrices $X_1, \dots, X_d$ of a Lie algebra on $\mathbb{Q}^n$, and an $n \times r$ matrix $M$ whose independent columns span a submodule. Output: a basis of a complement, or the answer that there is none.

1. For each $i$, find the $r \times r$ matrix $A_i$ with $X_iM = MA_i$. It is the matrix of the action on the submodule.
2. Write the linear equations $PM = I$ and $PX_i = A_iP$ for the $rn$ entries of an $r \times n$ matrix $P$.
3. If the equations have no solution, answer that there is no complement. Else return a basis of $\ker P$.
:::

The matrix $MP$ is then an invariant projection onto the submodule. Conversely, a complement gives such a projection, so step 3 gives the right answer. The algorithm does not need $L$ to be semisimple. In our tests it finds the complement $V(2)$ in $V(1) \otimes V(1)$, and it answers that $\mathbb{C}e_1 \subseteq \mathbb{C}^2$ has no complement under $\mathbb{C}e$. For large modules it is cheaper to work first on the eigenspaces of the Casimir element, since each of them is a submodule.

```go file=examples/A9/casimir/casimir.go region=complement
for a := range r {
    for k := range r { // entry (a, k) of p W = 1
        row := equation()
        for j := range n {
            row[a*n+j].Set(incl[j][k])
        }
        rhs = append(rhs, algebras.Identity(r)[a][k])
    }
}
for _, x := range m {
    act, err := restrict(x, incl) // x W = W act
    if err != nil {
        return nil, err // the span of the w_k is not a submodule
    }
    for a := range r {
        for j := range n { // entry (a, j) of p x - act p = 0
            row := equation()
            for b := range n {
                row[a*n+b].Add(row[a*n+b], x[b][j])
            }
            for b := range r {
                row[b*n+j].Sub(row[b*n+j], act[a][b])
            }
            rhs = append(rhs, new(big.Rat))
        }
    }
}
p, err := Solve(rows, rhs, r*n)
if err != nil {
    return nil, err // no complement exists
}
```

::: check chk:ssla-weyl
1. In case 3 of the lemma, where does the proof use that $L$ is semisimple?
2. Let $V$ be an $\mathfrak{sl}_2$-module of dimension $4$ with a submodule isomorphic to $V(1)$. Which modules can $V$ be?
3. Let $W \subseteq V$ be a submodule, for a semisimple $L$ over $\mathbb{C}$. Does $V/W$ embed in $V$ as a submodule?
:::
