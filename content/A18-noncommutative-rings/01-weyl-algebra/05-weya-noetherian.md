---
title: Chain conditions
---

A commutative polynomial ring is Noetherian by the Hilbert basis theorem. The Weyl algebra inherits this property through its associated graded ring. The transfer works for every filtered ring, so we prove it in that form. We then see that the descending chain condition fails, in every characteristic.

## Left and right

A ring $R$ is left Noetherian when every ascending chain of left ideals stops, and by @thm:noeth-equivalent this holds if and only if every left ideal is finitely generated. Right Noetherian is the same with right ideals. In this volume a [[noetherian-ring|Noetherian ring]] with no side named is left and right Noetherian. The same rule holds for Artinian rings, with descending chains (@def:flen-left-artinian).

For a left ideal $L$ of a filtered ring $R$ we form its graded version. For each $m$ let $\operatorname{gr}_m L = (L \cap F_m R + F_{m-1} R) / F_{m-1} R$, a subgroup of $\operatorname{gr}_m R$, and let $\operatorname{gr} L$ be the sum of these subgroups. In other words, $\operatorname{gr} L$ consists of $0$ and sums of symbols of nonzero elements of $L$.

The set $\operatorname{gr} L$ is a left ideal of $\operatorname{gr} R$. It is a sum of subgroups, so it is closed under addition. Let $r \in F_i R$ and $u \in L \cap F_m R$. By @eq:weya-graded-product, $(r + F_{i-1} R)(u + F_{m-1} R) = ru + F_{i+m-1} R$, and $ru \in L \cap F_{i+m} R$. So the product of a homogeneous element of $\operatorname{gr} R$ with one of $\operatorname{gr} L$ lies in $\operatorname{gr} L$, and by distributivity every product does.

## The filtered criterion

::: theorem thm:weya-noetherian (Noetherian through the associated graded ring) {lean="none: Mathlib has IsNoetherianRing, the left Noetherian property, but no filtered ring with its associated graded ring"}
Let $R$ be a filtered ring with $F_{-1} R = 0$. If $\operatorname{gr} R$ is left Noetherian, then $R$ is left Noetherian. As a consequence, for every field $k$ and every $n \geq 1$, the Weyl algebra $A_n(k)$ is a Noetherian ring.
:::

::: proof
First we show: if $L \subseteq L'$ are left ideals of $R$ with $\operatorname{gr} L = \operatorname{gr} L'$, then $L = L'$. Suppose not. Each nonzero element of $R$ has a degree, the least $d \geq 0$ with the element in $F_d R$; it exists because $F_{-1} R = 0$ and the $F_m R$ cover $R$. Choose $u \in L' \setminus L$ of least degree $d$. Its symbol lies in $\operatorname{gr}_d L' = \operatorname{gr}_d L$. So there is $v \in L \cap F_d R$ with $u - v \in F_{d-1} R$. Now $u - v \in L'$, and $u - v \notin L$, because $v \in L$ and $u \notin L$. In particular $u - v \neq 0$, so it has a degree, and that degree is less than $d$. This contradicts the choice of $u$.

Now let $L_1 \subseteq L_2 \subseteq \cdots$ be a chain of left ideals of $R$. Then $\operatorname{gr} L_1 \subseteq \operatorname{gr} L_2 \subseteq \cdots$ is a chain of left ideals of $\operatorname{gr} R$. It stops, so there is $N$ with $\operatorname{gr} L_j = \operatorname{gr} L_N$ for all $j \geq N$. By the first step, $L_j = L_N$ for all $j \geq N$. So $R$ is left Noetherian.

For the Weyl algebra, give $A_n(k)$ the order filtration, for which $F_{-1} A_n = 0$. By @prop:weya-graded, $\operatorname{gr} A_n(k)$ is a polynomial ring over $k$ in $2n$ variables. It is Noetherian by the Hilbert basis theorem (@cor:noeth-polynomials). So $A_n(k)$ is left Noetherian.

For the right side we use the [[opposite-ring|opposite ring]] $A_n^{\mathrm{op}}$ of @def:lmod-opposite-ring, with the product $P * Q = QP$. In $A_n^{\mathrm{op}}$ the elements $x_i$ commute, the elements $-\partial_i$ commute, and

$$
(-\partial_i) * x_j - x_j * (-\partial_i) = -x_j \partial_i + \partial_i x_j = \delta_{ij} .
$$

So the property of @def:weya-weyl-algebra gives a homomorphism $\tau \colon A_n \to A_n^{\mathrm{op}}$ with $\tau(x_i) = x_i$ and $\tau(\partial_i) = -\partial_i$. As a map of sets $A_n \to A_n$, it is additive and $\tau(PQ) = \tau(Q) \tau(P)$. The map $\tau \circ \tau$ is then a homomorphism $A_n \to A_n$ that fixes every generator, so it is the identity by uniqueness. Thus $\tau$ is bijective. If $J$ is a right ideal, then $\tau(J)$ is a left ideal, because $\tau(ja) = \tau(a) \tau(j)$. The map $J \mapsto \tau(J)$ keeps inclusions in both directions. So an ascending chain of right ideals goes to a chain of left ideals, which stops, and the chain of right ideals stops too.
:::

The map $\tau$ is an anti-automorphism of $A_n(k)$: a bijection that reverses products. It sends $x\partial$ to $(-\partial) x = -x \partial - 1$. Such a map exists for every field, so in this chapter each statement about left ideals of $A_n(k)$ has a mirror statement about right ideals.

## No descending chain condition

::: proposition prop:weya-not-artinian (The Weyl algebra is not Artinian) {lean="none: Mathlib has IsArtinianRing but no Weyl algebra"}
Let $k$ be any field and $n \geq 1$. Then $A_n x_1 \supsetneq A_n x_1^2 \supsetneq A_n x_1^3 \supsetneq \cdots$. So $A_n(k)$ is not left Artinian, and with $\tau$ it is not right Artinian.
:::

::: proof
Since $x_1^{m+1} = x_1 \cdot x_1^m$, we have $A_n x_1^{m+1} \subseteq A_n x_1^m$. Suppose that $x_1^m \in A_n x_1^{m+1}$, say $x_1^m = P x_1^{m+1}$. Then $(1 - P x_1) x_1^m = 0$. By @thm:weya-simple the ring is a domain and $x_1^m \neq 0$, so $P x_1 = 1$. Now use the Bernstein filtration. Its associated graded ring is a domain, so by @lem:weya-symbol-product the degree of $P x_1$ is the degree of $P$ plus $1$, which is at least $1$. But $1$ has degree $0$. This contradiction shows that each inclusion is strict. For right ideals, $\tau$ sends the left ideal $A_n x_1^m$ to the right ideal $x_1^m A_n$, so the chain $x_1 A_n \supsetneq x_1^2 A_n \supsetneq \cdots$ is strict too.
:::

The graded versions of this chain are easy to see. For the order filtration, the symbol of $P x^m$ in $A_1(k)$ is $\sigma(P) x^m$ by @lem:weya-symbol-product. So $\operatorname{gr}(A_1 x^m)$ is the ideal $x^m k[x, \xi]$, the set of combinations of monomials $x^a \xi^b$ with $a \geq m$. @fig:weya-noetherian shows these nested ideals.

::: figure fig:weya-noetherian {fig=a18-weya-noetherian width=0.7}
The left ideals $A_1 x \supsetneq A_1 x^2 \supsetneq A_1 x^3$ of $A_1(k)$, seen through their symbols. On the grid of monomials $x^a \xi^b$, the graded ideal $\operatorname{gr}(A_1 x^m)$ is the region $a \geq m$. The regions shrink without end, so no descending chain condition holds.
:::

::: remark rem:weya-not-wedderburn (A simple ring that is not a matrix ring)
By the theorem of Wedderburn and Artin in A6, a simple left Artinian ring is a ring of matrices over a division ring. When $k$ has characteristic $0$, the ring $A_n(k)$ is simple and Noetherian, but by @prop:weya-not-artinian it is not Artinian. It is also not a ring of matrices of size $s \geq 2$ over any ring, because such a ring has zero divisors and $A_n(k)$ is a domain. A matrix ring of size $1$ over a division ring is a division ring, and $x_1$ has no inverse in $A_n(k)$, as the proof above shows. So the Wedderburn picture does not extend to Noetherian rings. Chapter 4 gives a replacement: a theorem of Goldie that embeds such rings in Artinian rings of fractions.
:::

::: check chk:weya-noetherian
1. Let $L = A_1 \partial$ in $A_1(k)$, with the order filtration. What is $\operatorname{gr} L$?
2. Compute $\tau(x^2 \partial)$ and write it in normal order.
3. Where does the proof of @thm:weya-noetherian use $F_{-1} R = 0$?
4. Give a strictly descending chain of right ideals of $A_1(k)$ that starts at $\partial A_1$.
:::
