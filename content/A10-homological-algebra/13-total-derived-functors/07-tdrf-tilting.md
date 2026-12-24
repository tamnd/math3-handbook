---
title: Tilting and derived equivalences
---

## Tilting modules

Two rings have equivalent module categories exactly when one ring has a finitely generated projective generator with the other ring as its ring of endomorphisms (@thm:mrt-morita). For derived categories we can replace the generator by something weaker. Write $\operatorname{add} T$ for the direct summands of the finite direct sums of copies of $T$.

::: definition def:tdrf-tilting (Tilting module) {lean="none: Mathlib has no tilting modules and tilting complexes"}
A left $R$-module $T$ is a **tilting module** if

1. $T$ has a finite resolution by finitely generated projective modules;
2. $\operatorname{Ext}^i_R(T, T) = 0$ for all $i > 0$;
3. there is an exact sequence $0 \to R \to T^0 \to \dots \to T^r \to 0$ with all $T^i$ in $\operatorname{add} T$.
:::

Let $S = \operatorname{End}_R(T)^{\mathrm{op}}$. Then $T$ is an $(R, S)$-bimodule with $x \cdot s = s(x)$. By @thm:tdrf-adjunction the functor
$$ \Psi = T \otimes^{\mathbf{L}}_S -\colon \mathsf{D}(S) \to \mathsf{D}(R) \quad \text{is left adjoint to} \quad \Phi = \mathbf{R}\operatorname{Hom}_R(T, -) . $$ {#eq:tdrf-tilting-pair}

::: theorem thm:tdrf-tilting (Tilting modules give equivalences) {lean="none: the statement uses tilting modules and tilting complexes, which Mathlib does not have"}
Let $T$ be a tilting module over $R$, and let $S = \operatorname{End}_R(T)^{\mathrm{op}}$. Then $\Phi\colon \mathsf{D}(R) \to \mathsf{D}(S)$ and $\Psi$ are inverse equivalences of triangulated categories. $\Phi$ sends $T$ to $S$.
:::

::: proof
Let $u\colon P \to T$ be a resolution as in condition 1, so $P$ is a bounded complex.

*The unit.* The complex $\operatorname{Hom}^\bullet_R(P, T)$ has the cohomology $\operatorname{Ext}^i_R(T, T)$. By condition 2 the map $S \to \operatorname{Hom}^\bullet_R(P, T)$, $s \mapsto s \circ u$, is a quasi-isomorphism of complexes of right $S$-modules. Let $E$ be a K-projective complex of left $S$-modules. By @lem:tdrf-flat, applied to the cone,
$$ E \to \operatorname{Hom}^\bullet_R(P, T) \otimes_S E $$
is a quasi-isomorphism. Here $P$ is bounded, and its terms are finitely generated and projective. As in @thm:tdrf-perfect-dual, the map
$$ \operatorname{Hom}^\bullet_R(P, T) \otimes_S E \to \operatorname{Hom}^\bullet_R(P, T \otimes_S E), \qquad (f \otimes y)(p) = (-1)^{|y||p|}f(p) \otimes y , $$
is an isomorphism. The composite sends $y$ to the map $p \mapsto u(p) \otimes y$, since $u(p) = 0$ for $|p| \neq 0$. This is the unit $E \to \Phi\Psi(E)$. So the unit is an isomorphism for every object of $\mathsf{D}(S)$.

*The counit.* For $X$ in $\mathsf{D}(R)$ complete the counit to a distinguished triangle $\Psi\Phi(X) \to X \to Y \to \Psi\Phi(X)[1]$. The composite of the unit of $\Phi(X)$ with $\Phi$ of the counit is the identity. So $\Phi$ of the counit is an isomorphism, and $\Phi(Y) = 0$. That is, $\operatorname{Hom}_{\mathsf{D}(R)}(T, Y[n]) = 0$ for all $n$. The same holds for each module in $\operatorname{add} T$. Cut the sequence in condition 3 into short exact sequences, and use their triangles from the right to the left. So $H^n(Y) = \operatorname{Hom}_{\mathsf{D}(R)}(R, Y[n]) = 0$ for all $n$, and $Y = 0$. The counit is an isomorphism.
:::

For a finitely generated projective generator $T$, the theorem is the Morita theorem on the level of complexes.

## The row of three vertices

::: example ex:tdrf-tilting (The answer to the opening question)
Let $R$ and the modules $[i, j]$ be as in @ex:tdrf-opening, and let
$$ T = P_1 \oplus P_3 \oplus S_3, \qquad S_3 = [3, 3] = P_3/P_2 . $$ {#eq:tdrf-tilting-module}
@fig:tdrf-summands shows the three summands. The resolution $0 \to P_2 \to P_3 \to S_3 \to 0$ gives, for each module $X$,
$$ \operatorname{Hom}_R(S_3, X) = \ker(X_3 \to X_2), \qquad \operatorname{Ext}^1_R(S_3, X) = \operatorname{coker}(X_3 \to X_2) . $$ {#eq:tdrf-ext-s}
The second space is $0$ for $X = P_1$, $P_3$ and $S_3$, so condition 2 holds. As $R = P_1 \oplus P_2 \oplus P_3$, condition 3 is the sequence $0 \to R \to P_1 \oplus P_3 \oplus P_3 \to S_3 \to 0$. So $T$ is a tilting module.

The nonzero maps between different summands are $P_1 \to P_3$ and $P_3 \to S_3$, up to scalars, and their composite is $0$. So $\operatorname{End}_R(T)$ has the dimension $5$. A left module over $S = \operatorname{End}_R(T)^{\mathrm{op}}$ is a row $N_c \to N_b \to N_a$ with the composite $0$, where $a$, $b$, $c$ belong to $P_1$, $P_3$, $S_3$. This is the algebra $R/ke_{13}$ of @eq:tdrf-relation. So $\mathsf{D}(R) \simeq \mathsf{D}(R/ke_{13})$.
:::

::: figure fig:tdrf-summands {fig=a10-tdrf-summands width=0.85}
The three summands of $T$, and the maps between them. A filled dot is a space $k$. The two arrows compose to $0$, because the image of $P_1$ in $P_3$ is in the kernel $P_2$ of $P_3 \to S_3$.
:::

The row of $\Phi(X)$ has the entries $X_1$, $X_3$ and $\mathbf{R}\operatorname{Hom}_R(S_3, X)$ at $a$, $b$ and $c$. With @eq:tdrf-ext-s we get all images. We write the dimensions in the order $(a, b, c)$.

| $X$ | $[1,1]$ | $[2,3]$ | $[1,3]$ | $[3,3]$ | $[2,2]$ | $[1,2]$ |
|---|---|---|---|---|---|---|
| $H^0(\Phi(X))$ | $(1,0,0)$ | $(0,1,0)$ | $(1,1,0)$ | $(0,1,1)$ | $0$ | $(1,0,0)$ |
| $H^1(\Phi(X))$ | $0$ | $0$ | $0$ | $0$ | $(0,0,1)$ | $(0,0,1)$ |

Four modules go to modules, and $[2, 2]$ goes to a module in degree $1$. The module $[1, 2] = P_2$ goes to a complex with two cohomology groups. It is indecomposable, since $P_2$ is, so it is not the sum of its cohomology groups. By @eq:tdrf-relation-resolution the reason is $\operatorname{Ext}^2_S(S_c, S_a) = k$. @fig:tdrf-tilting shows both rings in one strip.

::: figure fig:tdrf-tilting {fig=a10-tdrf-tilting width=1.0}
A part of the one category $\mathsf{D}^b(R) \simeq \mathsf{D}^b(S)$. The dots are indecomposable objects, and the arrows are maps between neighbors. Filled region: the six $R$-modules. Rings: the five objects that $\Phi$ sends to $S$-modules.
:::

Each ring chooses its own modules as objects in degree $0$. The two choices have four objects in common.

::: algorithm alg:tdrf-quiver (Ext groups over a quiver algebra)
Input: a finite quiver without closed paths, with zero relations, and two representations $M$ and $N$ over a finite field. Output: the dimensions of $\operatorname{Ext}^i(M, N)$.

1. Choose a basis of $M_v$ modulo the images of the arrows into $v$, for each vertex $v$. This gives a map from a sum of modules $P_v$ onto $M$.
2. Find the kernel, and go back to step 1 with it, until it is $0$.
3. Apply $\operatorname{Hom}(-, N)$ with $\operatorname{Hom}(P_v, N) = N_v$, and find the ranks of the matrices.
:::

The second step ends, because the kernel lives on later vertices. The program finds the dimension $5$ of $\operatorname{End}_R(T)$ and the zeros of condition 2.

```go file=examples/A10/tdrf/quiver.go region=ext
    var dims, ranks []int
    amb, sub := m, whole(m) // sub is the module to cover, inside amb
    var last []Gen
    for {
        gens := q.generators(amb, sub, p) // step 1
        if len(gens) == 0 {
            break
        }
        dim := 0 // of Hom(sum of P_v, N) = sum of N_v
        for _, g := range gens {
            dim += n.Dim[g.Vertex]
        }
        if len(dims) > 0 {
            ranks = append(ranks, q.rank(last, gens, n, p)) // step 3
        }
        dims = append(dims, dim)
        amb, sub = q.cover(amb, gens, p) // step 2
        last = gens
    }
    ext := append([]int(nil), dims...)
    for i, r := range ranks { // the matrix from term i to term i+1
        ext[i] -= r
        ext[i+1] -= r
    }
```

## Derived equivalences

A ring can have the same derived category as $R$ without a tilting module. Then complexes replace the module $T$.

::: definition def:tdrf-equivalence (Derived equivalence and tilting complex) {lean="none: Mathlib has no tilting modules and tilting complexes"}
A **derived equivalence** between rings $R$ and $S$ is an equivalence of triangulated categories $\mathsf{D}(R) \to \mathsf{D}(S)$. A **tilting complex** over $R$ is a perfect complex $T$ with two properties. First, $\operatorname{Hom}_{\mathsf{D}(R)}(T, T[n]) = 0$ for all $n \neq 0$. Second, $R$ belongs to the smallest triangulated subcategory of $\mathsf{D}(R)$ that contains $T$ and is closed under direct summands.
:::

A tilting module is a tilting complex. An equivalence $\mathsf{D}(S) \to \mathsf{D}(R)$ sends $S$ to a tilting complex, because perfect complexes are the compact objects (@thm:dcat-perfect). Rickard proved the converse.

::: theorem thm:tdrf-rickard (Rickard) {lean="none: the statement uses tilting modules and tilting complexes, which Mathlib does not have"}
For rings $R$ and $S$ these are equivalent.

1. There is a derived equivalence $\mathsf{D}(R) \to \mathsf{D}(S)$.
2. The homotopy categories of bounded complexes of finitely generated projective modules over $R$ and over $S$ are equivalent as triangulated categories.
3. There is a tilting complex $T$ over $R$ with $\operatorname{End}_{\mathsf{D}(R)}(T)^{\mathrm{op}} \cong S$.
:::

We do not prove the theorem. See [@rickard1989], and [@keller1994] for unbounded complexes. The problem is that $S$ acts on $T$ only up to homotopy, so $T$ is not a complex of bimodules.

::: check chk:tdrf-tilting
1. Is $R$ a tilting module over $R$? Which ring is $S$?
2. Show that $[1, 1] \oplus [2, 2] \oplus [3, 3]$ is not a tilting module over $R$.
3. What is $\Phi(P_3)$ in @ex:tdrf-tilting? Is it projective over $S$?
:::
