---
title: What the adjunction gives
---

## Exactness tested by Hom

Chapter 5 proved that tensoring is right exact and keeps direct sums, by working with generators and relations. This section proves both again from @thm:hadj-adjunction. The proof uses only the adjunction, @thm:hadj-left-exact and @prop:hadj-sums-products, so it works for every construction with the same property. The first step tests exactness and isomorphisms with maps into all modules.

::: proposition prop:hadj-left-adjoint (What the adjunction gives)
Let $R$ and $S$ be rings and $M$ an $(S, R)$-bimodule.

1. A sequence $A \xrightarrow{f} B \xrightarrow{g} C \to 0$ of left $S$-modules is exact if, for every left $S$-module $P$, the sequence $0 \to \operatorname{Hom}(C, P) \xrightarrow{g^*} \operatorname{Hom}(B, P) \xrightarrow{f^*} \operatorname{Hom}(A, P)$ is exact.
2. A homomorphism $u: X \to Y$ of left $S$-modules is an isomorphism if $u^*: \operatorname{Hom}(Y, P) \to \operatorname{Hom}(X, P)$ is one to one and onto for every left $S$-module $P$.
3. For each exact sequence $N' \to N \to N'' \to 0$ of left $R$-modules, the sequence $M \otimes_R N' \to M \otimes_R N \to M \otimes_R N'' \to 0$ is exact.
4. For each family $(N_i)_{i \in I}$ of left $R$-modules, the map $u: \bigoplus_i (M \otimes_R N_i) \to M \otimes_R \bigoplus_i N_i$ with components $1 \otimes \iota_i$ is an isomorphism.
:::

::: proof
1. Take $P = C/g(B)$ and the quotient map $\pi: C \to P$. Then $g^*(\pi) = \pi g = 0$, so $\pi = 0$ and $g$ is onto. Take $P = C$. Then $gf = f^*(g^*(1_C)) = 0$. Take $P = B/f(A)$ and the quotient map $\pi: B \to P$. Then $f^*(\pi) = \pi f = 0$, so $\pi = g^*(h) = hg$ for some $h: C \to P$. If $g(b) = 0$, then $\pi(b) = h(g(b)) = 0$, so $b \in f(A)$.

2. Take $P = X$. There is $v: Y \to X$ with $u^*(v) = vu = 1_X$. Then $u^*(uv) = uvu = u = u^*(1_Y)$. Since $u^*$ is one to one for $P = Y$, $uv = 1_Y$.

3. Let the maps be $a: N' \to N$ and $b: N \to N''$, let $P$ be a left $S$-module and put $H = \operatorname{Hom}_S(M, P)$. By @thm:hadj-left-exact, the sequence $0 \to \operatorname{Hom}_R(N'', H) \to \operatorname{Hom}_R(N, H) \to \operatorname{Hom}_R(N', H)$ is exact. The isomorphisms $\Phi$ of @thm:hadj-adjunction map the sequence
$$ 0 \to \operatorname{Hom}_S(M \otimes N'', P) \xrightarrow{(1 \otimes b)^*} \operatorname{Hom}_S(M \otimes N, P) \xrightarrow{(1 \otimes a)^*} \operatorname{Hom}_S(M \otimes N', P) $$
onto it, and by part 3 of that theorem, with $v = 1_P$, they turn $(1 \otimes b)^*$ into $b^*$ and $(1 \otimes a)^*$ into $a^*$. So this sequence is exact too, for every $P$. Part 1 gives the claim.

4. Let $P$ be a left $S$-module and $H = \operatorname{Hom}_S(M, P)$. There are bijections
$$ \begin{aligned} \operatorname{Hom}_S\bigl(M \otimes \textstyle\bigoplus_i N_i, P\bigr) &\cong \operatorname{Hom}_R\bigl(\textstyle\bigoplus_i N_i, H\bigr) \cong \textstyle\prod_i \operatorname{Hom}_R(N_i, H) \\ &\cong \textstyle\prod_i \operatorname{Hom}_S(M \otimes N_i, P) \cong \operatorname{Hom}_S\bigl(\textstyle\bigoplus_i (M \otimes N_i), P\bigr) , \end{aligned} $$
by @thm:hadj-adjunction and @prop:hadj-sums-products. Follow $f$ through them. By part 3 of @thm:hadj-adjunction, it goes to $(\Phi(f)\iota_i)_i = (\Phi(f(1 \otimes \iota_i)))_i$, then to $(f(1 \otimes \iota_i))_i$, and last to $fu$. So the composite is $u^*$, and part 2 gives the claim.
:::

::: lean prop:hadj-left-adjoint
:::

Parts 3 and 4 are the second half of @thm:tnsm-right-exact and of @prop:tnsm-direct-sums. The first halves follow in the same way from the adjunction for right modules (@exr:hadj-right-adjunction). The proof never used the construction of $M \otimes_R N$. So the same results hold for extension of scalars and for induced modules: $S \otimes_R -$ and $\operatorname{Ind}_H^G$ keep cokernels and direct sums.

## The other side

The adjunction does not give more. Tensoring need not keep one to one maps: $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ becomes $0$ after tensoring with $\mathbb{Z}/2$ (@sec:tnsm-right-exact). On the other side of the adjunction, $\operatorname{Hom}_S(M, -)$ keeps kernels (@thm:hadj-left-exact) and products (@prop:hadj-sums-products), but not cokernels, and not infinite direct sums (@sec:hadj-hom).

::: check chk:hadj-functors
1. Let $\varphi: R \to S$ be a ring homomorphism. Show that $S \otimes_R \bigl(\bigoplus_i N_i\bigr) \cong \bigoplus_i (S \otimes_R N_i)$.
2. In part 2 of @prop:hadj-left-adjoint, why is it enough to use $P = X$ and $P = Y$?
3. Use part 3 of @prop:hadj-left-adjoint, with $R = S = \mathbb{Z}$ and $M = \mathbb{Z}/4$, to find $\mathbb{Z}/4 \otimes \mathbb{Z}/6$ from the exact sequence $\mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/6 \to 0$.
:::
