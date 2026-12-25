---
title: Exact sequences and exact functors
---

This section defines exact sequences in an abelian category, and the functors that keep them. A functor can keep exactness on the left, on the right or on both sides. The hom-functors are left exact, and they need not be right exact. A right adjoint is left exact, and a left adjoint is right exact.

## Exact sequences

Let $\mathcal{A}$ be abelian, and let $f \colon A \to B$ and $g \colon B \to C$ satisfy $g f = 0$. By @thm:abc-coimage-image, $f = i e$ with $i \colon \operatorname{im} f \to B$ the image and $e = \bar f q$ epi. Then $g i e = 0$, so $g i = 0$, and $i$ factors through the kernel $j \colon \ker g \to B$ as $i = j w$. The sequence $A \to B \to C$ is exact at $B$ when $w$ is an isomorphism, that is when $i$ is a kernel of $g$. A sequence of several morphisms is exact when it is exact at each inner object. In $\mathsf{Mod}_R$ this says $f(A) = \ker g$, and for vector spaces it is the [[exact-sequence|exact sequence]] of A2 (@def:quo-exact-sequence).

A [[short-exact-sequence|short exact sequence]] is an exact sequence $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$. Exactness at $A$ says that $f$ is mono, exactness at $C$ says that $g$ is epi, and exactness at $B$ then says that $f$ is a kernel of $g$. By condition 3 of @def:abc-abelian, $g$ is also a cokernel of $f$. In the same way, $0 \to A \to B \to C$ is exact exactly when $A \to B$ is a kernel of $B \to C$, and $A \to B \to C \to 0$ is exact exactly when $B \to C$ is a cokernel of $A \to B$. Three instances follow.

1. *Finite abelian groups.* @fig:abc-exact shows $0 \to \mathbb{Z}/4 \to \mathbb{Z}/12 \to \mathbb{Z}/3 \to 0$ and two sequences with the outer groups $\mathbb{Z}/2$. In a short exact sequence of finite groups $|B| = |A| \, |C|$, since $C \cong B / f(A)$.
2. *Vector spaces.* In $\mathsf{Vect}_K$ every short exact sequence splits: $B \cong A \oplus C$ (@prop:quo-split).
3. *Split sequences.* For modules $A$ and $C$, the sequence $0 \to A \xrightarrow{i_1} A \oplus C \xrightarrow{p_2} C \to 0$ is exact. The [[split-exact-sequence|split exact sequences]] of A4 (@def:modh-split) are the sequences isomorphic to it (@thm:modh-split). The sequence $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ does not split, since $\mathbb{Z}/4 \not\cong \mathbb{Z}/2 \oplus \mathbb{Z}/2$.

The package tests exactness of a sequence of maps between finite abelian groups by listing kernels and images.

::: algorithm alg:abc-exact (Exactness of a sequence of finite abelian groups)
1. for each pair $f_k \colon A_k \to A_{k + 1}$, $f_{k + 1} \colon A_{k + 1} \to A_{k + 2}$ of consecutive maps
2. | let $I = \{f_k(x) : x \in A_k\}$ and $N = \{y \in A_{k + 1} : f_{k + 1}(y) = 0\}$
3. | if $I \ne N$, return false
4. return true
:::

::: lean alg:abc-exact
:::

Step 2 applies $f_k$ to the $|A_k|$ elements of $A_k$ and $f_{k + 1}$ to the $|A_{k + 1}|$ elements of $A_{k + 1}$. So the cost is $O(|A_1| + \dots + |A_m|)$ evaluations of the matrices. A short exact sequence also needs $f_1$ mono and $f_m$ epi, which the methods `IsMono` and `IsEpi` test. Here is the loop.

```go file=examples/F6/abelian/abelian.go region=exact
for k := 0; k+1 < len(fs); k++ {
    f, g := fs[k], fs[k+1]
    if !equalSets(f.Image(), g.Kernel()) { // im f = ker g in A_{k+1}
        return false
    }
}
```

## Exact functors

An [[additive-functor|additive functor]] sends zero morphisms to zero morphisms, so it sends a sequence with $g f = 0$ to a sequence with $F(g) F(f) = 0$. It need not keep exactness.

::: definition def:abc-exact-functor (Exact functors)
Let $F \colon \mathcal{A} \to \mathcal{B}$ be an additive functor between abelian categories. Then $F$ is a **left exact functor** if for each short exact sequence $0 \to A \to B \to C \to 0$ of $\mathcal{A}$ the sequence $0 \to F(A) \to F(B) \to F(C)$ is exact. It is a **right exact functor** if $F(A) \to F(B) \to F(C) \to 0$ is exact for each such sequence. It is an **exact functor** if it is left exact and right exact, that is if it sends short exact sequences to short exact sequences.
:::

::: lean def:abc-exact-functor
:::

A left exact functor sends each exact sequence $0 \to A \to B \to C$ to an exact sequence. Indeed $A \to B \to \operatorname{im}(B \to C) \to 0$ is short exact, and $\operatorname{im}(B \to C) \to C$ is mono. A left exact functor keeps monomorphisms, as the case $0 \to A \to B \to B/A \to 0$ shows. So $F(\operatorname{im}) \to F(C)$ is mono, and the kernel of $F(B) \to F(C)$ is $F(A)$. So a functor is left exact exactly when it keeps kernels. Dually, a functor is right exact exactly when it keeps cokernels.

::: theorem thm:abc-hom-left-exact (Hom-functors are left exact)
Let $\mathcal{A}$ be abelian, and let $X$ be an object. If $0 \to A \xrightarrow{f} B \xrightarrow{g} C$ is exact, then
$$ 0 \to \operatorname{Hom}(X, A) \xrightarrow{f_\ast} \operatorname{Hom}(X, B) \xrightarrow{g_\ast} \operatorname{Hom}(X, C) $$
is an exact sequence of abelian groups, where $f_\ast(h) = f h$. If $A \xrightarrow{f} B \xrightarrow{g} C \to 0$ is exact, then $0 \to \operatorname{Hom}(C, X) \xrightarrow{g^\ast} \operatorname{Hom}(B, X) \xrightarrow{f^\ast} \operatorname{Hom}(A, X)$ is exact, where $g^\ast(h) = h g$. So $\operatorname{Hom}(X, -) \colon \mathcal{A} \to \mathsf{Ab}$ and $\operatorname{Hom}(-, X) \colon \mathcal{A}^{\mathrm{op}} \to \mathsf{Ab}$ are left exact.
:::

::: proof
The maps $f_\ast$ and $g_\ast$ are homomorphisms by bilinearity. Since $f$ is mono, $f h = f h'$ gives $h = h'$, so $f_\ast$ is injective. Since $g f = 0$, $g_\ast f_\ast = 0$, so the image of $f_\ast$ lies in the kernel of $g_\ast$. Let $h \colon X \to B$ with $g h = 0$. The morphism $f$ is a kernel of $g$, so $h = f u$ for some $u \colon X \to A$, and $h = f_\ast(u)$. So the kernel of $g_\ast$ lies in the image of $f_\ast$, and the sequence is exact.

The second statement is the first for the abelian category $\mathcal{A}^{\mathrm{op}}$, where $C \to B \to A \to 0$ reverses to $0 \to C \to B \to A$, and $\operatorname{Hom}_{\mathcal{A}^{\mathrm{op}}}(X, -) = \operatorname{Hom}_{\mathcal{A}}(-, X)$. This is the duality principle (@thm:cat-duality).
:::

::: lean thm:abc-hom-left-exact
:::

The proof is the universal property of the kernel, read on elements of $\operatorname{Hom}(X, B)$. It also follows from @thm:lim-hom-preserves, since the kernel is a limit. The functor $\operatorname{Hom}(X, -)$ need not be right exact. @fig:abc-left-exact applies $\operatorname{Hom}(\mathbb{Z}/2, -)$ to a short exact sequence, and @exr:abc-hom-not-right-exact checks the details.

::: figure fig:abc-left-exact {fig=f6-abc-left-exact width=0.9}
The functor $\operatorname{Hom}(\mathbb{Z}/2, -)$ keeps the exactness of $0 \to \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$ at the left end, but not at the right end. Left: the short exact sequence $0 \to \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$, with the maps $2$ and the reduction mod $2$. Right: its image under $\operatorname{Hom}(\mathbb{Z}/2, -)$ is $0 \to 0 \to 0 \to \mathbb{Z}/2 \to 0$, since a map $\mathbb{Z}/2 \to A$ is an element $a$ of $A$ with $2a = 0$. The sequence $0 \to 0 \to 0 \to \mathbb{Z}/2$ is exact, but the map $0 \to \mathbb{Z}/2$ is not onto. The program finds the elements $a$ with $2a = 0$ in $\mathbb{Z}$, among the integers from $-50$ to $50$, and in $\mathbb{Z}/2$, and checks that the image of the last map has $1$ of the $2$ elements.
:::

## Adjoints and exactness

::: proposition prop:abc-adjoint-exact (Adjoints are exact on one side)
Let $F \colon \mathcal{A} \to \mathcal{B}$ and $G \colon \mathcal{B} \to \mathcal{A}$ be additive functors between abelian categories with $F \dashv G$. Then $G$ is left exact and $F$ is right exact.
:::

::: proof
The functor $G$ is a [[right-adjoint|right adjoint]], so it keeps all limits (@thm:adj-preserves-limits). A kernel of $g \colon B \to C$ is an equalizer of $g$ and $0$, and $G(0) = 0$. So $G$ sends a kernel of $g$ to a kernel of $G(g)$. If $0 \to A \to B \to C$ is exact, then $A \to B$ is a kernel of $B \to C$. So $G(A) \to G(B)$ is a kernel of $G(B) \to G(C)$, and $0 \to G(A) \to G(B) \to G(C)$ is exact. The statement for $F$ is dual, and @exr:abc-prove-adjoint writes it out.
:::

::: lean prop:abc-adjoint-exact
:::

Three instances follow.

1. *Tensor and Hom.* On $\mathsf{Ab}$, $- \otimes B \dashv \operatorname{Hom}(B, -)$ (@exr:adj-kan). So $- \otimes B$ is right exact, and $\operatorname{Hom}(B, -)$ is left exact, as @thm:abc-hom-left-exact also shows. Applied to $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$, the functor $- \otimes \mathbb{Z}/2$ gives $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$. This is exact, but the first map is not injective, so $- \otimes \mathbb{Z}/2$ is not left exact.
2. *Reduction mod $2$.* The functor $A \mapsto A/2A$ from $\mathsf{Ab}$ to $\mathsf{Vect}_{\mathbb{F}_2}$ is left adjoint to the inclusion, since each homomorphism from $A$ to a group $V$ with $2V = 0$ vanishes on $2A$. So it is right exact. It is isomorphic to $- \otimes \mathbb{Z}/2$, and the first instance shows that it is not left exact.
3. *Forgetting scalars.* The forgetful functor $U \colon \mathsf{Mod}_R \to \mathsf{Ab}$ has the left adjoint $A \mapsto R \otimes A$ and the right adjoint $A \mapsto \operatorname{Hom}(R, A)$. So $U$ is both left and right exact, and it is exact. This matches the direct check: kernels and images of modules are those of their groups.

An equivalence of abelian categories is exact, since it is a left and a right adjoint. The functor $\mathsf{Ab} \to \mathsf{Mod}_{\mathbb{Z}}$ of @prop:eqv-ab-zmod is an instance. The link section at the end of @sec:abc-embedding names the modules $P$ for which $\operatorname{Hom}(P, -)$ is exact.

::: check chk:abc-exact
1. Is $0 \to \mathbb{Z}/3 \xrightarrow{4} \mathbb{Z}/12 \xrightarrow{1} \mathbb{Z}/4 \to 0$ exact? Here $4$ means $x \mapsto 4x$ and $1$ is the reduction mod $4$.
2. Apply $\operatorname{Hom}(\mathbb{Z}/3, -)$ to the sequence of question 1. Is the result exact on the right?
3. Is the functor $A \mapsto A \oplus A$ on $\mathsf{Ab}$ exact?
:::
