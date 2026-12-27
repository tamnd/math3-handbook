---
title: The symmetry sees more
---

The groups $D_4$ and $Q_8$ have the same character table (@prop:ctab-d4-q8). By @eq:rphf-fusion they have the same fusion rules: four lines, which form a group isomorphic to $(\mathbb{Z}/2)^2$, and a plane $V$ with $L V = V$ for each line $L$ and $V^2$ the sum of the four lines. So the two representation rings are isomorphic, and each irreducible representation has a partner. In @sec:rphf-opening we saw that the invariant tensor in $V \otimes V$ is symmetric for $D_4$ and changes its sign under the flip for $Q_8$. Now we show what this sign is, and that no equivalence of symmetric monoidal categories can change it.

## The sign of the flip on invariants

Let $\sigma \colon V \otimes V \to V \otimes V$ be the flip. If $u \colon \mathbb{C} \to V \otimes V$ is a morphism of $\operatorname{Rep}_{\mathbb{C}}(G)$, then $\sigma \circ u$ is one too. So $u \mapsto \sigma \circ u$ is a linear map of the space $\operatorname{Hom}_G(\mathbb{C}, V \otimes V)$, and its square is 1.

::: proposition prop:rphf-indicator (The indicator is a trace of the flip)
Let $G$ be a finite group and $V$ a complex representation of finite dimension with the character $\chi$. The trace of $u \mapsto \sigma \circ u$ on $\operatorname{Hom}_G(\mathbb{C}, V \otimes V)$ is
$$ \dim (S^2 V)^G - \dim (\Lambda^2 V)^G = \nu(\chi) , $$ {#eq:rphf-indicator}
where $\nu(\chi) = \frac{1}{|G|} \sum_g \chi(g^2)$ is the [[frobenius-schur-indicator|Frobenius-Schur indicator]] of @def:fsi-indicator. Now let $V$ be irreducible. If $V \cong V^*$, then the space is a line, and $\sigma \circ u = \nu(\chi) u$ with $\nu(\chi) = 1$ or $-1$. If $V \not\cong V^*$, then the space is 0 and $\nu(\chi) = 0$.
:::

::: proof
A morphism $u \colon \mathbb{C} \to V \otimes V$ is given by the invariant vector $u(1)$. The space $V \otimes V$ is the direct sum of the symmetric tensors $S^2 V$, where $\sigma = 1$, and the antisymmetric tensors $\Lambda^2 V$, where $\sigma = -1$. Both are subrepresentations. So the trace is the difference of the two dimensions. The characters of $S^2 V$ and $\Lambda^2 V$ at $g$ are $\frac{1}{2} (\chi(g)^2 + \chi(g^2))$ and $\frac{1}{2} (\chi(g)^2 - \chi(g^2))$ by @prop:chor-sym-alt. The dimension of the invariants is the mean of the character (@prop:chor-hom-dim). So the difference is the mean of $\chi(g^2)$.

Let $V$ be irreducible. By @prop:rgal-dual-tensor-hom, $\operatorname{Hom}_G(\mathbb{C}, V \otimes V) \cong \operatorname{Hom}_G(V^*, V)$. By Schur's lemma this is a line if $V^* \cong V$ and 0 if not. On a line the map with the square 1 is multiplication by $1$ or $-1$, and this number is its trace.
:::

::: figure fig:rphf-invariant {fig=f14-rphf-invariant width=0.95}
The invariant tensor of the plane $V$ as a cup, followed by the flip. For $D_4$ the result is the cup, and for $Q_8$ it is minus the cup. The formula for each cup is written below it.
:::

For the plane of $D_4$ we have $\chi(1) = 2$, $\chi(r^2) = -2$ and $\chi = 0$ elsewhere. The squares are $r^2$ for the two elements of order 4 and $1$ for the other six. So $\nu = \frac{1}{8} (6 \cdot 2 - 2 \cdot 2) = 1$. For $Q_8$ the squares are $1$ for two elements and $-1$ for six, so $\nu = \frac{1}{8} (2 \cdot 2 - 6 \cdot 2) = -1$. In the words of @thm:fsi-indicator the plane of $D_4$ has real type and the plane of $Q_8$ has quaternionic type.

## Two categories that are not equivalent

::: corollary cor:rphf-d4-q8 (The dihedral group and the quaternion group)
There is no braided monoidal functor from $\operatorname{Rep}_{\mathbb{C}}(D_4)$ to $\operatorname{Rep}_{\mathbb{C}}(Q_8)$ that is an equivalence. Here the braidings are the flips, and we do not ask that the functor is linear.
:::

::: proof
Let $(F, \varphi, \varphi_0)$ be such a functor. An object of $\operatorname{Rep}_{\mathbb{C}}(G)$ is invertible for $\otimes$ exactly if it has dimension 1, since dimensions multiply and $L \otimes L^* \cong \mathbb{C}$ for a line $L$. An irreducible representation is a nonzero object whose only subobjects are 0 and itself, and an equivalence preserves this property. Also $F$ preserves invertible objects and reflects them, since it is monoidal. The plane $V$ is the only irreducible object of $\operatorname{Rep}_{\mathbb{C}}(D_4)$ that is not invertible, up to isomorphism, and the same holds for the plane $W$ of $Q_8$. So $F(V) \cong W$.

Let $u \colon \mathbb{C} \to V \otimes V$ be the invariant tensor of $D_4$. It is not 0 and $\sigma \circ u = u$. Put
$$ w = \varphi_{V, V}^{-1} \circ F(u) \circ \varphi_0 \colon \mathbb{C} \to F(V) \otimes F(V) . $$
Since $F$ is faithful and takes zero morphisms to zero morphisms, $w \ne 0$. By @eq:brcr-braided-functor, $\sigma \circ \varphi_{V, V}^{-1} = \varphi_{V, V}^{-1} \circ F(\sigma)$. Hence $\sigma \circ w = \varphi_{V, V}^{-1} \circ F(\sigma \circ u) \circ \varphi_0 = w$. The flip is natural, so an isomorphism $F(V) \cong W$ turns $w$ into a nonzero morphism $w' \colon \mathbb{C} \to W \otimes W$ with $\sigma \circ w' = w'$. But by @prop:rphf-indicator each such morphism satisfies $\sigma \circ w' = -w'$. This is a contradiction.
:::

The proof uses only the flip. What if we forget it and look at linear functors that are monoidal equivalences? We state two results without proof. Tambara and Yamagami classified the semisimple linear monoidal categories with fusion rules like these [@tambarayamagami1998]. It follows that even without the flips $\operatorname{Rep}_{\mathbb{C}}(D_4)$ and $\operatorname{Rep}_{\mathbb{C}}(Q_8)$ are not equivalent. But in general the monoidal category does not determine the group. Etingof and Gelaki call two finite groups isocategorical if there is such an equivalence between their representation categories, and they construct pairs of isocategorical groups that are not isomorphic [@etingofgelaki2001]. With the symmetry the group can be recovered. This is the subject of Chapters 10 and 11.

::: check chk:rphf-indicators
1. What is $\nu$ for a character of dimension 1 of a finite group?
2. Which elements of $S_3$ have the square 1? Compute $\nu$ for the plane $V$.
3. Where does the proof of @cor:rphf-d4-q8 use that $F$ is braided?
:::
