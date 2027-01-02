---
title: Cyclic groups
---

For a cyclic group the complete resolution can be chosen with $\mathbb{Z}[G]$ in every degree. So the Tate groups repeat with period $2$, and the long exact sequence folds into a hexagon with six groups.

In this section $G$ is cyclic of order $n$, with a fixed generator $\sigma$, and $N = N_G = 1 + \sigma + \dots + \sigma^{n-1}$. Since $G$ is abelian, multiplication by an element of $\mathbb{Z}[G]$ is $G$-linear. Each element $\sigma^i - 1$ equals $(\sigma - 1)(1 + \sigma + \dots + \sigma^{i-1})$, so $I_G = (\sigma - 1)\mathbb{Z}[G]$ and
$$ I_GM = (\sigma - 1)M \quad \text{for every } G\text{-module } M . $$ {#eq:tcoh-cyclic-ig}

::: theorem thm:tcoh-periodic (Periodicity for cyclic groups) {lean="none: Mathlib computes the ordinary groups of a finite cyclic group in Rep.FiniteCyclicGroup.groupCohomologyIsoEven and groupCohomologyIsoOdd, but not the Tate groups in all degrees"}
Let $M$ be a $G$-module.

1. For every $q \in \mathbb{Z}$,
$$ \begin{aligned} \widehat{H}^{q}(G, M) &\cong M^G/NM && (q \text{ even}) , \\ \widehat{H}^{q}(G, M) &\cong \ker(N)/(\sigma - 1)M && (q \text{ odd}) . \end{aligned} $$ {#eq:tcoh-periodic}
In the degrees $0$ and $-1$ these are the identifications of @prop:tcoh-agree.
2. There are isomorphisms $\widehat{H}^q(G, M) \cong \widehat{H}^{q+2}(G, M)$ for all $q$, natural in $M$ and commuting with the connecting maps.
3. An exact sequence $0 \to A \to B \to C \to 0$ of $G$-modules gives an exact hexagon
$$ \begin{aligned} & \widehat{H}^0(G, A) \to \widehat{H}^0(G, B) \to \widehat{H}^0(G, C) \xrightarrow{\ \delta\ } \widehat{H}^1(G, A) \\ & \qquad \to \widehat{H}^1(G, B) \to \widehat{H}^1(G, C) \xrightarrow{\ \delta\ } \widehat{H}^0(G, A) . \end{aligned} $$ {#eq:tcoh-hexagon}
:::

::: proof
*A periodic complete resolution.* Let $X^{\mathrm{per}}$ be the complex with $X_q = \mathbb{Z}[G]$ for all $q$ and $\partial_q$ equal to multiplication by $\sigma - 1$ for odd $q$ and by $N$ for even $q$. Take $\varepsilon\colon \mathbb{Z}[G] \to \mathbb{Z}$ the augmentation and $\eta(1) = N$. Then $\eta\varepsilon(x) = \varepsilon(x)N = Nx$, since $gN = N$ for all $g$. So $\partial_0 = \eta\varepsilon$. The proof of @thm:grco-cyclic shows that the kernel of $\sigma - 1$ is the image of $N$, and the kernel of $N$ is the image of $\sigma - 1$. So $X^{\mathrm{per}}$ is exact, and it is a complete resolution of $G$. By @prop:tcoh-independent we may compute the Tate groups with it.

*Part 1.* The map $f \mapsto f(1)$ is an isomorphism $\operatorname{Hom}_G(\mathbb{Z}[G], M) \cong M$, and $f \mapsto f\partial_{q+1}$ becomes $m \mapsto (\sigma - 1)m$ for even $q$ and $m \mapsto Nm$ for odd $q$. So $\operatorname{Hom}_G(X^{\mathrm{per}}, M)$ is the complex
$$ \cdots \xrightarrow{\ N\ } M \xrightarrow{\ \sigma - 1\ } M \xrightarrow{\ N\ } M \xrightarrow{\ \sigma - 1\ } M \xrightarrow{\ N\ } \cdots , $$
where $\sigma - 1$ starts in the even degrees. In an even degree the cohomology is $\ker(\sigma - 1)/NM = M^G/NM$, and in an odd degree it is $\ker(N)/(\sigma - 1)M$.

We compare with the standard complete resolution $X(P)$ for the bar resolution $P$, where $P_0 = \mathbb{Z}[G]$ with the basis $[\,]$ and $\varepsilon([\,]) = 1$. Under $\mathbb{Z}[G]^* \cong \mathbb{Z}[G]$ of @eq:tcoh-dual-basis the element $\varepsilon = \sum_g e_g^*$ becomes $N$. So the joints $P_0 \to \mathbb{Z} \to P_0^*$ and $X_0 \to \mathbb{Z} \to X_{-1}$ agree, and we may take $\Phi_0$ and $\Phi_{-1}$ to be the identity in the proof of @prop:tcoh-independent. The step of the proof of @thm:resl-comparison (@fig:resl-lift) extends $\Phi_0$ to the left half, and its dual extends $\Phi_{-1}$ to the right half. In degree $0$, the cocycle $m \in M^G$ of $X^{\mathrm{per}}$ is the map $x \mapsto xm = \varepsilon(x)m$, which is $j(m)$. In degree $-1$, the cocycle $m \in \ker N$ is the map $f$ with $f(e_1^*) = m$, which is $\Psi(1 \otimes m)$ by @lem:tcoh-dual-tensor, and $(\varepsilon \otimes 1)(1 \otimes m) = m$. With @eq:tcoh-cyclic-ig this gives the last claim of part 1.

*Part 2.* The complex $\operatorname{Hom}_G(X^{\mathrm{per}}, M)$ does not change when all degrees are moved by $2$. This shift is an isomorphism of complexes. It is natural in $M$, so for a short exact sequence it is an isomorphism of short exact sequences of complexes. So @prop:lexh-natural shows that it commutes with the connecting maps.

*Part 3.* Take the part of @thm:tcoh-long-exact from $\widehat{H}^0(G, A)$ to $\widehat{H}^2(G, A)$, and replace $\widehat{H}^2(G, A)$ by $\widehat{H}^0(G, A)$ with part 2.
:::

For $q \geq 1$, part 1 is @thm:grco-cyclic. @fig:tcoh-hexagon shows the hexagon for the sequence $0 \to \mathbb{Z} \to \mathbb{Z}[G] \to \mathbb{Z}^- \to 0$ of Section 1, for $G$ of order $2$.

::: figure fig:tcoh-hexagon {fig=t6-tcoh-hexagon width=0.75}
The exact hexagon @eq:tcoh-hexagon for $A = \mathbb{Z}$, $B = \mathbb{Z}[G]$ and $C = \mathbb{Z}^-$, with $G$ of order $2$. Under each group is its order. The middle module is induced, so its two groups are $0$, and both connecting maps $\delta$ are isomorphisms. The map $\widehat{H}^1(G, C) \to \widehat{H}^0(G, A)$ is between groups of order $2$, and the map $\widehat{H}^0(G, C) \to \widehat{H}^1(G, A)$ is between zero groups.
:::

::: example ex:tcoh-cx-all (The multiplicative group of the complex numbers)
Let $G = \{1, c\}$ be the Galois group of $\mathbb{C}/\mathbb{R}$, with complex conjugation $c$. By @ex:tcoh-low-examples, $\widehat{H}^0(G, \mathbb{C}^\times) = \mathbb{R}^\times/\mathbb{R}_{>0}$ has order $2$. In degree $1$ the kernel of $N(z) = z\bar z$ is the unit circle. Each $w$ with $\lvert w \rvert = 1$ has the form $w = \bar z/z$: take $z$ with $z^2 = w^{-1}$, so $\bar z = z^{-1}$ and $\bar z/z = z^{-2} = w$. So $\widehat{H}^1(G, \mathbb{C}^\times) = 0$, as @thm:grco-hilbert-90 also says. By part 2, $\widehat{H}^q(G, \mathbb{C}^\times)$ has order $2$ for even $q$ and is $0$ for odd $q$. For the additive group, $\widehat{H}^q(G, \mathbb{C}) = 0$ for all $q$ by @cor:tcoh-additive.
:::

::: pitfall pit:tcoh-periodic-cyclic (Periodicity needs a cyclic group)
Part 2 fails for other groups. For $G = (\mathbb{Z}/2)^2$ the program of Section 9 gives $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/4$ and $\widehat{H}^2(G, \mathbb{Z}) \cong (\mathbb{Z}/2)^2$. Also, the isomorphism of part 2 comes from the complex $X^{\mathrm{per}}$, which depends on $\sigma$. Chapter 2 shows that it is the cup product with a generator of $\widehat{H}^2(G, \mathbb{Z})$.
:::

::: check chk:tcoh-cyclic
1. Let $G$ be cyclic of order $n$, acting on $\mathbb{Z}/n$ with the trivial action. Find $\widehat{H}^q(G, \mathbb{Z}/n)$ for all $q$.
2. Let $G$ be cyclic of order $4$ and $M = \mathbb{Z}[G]/\mathbb{Z}[G]N = J_G$. Use the hexagon for $0 \to \mathbb{Z} \to \mathbb{Z}[G] \to J_G \to 0$ to find the orders of $\widehat{H}^0(G, J_G)$ and $\widehat{H}^1(G, J_G)$.
3. Let $G$ have order $2$ and act on $\mathbb{Z}^2$ by swapping the coordinates. Find $\widehat{H}^0$ and $\widehat{H}^1$ from @eq:tcoh-periodic.
:::
