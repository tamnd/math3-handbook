---
title: Summary
---

- Hyperderived functors extend $R^nF$ to complexes that are bounded below (@def:grss-hyperderived). A Cartan-Eilenberg resolution resolves a complex together with its coboundaries, cocycles and cohomology (@thm:grss-cartan-eilenberg).
- Two spectral sequences converge to $R^{p+q}F(C)$. One begins with $H^p(R^qF(C))$, and the other one with $(R^pF)(H^q(C))$ (@thm:grss-hyperderived).
- If $F$ sends injective objects to $G$-acyclic objects, then $(R^pG)(R^qF(A)) \Rightarrow R^{p+q}(GF)(A)$ (@thm:grss-grothendieck). This holds if $F$ has an exact left adjoint.
- In the low corner $d_2$ is the composite of two connecting morphisms (@prop:grss-edges).
- For a normal subgroup $N$ with the quotient $Q$ we have $H^p(Q, H^q(N, A)) \Rightarrow H^{p+q}(G, A)$ (@thm:grss-lhs). The edges are inflation and restriction (@cor:grss-inflation-restriction), and $Q$ acts by @eq:grss-action.
- For coprime orders only the two edges remain (@prop:grss-coprime). For an extension with the class $c$ and an abelian kernel the transgression is $\varphi \mapsto -\varphi_\ast c$ (@prop:grss-transgression).
- Hopf's formula is $H_2(G, \mathbb{Z}) \cong (R \cap [F, F])/[F, R]$ (@thm:grss-hopf). For $C_m \times C_n$ this group is $\mathbb{Z}/\gcd(m, n)$ (@ex:grss-hopf-product).
- For a continuous map $f\colon X \to Y$ we have $H^p(Y, R^qf_\ast\mathcal{F}) \Rightarrow H^{p+q}(X, \mathcal{F})$ (@thm:grss-leray).
- For an open cover we have $\check{H}^p(\mathcal{U}, \mathcal{H}^q(\mathcal{F})) \Rightarrow H^{p+q}(X, \mathcal{F})$ (@thm:grss-cech). If the intersections have no cohomology in positive degrees, the Čech complex computes $H^p(X, \mathcal{F})$ (@cor:grss-leray-cover). In degree $1$ the limit over all covers is always right (@prop:grss-cech-h1).
- In a tower of Galois extensions the transgression decides which Brauer classes over $L$ come from $k$ (@prop:grss-brauer).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{inf}$ | the inflation from a quotient group to the group | @sec:grss-normal-subgroup |
| $[F, R]$ | the subgroup that the commutators of the elements of $F$ and of $R$ generate | @sec:grss-hopf |
| $U_{i_0 \dots i_p}$ | the intersection of $p + 1$ sets of an open cover | @sec:grss-leray |
| $\check{C}^p(\mathcal{U}, \mathcal{G})$ | the Čech cochains of degree $p$ of an open cover with values in a presheaf | @sec:grss-leray |
| $\check{H}^p(\mathcal{U}, \mathcal{G})$ | the Čech cohomology of degree $p$ of an open cover with values in a presheaf | @sec:grss-leray |
| $\mathcal{H}^q(\mathcal{F})$ | the presheaf of the groups $H^q(V, \mathcal{F})$ of a sheaf $\mathcal{F}$ | @sec:grss-leray |
