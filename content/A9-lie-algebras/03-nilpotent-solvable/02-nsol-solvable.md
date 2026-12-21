---
title: Solvable Lie algebras
---

For subspaces $A$ and $B$ of a Lie algebra $L$, $[A, B]$ is the span of the brackets $[a, b]$ with $a \in A$ and $b \in B$. So $[L, L]$ is the derived algebra of Chapter 1. If $I$ and $J$ are ideals of $L$, then $[I, J]$ is an ideal. Indeed, for $x \in L$, $a \in I$ and $b \in J$ the Jacobi identity gives $[x, [a, b]] = [[x, a], b] + [a, [x, b]]$, and both terms lie in $[I, J]$.

::: definition def:nsol-derived-series (Derived series of a Lie algebra)
Let $L$ be a Lie algebra. Put $L^{(0)} = L$ and $L^{(i+1)} = [L^{(i)}, L^{(i)}]$ for $i \ge 0$. The chain $L = L^{(0)} \supseteq L^{(1)} \supseteq L^{(2)} \supseteq \dots$ is the **derived series of a Lie algebra** $L$.
:::

By the remark above and induction on $i$, each $L^{(i)}$ is an ideal of $L$. The chain goes down, since $L^{(1)} \subseteq L$, and if $L^{(i)} \subseteq L^{(i-1)}$ then $L^{(i+1)} = [L^{(i)}, L^{(i)}] \subseteq [L^{(i-1)}, L^{(i-1)}] = L^{(i)}$. Also $(L^{(i)})^{(j)} = L^{(i + j)}$ for all $i$ and $j$, by induction on $j$. The definition copies the derived series $G^{(i)}$ of a group in A3 (@def:solv-derived-series), with the bracket in place of the commutator of two group elements. @fig:nsol-derived-b3 shows the series of $\mathfrak{b}_3$ from @ex:nsol-b3-derived, with the brackets that make each term.

::: figure fig:nsol-derived-b3 {fig=a9-nsol-derived-b3 width=0.9}
The derived series of $\mathfrak{b}_3$, with dimensions $6$, $3$, $1$ and $0$. Each box lists a basis of one term. The arrows name the brackets that give the basis of the next term: $[E_{11}, E_{12}] = E_{12}$, $[E_{22}, E_{23}] = E_{23}$ and $[E_{12}, E_{23}] = E_{13}$.
:::

::: definition def:nsol-solvable (Solvable Lie algebra)
A Lie algebra $L$ is a **solvable Lie algebra** when $L^{(n)} = 0$ for some $n \ge 0$.
:::

In A3 a group is solvable when it has a subnormal series with abelian factors (@def:solv-solvable), and @prop:solv-derived-criterion shows that this happens exactly when the derived series reaches the trivial group. The same holds here. Suppose $L = L_0 \supseteq L_1 \supseteq \dots \supseteq L_n = 0$ are subalgebras, each an ideal of the one before, with abelian quotients $L_i/L_{i+1}$. An abelian quotient means $[L_i, L_i] \subseteq L_{i+1}$. If $L^{(i)} \subseteq L_i$, then $L^{(i+1)} \subseteq [L_i, L_i] \subseteq L_{i+1}$. So by induction $L^{(n)} \subseteq L_n = 0$. Conversely the derived series of a solvable $L$ is such a chain.

::: example ex:nsol-solvable-examples (Solvable and not solvable)
1. An abelian Lie algebra has $L^{(1)} = 0$, so it is solvable.
2. In $\mathfrak{b}_n$, the diagonal cancels in every bracket, as @sec:nsol-opening showed, so $L^{(1)} \subseteq N_1$. By the rule of levels, if $L^{(i)} \subseteq N_a$ then $L^{(i+1)} \subseteq N_{2a}$. So $L^{(i)} \subseteq N_{2^{i-1}}$ for $i \ge 1$, and $N_a = 0$ once $a \ge n$. So $\mathfrak{b}_n$ is solvable, and so is its subalgebra $\mathfrak{n}_n$.
3. Chapter 1 found the Lie algebra of dimension $2$ with basis $x, y$ and $[x, y] = y$. Here $L^{(1)} = k y$ and $L^{(2)} = [ky, ky] = 0$, so $L$ is solvable.
4. Let $k$ have characteristic other than $2$. In $\mathfrak{sl}_2$, $[h, e] = 2e$, $[h, f] = -2f$ and $[e, f] = h$, so $[\mathfrak{sl}_2, \mathfrak{sl}_2]$ contains $e$, $f$ and $h$. Thus $L^{(i)} = \mathfrak{sl}_2$ for all $i$, and $\mathfrak{sl}_2$ is not solvable.
5. By Chapter 1, $[\mathfrak{gl}_2, \mathfrak{gl}_2] = \mathfrak{sl}_2$. So the derived series of $\mathfrak{gl}_2$ is $\mathfrak{gl}_2, \mathfrak{sl}_2, \mathfrak{sl}_2, \dots$, and $\mathfrak{gl}_2$ is not solvable when the characteristic is not $2$.
:::

To decide whether a Lie algebra of matrices is solvable, we compute its derived series. The bracket is bilinear, so $[A, A]$ is spanned by the brackets of the basis vectors of $A$.

::: algorithm alg:nsol-derived-series (The derived series of a Lie algebra of matrices)
Input: matrices $x_1, \dots, x_m$ in $\mathfrak{gl}_n(\mathbb{Q})$ whose span $L$ is a Lie algebra. Output: the dimensions of $L^{(0)}, L^{(1)}, \dots$, up to the first term that is $0$ or equal to the term before.

1. Row reduce the $x_j$, read as vectors of length $n^2$, and keep a basis $B$ of $L$.
2. Form the brackets $[b, b']$ for all pairs $b, b'$ in $B$, and row reduce them to a basis $B'$ of $[L^{(i)}, L^{(i)}]$.
3. Record $|B'|$. If $B'$ is empty or $|B'| = |B|$, stop. Otherwise replace $B$ by $B'$ and go to step 2.
:::

The stop in step 3 is right: $L^{(i+1)} \subseteq L^{(i)}$, so equal dimensions mean equal terms, and from there on the series is constant and not $0$. Then $L$ is not solvable. A term of dimension $d$ costs $d^2$ brackets, each two products of $n \times n$ matrices, and one row reduction.

```go file=examples/A9/series/series.go region=derived-series
```

The tests in `examples/A9/series/series_test.go` run it on $\mathfrak{b}_n$ for $n = 2, \dots, 6$ and on $\mathfrak{sl}_2$. Each bracket is exact, with entries in `big.Rat`.

Solvable Lie algebras behave like solvable groups under the usual constructions. The next result follows A3, @thm:solv-closure.

::: proposition prop:nsol-solvable-closed (Subalgebras, quotients and extensions)
Let $L$ be a Lie algebra.

1. If $L$ is solvable, then every subalgebra of $L$ is solvable.
2. If $L$ is solvable and $\varphi \colon L \to M$ is a homomorphism of Lie algebras, then $\varphi(L)$ is solvable. In particular every quotient $L/I$ is solvable.
3. If $I$ is an ideal of $L$ and both $I$ and $L/I$ are solvable, then $L$ is solvable.
4. If $I$ and $J$ are solvable ideals of $L$, then $I + J$ is a solvable ideal of $L$.
:::

::: proof
1. Let $K$ be a subalgebra. Then $K^{(0)} \subseteq L^{(0)}$, and if $K^{(i)} \subseteq L^{(i)}$ then $K^{(i+1)} \subseteq [L^{(i)}, L^{(i)}] = L^{(i+1)}$. So $K^{(n)} \subseteq L^{(n)} = 0$.
2. Since $\varphi[a, b] = [\varphi a, \varphi b]$ and $\varphi$ is linear, $\varphi([A, B]) = [\varphi A, \varphi B]$ for subspaces $A$ and $B$. By induction $\varphi(L)^{(i)} = \varphi(L^{(i)})$, and this is $0$ for $i = n$. The quotient $L/I$ is the image of the map $x \mapsto x + I$.
3. Let $\pi \colon L \to L/I$ be the quotient map, and let $(L/I)^{(n)} = 0$ and $I^{(m)} = 0$. By part 2, $\pi(L^{(n)}) = (L/I)^{(n)} = 0$, so $L^{(n)} \subseteq I$. By part 1 for the subalgebra $L^{(n)}$ of $I$, $L^{(n + m)} = (L^{(n)})^{(m)} \subseteq I^{(m)} = 0$.
4. The sum $I + J$ is an ideal, since $[x, a + b] = [x, a] + [x, b]$. By the isomorphism theorems of Chapter 1, $(I + J)/J$ is isomorphic to $I/(I \cap J)$, which is solvable by part 2. Also $J$ is a solvable ideal of $I + J$. So $I + J$ is solvable by part 3.
:::

@exr:nsol-solvable-closed asks for the same rules for nilpotent Lie algebras, where the rule for extensions fails.

::: pitfall
Part 4 needs ideals. In $\mathfrak{sl}_2$ the lines $k e$ and $k f$ are abelian subalgebras, so both are solvable. But a subalgebra that contains $e$ and $f$ contains $h = [e, f]$, so the smallest subalgebra that contains both lines is $\mathfrak{sl}_2$, which is not solvable.
:::

Part 4 gives every Lie algebra a largest solvable ideal.

::: proposition prop:nsol-radical (The radical)
Let $L$ be a Lie algebra of finite dimension. Then $L$ has a solvable ideal that contains every solvable ideal of $L$, and only one.
:::

::: proof
The ideal $0$ is solvable, so there are solvable ideals. Since $L$ has finite dimension, we can choose a solvable ideal $R$ of the largest dimension. Let $S$ be any solvable ideal. By @prop:nsol-solvable-closed, part 4, $R + S$ is a solvable ideal. It contains $R$ and has dimension at most $\dim R$, so $R + S = R$ and $S \subseteq R$. If $R'$ has the same property, then $R \subseteq R'$ and $R' \subseteq R$.
:::

::: definition def:nsol-radical (Radical of a Lie algebra)
The ideal of @prop:nsol-radical is the **radical of a Lie algebra** $L$, written $\operatorname{Rad} L$.
:::

If $L$ is solvable, then $\operatorname{Rad} L = L$, as for $\mathfrak{b}_n$. Let $k$ have characteristic other than $2$. Chapter 1 shows that the only ideals of $\mathfrak{sl}_2$ are $0$ and $\mathfrak{sl}_2$. The second is not solvable, so $\operatorname{Rad} \mathfrak{sl}_2 = 0$. @sec:nsol-semisimple finds that $\operatorname{Rad} \mathfrak{gl}_2$ is the line of scalar matrices.

::: check chk:nsol-solvable
1. In the Lie algebra with basis $x, y$ and $[x, y] = y$, is the line $k x$ an ideal? Is $k y$?
2. Let $L$ be solvable and $I$ an ideal. Which part of @prop:nsol-solvable-closed shows that $I$ is solvable?
3. Find $\operatorname{Rad} \mathfrak{b}_2$ and $\operatorname{Rad} \mathfrak{n}_3$.
:::
