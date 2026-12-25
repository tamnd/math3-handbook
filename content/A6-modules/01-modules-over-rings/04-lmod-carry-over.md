---
title: What carries over from A4
---

A4 built submodules, quotients, homomorphisms and direct sums over a commutative ring. Most of the proofs there never used $rs = sr$. This section goes through them and marks the two places where commutativity was used.

## The constructions that do not change

From now on a module is a left module unless we say otherwise. The definitions of A4, Chapter 8, apply to left modules over any ring with no change in the words.

- A [[submodule]] of $M$ is a subgroup $N$ with $rn \in N$ for all $r \in R$ and $n \in N$. The submodule test (@prop:modh-submodule-test) holds with the same proof. The submodules of ${}_R R$ are the left ideals.
- The [[quotient-module|quotient]] $M/N$ is a module with $r(m + N) = rm + N$. This is well defined because $N$ is closed under the action.
- A [[module-homomorphism|homomorphism]] $\varphi : M \to N$ is an additive map with $\varphi(rm) = r\varphi(m)$. Its kernel and image are submodules.
- The three isomorphism theorems (@thm:modh-isomorphism-theorems) and the correspondence between submodules of $M/N$ and submodules of $M$ that contain $N$ hold word for word.
- The [[module-direct-sum|direct sum]] $M \oplus N$ has $r(m, n) = (rm, rn)$, and the internal direct sum (@prop:modh-internal) and the test for summands by projections (@prop:modh-summand) hold.
- For a right module or a bimodule, the same words hold with the products written on the other side.

The submodule spanned by a subset $S$ is the set of finite sums $r_1 s_1 + \dots + r_k s_k$ with $r_i \in R$ and $s_i \in S$. Note the side: the coefficients stand on the left. For $S = \{m\}$ we get the cyclic submodule $Rm$, and $r \mapsto rm$ is a homomorphism ${}_R R \to M$ onto it, with kernel the left ideal $\operatorname{Ann}(m) = \{r : rm = 0\}$. So $Rm \cong R/\operatorname{Ann}(m)$, as in A4.

When $M$ is finite and the ring is given by a few generators that act on $M$, the span can be computed by closing a set under sums and under the generators. Doing this for every element in turn lists all the submodules.

::: algorithm alg:lmod-submodules (Submodules of a finite module) {lean="none: this library has only one step of the algorithm"}
Input: a finite abelian group $M$ and maps $g_1, \dots, g_s$ of $M$ that generate the action of the ring. Output: the list of the submodules of $M$.

1. Start the list with the zero submodule.
2. For each submodule $N$ on the list and each element $m \notin N$, compute the span of $N \cup \{m\}$: repeat adding sums of two elements and images $g_i(n)$ until nothing new appears.
3. Add the span to the list if it is new. Stop when a pass adds nothing.
:::

The function `Submodules` keeps a queue of the submodules found so far and a map `found` from each one to its elements:

```go file=examples/A6/modules/modules.go region=submodules
for len(queue) > 0 {
    s := queue[0]
    queue = queue[1:]
    in := make([]bool, m.size)
    for _, x := range s {
        in[x] = true
    }
    for x := 0; x < m.size; x++ {
        if in[x] {
            continue
        }
        t := m.Span(append(append([]int(nil), s...), x))
        if k := key(t); found[k] == nil {
            found[k] = t
            queue = append(queue, t)
        }
    }
}
```

Every submodule is reached, since it is spanned by its elements, added one at a time. The tests of the package find $6$ submodules of $\mathbb{Z}/12$, $8$ of $\mathbb{Z}/4 \oplus \mathbb{Z}/2$, and $5$ of $\mathbb{F}_2^2$ with no action. They find $2$ submodules of $\mathbb{F}_2^2$ as a module over $M_2(\mathbb{F}_2)$, where only $0$ and the whole space are closed under all matrices.

## The first change: homomorphisms are only a group

In A4, @prop:modh-hom-module made $\operatorname{Hom}_R(M, N)$ an $R$-module by $(r\varphi)(m) = r\varphi(m)$. Over a ring that is not commutative this map is not a homomorphism:
$$
(r\varphi)(sm) = rs\,\varphi(m), \qquad s\,(r\varphi)(m) = sr\,\varphi(m),
$$
and these differ when $rs \neq sr$. The sum of two homomorphisms is still a homomorphism, so $\operatorname{Hom}_R(M, N)$ is an abelian group. In general it is no more than that.

A bimodule gives back some of the structure. If $M$ is an $(R, S)$-bimodule, then $\operatorname{Hom}_R(M, N)$ is a left $S$-module by $(s\varphi)(m) = \varphi(ms)$. The check is short:
$$
(s\varphi)(rm) = \varphi(rms) = r\varphi(ms) = r(s\varphi)(m),
$$
and $((st)\varphi)(m) = \varphi(mst) = (t\varphi)(ms) = (s(t\varphi))(m)$. The side changes: the right action on $M$ gives a left action on the maps out of $M$. In the same way, if $N$ is an $(R, T)$-bimodule, then $\operatorname{Hom}_R(M, N)$ is a right $T$-module by $(\varphi t)(m) = \varphi(m)t$.

For example, the isomorphism $\operatorname{Hom}_R(R, N) \to N$, $\varphi \mapsto \varphi(1)$, of @prop:modh-hom-from-r holds over any ring, and it is an isomorphism of left $R$-modules when $R$ acts on the maps by $(s\varphi)(r) = \varphi(rs)$.

## The second change: multiplication by r is not a homomorphism

Over a commutative ring, each $r$ gives a homomorphism $\mu_r : M \to M$, $m \mapsto rm$. A4 used this often, for example to define the torsion submodule and the module $M/rM$. Over any ring,
$$
\mu_r(sm) = rsm \quad\text{and}\quad s\mu_r(m) = srm,
$$
so $\mu_r$ is a homomorphism of left $R$-modules when $r$ commutes with all of $R$, that is, when $r$ is in the center $Z(R)$. For $r$ outside the center, $rM$ need not be a submodule.

::: example ex:lmod-rm (A set rM that is not a submodule)
Let $R = M_2(k)$, $M = R$ and $r = e_{11} = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$. Then $rM$ is the set of matrices with second row $0$. It is not closed under left multiplication, since $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} e_{11} = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$. It is a right ideal, as in @sec:lmod-right. The set $Mr$ is the set of matrices with second column $0$, and it is a left ideal.
:::

The repair is to use ideals. For a two-sided ideal $I$, the set $IM$ of finite sums $\sum a_i m_i$ with $a_i \in I$ is a submodule, since $r a_i \in I$. Then $M/IM$ is a module over the ring $R/I$. This is the form in which Nakayama's lemma appears in Chapter 12.

::: check chk:lmod-carry-over
1. Let $R = T_2(k)$ act on columns $k^2$. Find $\operatorname{Ann}(e_1)$ and $\operatorname{Ann}(e_2)$.
2. Let $M$ be a left $M_2(k)$-module. Is $\operatorname{Hom}_{M_2(k)}(M, M)$ a module over $M_2(k)$ by $(r\varphi)(m) = r\varphi(m)$?
3. Which elements $r \in \mathbb{H}$ give a homomorphism $m \mapsto rm$ of the left $\mathbb{H}$-module $\mathbb{H}$?
:::
