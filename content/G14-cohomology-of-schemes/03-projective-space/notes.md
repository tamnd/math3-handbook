---
title: Notes
---

## History

Serre computed the groups $H^q(\mathbb{P}^r, \mathcal{O}(n))$ in 1955 over an algebraically closed field [@serre1955]. Proposition 8 in No. 62 gives the basis of cocycles $1/(t_0^{\beta_0} \cdots t_r^{\beta_r})$ for $q = r$, by the splitting of the Čech complex into monomials that we used in @thm:cpsp-cohomology. His paper also treats complete intersections (No. 78), and shows that the Euler characteristic of $\mathcal{F}(n)$ is a polynomial in $n$ (No. 80).

Grothendieck proved in 1957 that every holomorphic vector bundle on the Riemann sphere is a direct sum of line bundles, and that the summands are unique up to order [@grothendieck1957a, Théorème 2.1]. He remarks that the proof also works over any algebraically closed field. A proof with matrices over polynomial rings is due to Hazewinkel and Martin [@hazewinkelmartin1982].

@thm:cpsp-bott has its name from a paper of Bott on homogeneous vector bundles [@bott1957]. The standard book on vector bundles over $\mathbb{P}^n_{\mathbb{C}}$ is by Okonek, Schneider and Spindler [@okonekschneiderspindler1980]. @thm:cpsp-horrocks has its name from a paper of Horrocks on bundles on the punctured spectrum of a local ring [@horrocks1964].

## Where it goes

Chapter 4 covers each coherent sheaf on $\mathbb{P}^n_A$ by a sum of sheaves $\mathcal{O}(-m)$. So @thm:cpsp-cohomology leads to finite modules and to the vanishing of $H^i(\mathcal{F}(m))$ for large $m$. Chapter 5 extends @cor:cpsp-duality to all coherent sheaves. Chapter 8 explains the jump in @exr:cpsp-family, and Chapter 10 uses the numbers $h^q(\Omega^p)$.

Mathlib [@mathlib2026] has the scheme `AlgebraicGeometry.Proj` of a graded algebra and proves that it is proper over the spectrum of the part of degree $0$, if the algebra is of finite type over this part. In the version of November 2026 we did not find the twisting sheaves on it, their cohomology, the Euler sequence or @thm:cpsp-splitting.

## Other books

Hartshorne computes the groups in Section III.5 over a Noetherian ring [@hartshorne1977]. The Stacks project does it over every ring in Section 30.8 [@stacksproject2026]. Vakil also sorts the monomials by the places with a negative exponent [@vakil2025].
