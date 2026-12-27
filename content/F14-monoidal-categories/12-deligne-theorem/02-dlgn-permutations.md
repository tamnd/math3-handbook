---
title: Permutations of tensor powers
---

Swap the two factors of $K^d \otimes K^d$. The basis vector $e_i \otimes e_j$ is fixed exactly if $i = j$. So the trace of the swap is $d$, and the trace of the identity is $d^2$. In general, a permutation $w$ of $n$ factors fixes the basis vector $e_{i_1} \otimes \dots \otimes e_{i_n}$ exactly if the index is constant on each cycle of $w$. The trace is $d$ to the power of the number of cycles. Is this true for an object without a basis?

Let $X$ be an object of a symmetric monoidal category. The symmetries $\sigma_{X, X}$ at the places $i$ and $i + 1$ satisfy the relations of the generators $s_i$ of $S_n$ (@thm:brcr-symmetric-presentation). So there is exactly one homomorphism from $S_n$ to the automorphisms of $X^{\otimes n}$ that sends $s_i$ to the symmetry at these places. We write it $w \mapsto P_w$. It moves the factor at the place $i$ to the place $w(i)$, and $P_v \circ P_w = P_{v w}$. For the odd line, $P_w = \operatorname{sgn}(w)$.

## Closing one strand

To compute a trace of $X^{\otimes n}$ we close the strands one after the other. Let $\mathcal{C}$ be a pivotal category. The *partial trace* of a morphism $h \colon Z \otimes X \to Y \otimes X$ is
$$ \operatorname{ptr}_X(h) = (1_Y \otimes \widetilde{\operatorname{ev}}_X) \circ (h \otimes 1_{X^*}) \circ (1_Z \otimes \operatorname{coev}_X) \colon Z \to Y . $$ {#eq:dlgn-partial-trace}

::: lemma lem:dlgn-partial-trace (Rules for the partial trace)
Let $h \colon Z \otimes X \to Y \otimes X$ be a morphism of a pivotal category.

1. $\operatorname{ptr}_X(h \circ (f \otimes 1_X)) = \operatorname{ptr}_X(h) \circ f$ for $f \colon Z' \to Z$, and $\operatorname{ptr}_X((g \otimes 1_X) \circ h) = g \circ \operatorname{ptr}_X(h)$ for $g \colon Y \to Y'$.
2. If $Y = Z$, then $\operatorname{tr}_r(h) = \operatorname{tr}_r(\operatorname{ptr}_X(h))$.
3. In a compact closed category $\operatorname{ptr}_X(\sigma_{X, X}) = 1_X$.
:::

::: proof
*Part 1.* The morphism $f$ acts on the first factor only, so by the interchange law it passes $1 \otimes \operatorname{coev}_X$. The same holds for $g$ and $1 \otimes \widetilde{\operatorname{ev}}_X$.

*Part 2.* The turns of $Z \otimes X$ are nested: $\operatorname{coev}_{Z \otimes X} = (1_Z \otimes \operatorname{coev}_X \otimes 1_{Z^*}) \circ \operatorname{coev}_Z$ and $\widetilde{\operatorname{ev}}_{Z \otimes X} = \widetilde{\operatorname{ev}}_Z \circ (1_Z \otimes \widetilde{\operatorname{ev}}_X \otimes 1_{Z^*})$, by @eq:rgpv-dual-tensor and @eq:rgpv-pivotal. We insert them in $\operatorname{tr}_r(h)$ of @eq:rgpv-trace, and we see @eq:dlgn-partial-trace in the middle.

*Part 3.* The hexagon says $\sigma_{X, X \otimes X^*} = (1_X \otimes \sigma_{X, X^*}) \circ (\sigma_{X, X} \otimes 1_{X^*})$, and $\widetilde{\operatorname{ev}}_X = \operatorname{ev}_X \circ \sigma_{X, X^*}$ by @eq:rgpv-symmetric-turns. So
$$ \operatorname{ptr}_X(\sigma_{X, X}) = (1_X \otimes \operatorname{ev}_X) \circ \sigma_{X, X \otimes X^*} \circ (1_X \otimes \operatorname{coev}_X) = (1_X \otimes \operatorname{ev}_X) \circ (\operatorname{coev}_X \otimes 1_X) = 1_X . $$
The second step is the naturality of $\sigma$, and the last one is @eq:rgpv-zigzag.
:::

A loop on a strand that crosses itself can be pulled straight. This is all that we need.

::: proposition prop:dlgn-cycles (The trace of a permutation counts cycles)
Let $\mathcal{C}$ be a compact closed category, $X$ an object and $t = \dim X \in \operatorname{End}(I)$. For $w \in S_n$ let $\operatorname{cyc}(w)$ be the number of cycles of $w$, where the fixed points count as cycles. Then
$$ \operatorname{tr}(P_w) = t^{\operatorname{cyc}(w)} . $$ {#eq:dlgn-cycles}
:::

::: proof
*Step 1: one cycle.* Let $w = s_1 s_2 \cdots s_{n - 1}$, a cycle of length $n$. Put $v = s_1 \cdots s_{n - 2} \in S_{n - 1}$. Then $P_w = (P_v \otimes 1_X) \circ (1 \otimes \sigma_{X, X})$. We close the last strand. By parts 1 and 3 of @lem:dlgn-partial-trace,
$$ \operatorname{ptr}_X(P_w) = P_v \circ (1 \otimes \operatorname{ptr}_X(\sigma_{X, X})) = P_v . $$
By part 2, $\operatorname{tr}(P_w) = \operatorname{tr}(P_v)$. We repeat this until one strand is left, and $\operatorname{tr}(P_w) = \operatorname{tr}(1_X) = t$.

*Step 2: all permutations.* Let $w$ have the cycle lengths $n_1, \dots, n_r$. It is conjugate to the permutation $w'$ that is the cycle of step 1 on the first $n_1$ places, then the cycle of step 1 on the next $n_2$ places, and so on. If $w = v w' v^{-1}$, then $\operatorname{tr}(P_w) = \operatorname{tr}(P_v P_{w'} P_v^{-1}) = \operatorname{tr}(P_{w'})$, by part 1 of @prop:rgpv-trace-rules. The category is spherical by @thm:rgpv-symmetric-pivotal, so by part 2 of the same proposition the trace of a tensor product is the product of the traces. By step 1 each of the $r$ factors is $t$.
:::

In the first picture of @fig:dlgn-cycles the permutation is $(1 \ 2 \ 4)(3)$. One loop runs through three strands, the other one through one strand.

::: example ex:dlgn-four-factors (The 24 permutations of four factors)
In $S_4$ there is one permutation with 4 cycles, 6 transpositions have 3 cycles, 11 permutations have 2 cycles (8 of type $(3, 1)$ and 3 of type $(2, 2)$), and 6 have one cycle. The sum of the traces is
$$ t^4 + 6 t^3 + 11 t^2 + 6 t = t(t + 1)(t + 2)(t + 3) . $$
In characteristic 0 the symmetrizer $\frac{1}{24} \sum_w P_w$ is an idempotent, and it has the trace $\binom{t + 3}{4}$. For $t = d$ this is the dimension of the fourth symmetric power of $K^d$.
:::

## The sum of all permutations is a product

Why does the sum of the traces split into linear factors? The reason is an identity in the group algebra, before we take any trace. The *Jucys-Murphy elements* are
$$ J_i = \sum_{j < i} (j \ \ i) \in K[S_n] , \qquad 1 \leq i \leq n , $$ {#eq:dlgn-jucys-murphy}
so $J_1 = 0$, $J_2 = (1 \ 2)$ and $J_3 = (1 \ 3) + (2 \ 3)$.

::: lemma lem:dlgn-product (A product of Jucys-Murphy elements)
For each $t \in K$ we have in $K[S_n]$
$$ \sum_{w \in S_n} t^{\operatorname{cyc}(w)} \, w = (t + J_1)(t + J_2) \cdots (t + J_n) . $$ {#eq:dlgn-product}
:::

::: proof
By induction on $n$. For $n = 1$ both sides are $t$. Let $n > 1$, and let $S_{n - 1} \subset S_n$ be the permutations that fix $n$. A permutation $w$ with $w(n) = n$ is an element of $S_{n - 1}$ and has the fixed point $n$ as one more cycle. A permutation $w$ with $w(n) \neq n$ can be written in exactly one way as $w = v \, (j \ \ n)$ with $j < n$ and $v \in S_{n - 1}$: here $j = w^{-1}(n)$. The cycle of $v$ through $j \mapsto v(j)$ becomes $j \mapsto n \mapsto v(j)$ in $w$. So $w$ and $v$ have the same number of cycles. Together
$$ \sum_{w \in S_n} t^{\operatorname{cyc}(w)} \, w = \sum_{v \in S_{n - 1}} t^{\operatorname{cyc}(v)} \, v \, \Bigl( t + \sum_{j < n} (j \ \ n) \Bigr) = \Bigl( \sum_{v \in S_{n - 1}} t^{\operatorname{cyc}(v)} \, v \Bigr) (t + J_n) . $$
:::

The homomorphisms $w \mapsto 1$ and $w \mapsto \operatorname{sgn}(w) = (-1)^{n - \operatorname{cyc}(w)}$ from $K[S_n]$ to $K$ send $J_i$ to $i - 1$ and to $1 - i$. So @eq:dlgn-product gives
$$ \sum_w t^{\operatorname{cyc}(w)} = \prod_{i = 1}^{n} (t + i - 1) , \qquad \sum_w \operatorname{sgn}(w) \, t^{\operatorname{cyc}(w)} = \prod_{i = 1}^{n} (t - i + 1) . $$ {#eq:dlgn-two-characters}
Divided by $n!$ these are the dimensions of the $n$-th symmetric and exterior power, as in @eq:dlgn-half-powers. The next section does the same for all irreducible characters of $S_n$.

::: check chk:dlgn-permutations
1. Find $\operatorname{tr}(P_w)$ for $w = (1 \ 3)(2 \ 5 \ 4)$ in $S_6$.
2. Expand $(t + J_1)(t + J_2)(t + J_3)$ and find the coefficient of $(1 \ 2 \ 3)$.
3. Where does the proof of @prop:dlgn-cycles use that the category is spherical?
:::
