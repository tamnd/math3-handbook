---
title: Summary
---

- Three lines in the plane come in four positions. The poset of their intersections and its Möbius function give a polynomial. Its value at $t = -1$ is the number of pieces, and its value at a prime $p$ counts points of $\mathbb{F}_p^2$ off the lines (@sec:har-opening).
- A hyperplane arrangement is a finite set of hyperplanes of $\mathbb{K}^n$. It is central if the hyperplanes have a common point, and essential if the normal vectors span $\mathbb{K}^n$ (@def:har-arrangement). It is in general position if any $k \le n$ of them meet in dimension $n - k$ and no $n + 1$ of them meet (@def:har-general-position). Each arrangement of rank $r$ has an essential form in $\mathbb{K}^r$ (@prop:har-essential).
- The intersection poset $L(\mathcal{A})$ is ordered by reverse inclusion. All its intervals are geometric lattices. For a central arrangement it is isomorphic to the lattice of flats of the vector matroid of the normals (@def:har-intersection-poset, @prop:har-geometric).
- The characteristic polynomial is $\chi(\mathcal{A}, t) = \sum_x \mu(x) t^{\dim x}$ (@def:har-characteristic). It equals Whitney's sum over the central subsets (@prop:har-whitney), it obeys $\chi(\mathcal{A}) = \chi(\mathcal{A}') - \chi(\mathcal{A}'')$ for deletion and restriction (@thm:har-recursion), and the cone multiplies it by $t - 1$ (@prop:har-cone).
- For an arrangement over $\mathbb{Q}$ with integer equations and each prime $p$ that does not divide an explicit number $N$, the points of $\mathbb{F}_p^n$ off the reduced hyperplanes number $\chi(\mathcal{A}, p)$. This is the finite field method (@thm:har-finite-field).
- The graphical arrangement of a graph $G$ has the bond lattice $L_G$ as its intersection poset and the chromatic polynomial as its characteristic polynomial. The braid arrangement has $L \cong \Pi_n$ and $\chi = t(t - 1) \cdots (t - n + 1)$ (@def:har-graphical, @prop:har-graphical).
- Seatings at a round table give $\chi(\mathcal{S}_n, t) = t (t - n)^{n-1}$ for the Shi arrangement and $t (t - n - 1) \cdots (t - 2n + 1)$ for the Catalan arrangement (@thm:har-shi, @prop:har-catalan).
- A modular chain of $L(\mathcal{A})$ splits $\chi$ into factors $t - e_i$, and chordal graphs give such chains (@thm:har-supersolvable). Free arrangements also have such factors, by Terao's theorem (@thm:har-terao). Terao's conjecture states that freeness depends only on $L(\mathcal{A})$, for a fixed field. A preprint of November 2026 claims a counterexample over the field with $121$ elements (@sec:har-supersolvable).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a_H$, $b_H$ | the normal vector and the constant of the chosen equation $a_H \cdot x = b_H$ of $H$ | @sec:har-arrangements |
| $\mathcal{A}$ | a hyperplane arrangement in $\mathbb{K}^n$ | @sec:har-arrangements |
| $\bigcap \mathcal{B}$ | the intersection of the hyperplanes in $\mathcal{B}$, with $\bigcap \emptyset = \mathbb{K}^n$ | @sec:har-arrangements |
| $\operatorname{rank} \mathcal{B}$ | the dimension of the span of the normal vectors of $\mathcal{B}$ | @sec:har-arrangements |
| $A_{\mathcal{B}}$, $b_{\mathcal{B}}$ | the matrix with the rows $a_H$ for $H \in \mathcal{B}$, and the column with the entries $b_H$ for $H \in \mathcal{B}$ | @sec:har-arrangements |
| $\mathcal{A} \times \mathcal{B}$ | the product of two arrangements | @sec:har-arrangements |
| $W$, $U$, $\varphi$ | the common kernel of the normals, a complement of it, and a linear bijection $\mathbb{K}^r \to U$ | @sec:har-arrangements |
| $H^{e}$, $\mathcal{A}^{e}$ | a hyperplane of an essential form, and the essential form | @sec:har-arrangements |
| $L(\mathcal{A})$ | the intersection poset, ordered by reverse inclusion | @sec:har-intersections |
| $\mathcal{A}_x$ | the hyperplanes of $\mathcal{A}$ that contain $x$ | @sec:har-intersections |
| $\rho(x)$ | the rank $n - \dim x$ of $x$ in $L(\mathcal{A})$ | @sec:har-intersections |
| $\mu(x)$ | the Möbius value $\mu(\hat{0}, x)$ in $L(\mathcal{A})$ | @sec:har-intersections |
| $\chi(\mathcal{A}, t)$ | the characteristic polynomial of $\mathcal{A}$ | @sec:har-intersections |
| $\mathcal{A}'$, $\mathcal{A}''$ | the deletion and the restriction at a hyperplane $H$ | @sec:har-recursion |
| $\psi$ | an affine bijection from $\mathbb{K}^{n-1}$ onto $H$ | @sec:har-recursion |
| $c_K$ | the normal vector of the hyperplane $\psi^{-1}(K \cap H)$ of $\mathbb{K}^{n-1}$ | @sec:har-recursion |
| $\mathcal{A}'_H$, $\pi(K)$ | the $K \in \mathcal{A}'$ that meet $H$, and the hyperplane $\psi^{-1}(K \cap H)$ of $\mathcal{A}''$ | @sec:har-recursion |
| $c\mathcal{A}$, $cH$, $H_0$ | the cone, the cone over one hyperplane, and the hyperplane $x_{n+1} = 0$ | @sec:har-recursion |
| $\bar{a}_H$, $\bar{b}_H$, $H_p$ | the remainders of $a_H$ modulo $p$, the remainder of $b_H$ modulo $p$, and the reduced hyperplane of $\mathbb{F}_p^n$ | @sec:har-finite-field |
| $m_{\mathcal{B}}$, $m'_{\mathcal{B}}$, $N$ | chosen nonzero minors and their product, which controls the bad primes | @sec:har-finite-field |
| $\mathcal{A}_p$, $\mathcal{B}_p$ | the reduced arrangement in $\mathbb{F}_p^n$, and the reduced subset of a subset $\mathcal{B}$ | @sec:har-finite-field |
| $\mathcal{A}_G$ | the graphical arrangement of a graph $G$ | @sec:har-graphs |
| $\mathcal{B}_n$ | the braid arrangement in $\mathbb{K}^n$ | @sec:har-graphs |
| $\mathcal{S}_n$, $\mathcal{C}_n$ | the Shi and the Catalan arrangement in $\mathbb{Q}^n$ | @sec:har-deformations |
| $\alpha$, $s_k$, $B_k$ | the seat of person $1$, the empty seats and the blocks of a seating | @sec:har-deformations |
| $e_i$ | the number of hyperplanes that contain $x_i$ and not $x_{i-1}$, in a modular chain | @sec:har-supersolvable |
| $\mathbb{K}[x]$, $\alpha_H$ | the ring of polynomials in $x_1, \dots, x_n$, and the linear polynomial $a_H \cdot x$ | @sec:har-supersolvable |
| $D(\mathcal{A})$ | the module of the tuples $(p_1, \dots, p_n)$ that are compatible with each $H$ | @sec:har-supersolvable |
