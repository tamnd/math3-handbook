---
title: Left exactness
---

## One example in two ways

Apply $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/2, -)$ to the exact sequence $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{\pi} \mathbb{Z}/2 \to 0$ of @ex:exsq-two. By @prop:hadj-cyclic-hom, $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0$ and $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$. The new sequence is
$$ 0 \to 0 \to 0 \to \mathbb{Z}/2 \to 0 , $$
which is exact except at $\mathbb{Z}/2$: the identity of $\mathbb{Z}/2$ does not factor through $\pi$.

Now apply $\operatorname{Hom}_{\mathbb{Z}}(-, \mathbb{Z})$. The arrows turn around, and $\operatorname{Hom}(\mathbb{Z}, \mathbb{Z}) \cong \mathbb{Z}$ by $h \mapsto h(1)$. The map $2^*$ sends $h$ to $h \circ 2 = 2h$, so the new sequence is
$$ 0 \to \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to 0 , $$
which is exact except at the last $\mathbb{Z}$. @fig:hadj-left-exact shows both results. In each case exactness survives at the first two places and fails at the third.

::: figure fig:hadj-left-exact {fig=a6-hadj-left-exact width=0.95}
The sequence $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ after two operations. Top: after $\operatorname{Hom}(\mathbb{Z}/2, -)$, the groups are $0$, $0$ and $\mathbb{Z}/2$, and the last map into $\mathbb{Z}/2$ is not onto. Bottom: after $\operatorname{Hom}(-, \mathbb{Z})$, the arrows reverse, the groups are $0$, $\mathbb{Z}$ and $\mathbb{Z}$, and multiplication by $2$ misses the odd numbers. The places where exactness fails are marked.
:::

::: theorem thm:hadj-left-exact (Hom is left exact)
Let $M$ and $N$ be left $R$-modules.

1. If $0 \to A \xrightarrow{f} B \xrightarrow{g} C$ is exact, then $0 \to \operatorname{Hom}_R(M, A) \xrightarrow{f_*} \operatorname{Hom}_R(M, B) \xrightarrow{g_*} \operatorname{Hom}_R(M, C)$ is exact.
2. If $A \xrightarrow{f} B \xrightarrow{g} C \to 0$ is exact, then $0 \to \operatorname{Hom}_R(C, N) \xrightarrow{g^*} \operatorname{Hom}_R(B, N) \xrightarrow{f^*} \operatorname{Hom}_R(A, N)$ is exact.
:::

::: proof
1. If $fh = 0$, then $h = 0$, since $f$ is one to one. Next, $g_* f_* = (gf)_* = 0$. Let $h: M \to B$ with $gh = 0$. Then $h(M) \subseteq \ker g = f(A)$. Since $f$ is a bijection from $A$ onto $f(A)$, $h' = f^{-1}h$ is an $R$-linear map $M \to A$ with $fh' = h$.

2. If $hg = 0$, then $h = 0$, since $g$ is onto. Next, $f^* g^* = (gf)^* = 0$. Let $h: B \to N$ with $hf = 0$. Then $h$ is $0$ on $f(A) = \ker g$. By @thm:modh-isomorphism-theorems, $g$ induces an isomorphism $\bar g: B/\ker g \to C$, and $h$ induces $\bar h: B/\ker g \to N$. So $h = h'g$ with $h' = \bar h \bar g^{-1}$.
:::

::: lean thm:hadj-left-exact
:::

In words, $\operatorname{Hom}(M, -)$ keeps kernels, and $\operatorname{Hom}(-, N)$ turns cokernels into kernels. The example shows that $\operatorname{Hom}(M, -)$ need not keep onto maps, and that $\operatorname{Hom}(-, N)$ need not turn one to one maps into onto maps.

## Projective modules

The definition of a projective module (@def:proj-projective) says that $p_*: \operatorname{Hom}(P, B) \to \operatorname{Hom}(P, C)$ is onto for each onto map $p: B \to C$. With @thm:hadj-left-exact this is a statement about exact sequences.

::: theorem thm:hadj-projective (Projectivity by Hom)
For a left $R$-module $P$ the following are equivalent.

1. $P$ is projective.
2. For each onto homomorphism $p: B \to C$, the map $p_*: \operatorname{Hom}_R(P, B) \to \operatorname{Hom}_R(P, C)$ is onto.
3. For each short exact sequence $0 \to A \to B \to C \to 0$, the sequence $0 \to \operatorname{Hom}_R(P, A) \to \operatorname{Hom}_R(P, B) \to \operatorname{Hom}_R(P, C) \to 0$ is exact.
:::

::: proof
For $f \in \operatorname{Hom}(P, C)$, a map $g$ with $pg = f$ is an element of $\operatorname{Hom}(P, B)$ with $p_*(g) = f$. So 2 is @def:proj-projective. By @thm:hadj-left-exact, 2 gives 3. Conversely, for an onto map $p: B \to C$ the sequence $0 \to \ker p \to B \to C \to 0$ is exact, and 3 makes $p_*$ onto.
:::

::: lean thm:hadj-projective
:::

In @thm:hadj-projective, item 2 is the lifting property of @def:proj-projective, and item 3 is new. So with the four forms of @thm:proj-equivalent there are now five forms of projectivity. The example above shows again that $\mathbb{Z}/2$ is not projective over $\mathbb{Z}$. Over $\mathbb{Z}/6$, $\mathbb{Z}/2$ is projective (@prop:proj-crt-summands). For the onto map $\mathbb{Z}/6 \to \mathbb{Z}/2$, @prop:hadj-cyclic-hom gives $\operatorname{Hom}_{\mathbb{Z}/6}(\mathbb{Z}/2, \mathbb{Z}/6) \cong \{0, 3\}$ and $\operatorname{Hom}_{\mathbb{Z}/6}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$, and the map sends $3$ to $1$, so it is onto. Chapter 7 studies the modules $N$ for which $\operatorname{Hom}(-, N)$ keeps exact sequences exact, the injective modules.

::: check chk:hadj-left-exact
1. Apply $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/3, -)$ to $0 \to \mathbb{Z} \xrightarrow{3} \mathbb{Z} \to \mathbb{Z}/3 \to 0$. Where does exactness fail?
2. Apply $\operatorname{Hom}_{\mathbb{Z}}(-, \mathbb{Q})$ to $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$. Is the result exact?
3. Let $p: \mathbb{Z} \to \mathbb{Z}/4$ be the reduction. Show that $p_*: \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) \to \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/4)$ is not onto.
:::
