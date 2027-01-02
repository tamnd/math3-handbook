---
title: Summary
---

- A locally finite operator $\sigma$ on a space of any dimension has a unique Jordan decomposition $\sigma = \sigma_s + \sigma_n$, and for bijective $\sigma$ also $\sigma = \sigma_s\sigma_u$. Linear maps that intertwine two such operators intertwine their parts, and stable subspaces keep the parts (@lem:jdgr-locally-finite). The parts of an algebra automorphism are algebra automorphisms, and the parts of a derivation are derivations (@lem:jdgr-algebra-auto).
- Each $g \in G$ has unique parts $g_s$ and $g_u$ in $G$ with $g = g_sg_u = g_ug_s$. They come from the parts of the right translation $\rho_g$ on $k[G]$, each rational representation maps them to the parts of the image of $g$, and each homomorphism keeps them. In a closed subgroup of $\mathrm{GL}_n$ they are the parts of the matrix (@thm:jdgr-jordan).
- An element is semisimple when $g = g_s$ and unipotent when $g = g_u$ (@def:jdgr-semisimple-unipotent). The Lie algebra has the additive version $X = X_s + X_n$, which differentials keep (@prop:jdgr-lie).
- Burnside's theorem: a subalgebra of $\operatorname{End}(V)$ with no stable subspace other than $0$ and $V$ is all of $\operatorname{End}(V)$, over an algebraically closed field (@lem:jdgr-burnside).
- Kolchin's theorem: a group of unipotent operators fixes a nonzero vector and a complete flag, so it is conjugate to a subgroup of $U_n$. A unipotent group fixes a nonzero vector in each comodule (@thm:jdgr-kolchin). So unipotent groups are nilpotent (@cor:jdgr-unipotent-nilpotent).
- Commuting operators have a common basis in which all of them are upper triangular and their semisimple parts are diagonal (@lem:jdgr-common-basis). For a commutative group the maps $g \mapsto g_s$ and $g \mapsto g_u$ are homomorphisms, $G_s$ and $G_u$ are closed subgroups, and $G \cong G_s \times G_u$ (@prop:jdgr-commutative).
- In characteristic $0$ each unipotent $u \neq e$ lies on exactly one copy $\varphi_u(\mathbb{G}_a)$ of $\mathbb{G}_a$ through $u$, the closure of its powers, given by $t \mapsto \exp(t\log u)$. So unipotent groups are connected (@prop:jdgr-char-zero-unipotent).
- In characteristic $p$ an element is unipotent exactly when its order is a power of $p$, homomorphisms from $\mathbb{G}_a$ have values of order $p$, and the finite groups $U_n(\mathbb{F}_q)$ are unipotent and not connected (@prop:jdgr-char-p-unipotent).
- The set $G_u$ is closed, but $G_s$ need not be: in $\mathrm{GL}_n$ it is dense and not closed (@prop:jdgr-closed-sets). In $\mathrm{SL}_2$ the fibres of the trace contain exactly one closed class, the class of a semisimple element, and the class of $g$ is closed exactly when $g$ is semisimple (@prop:jdgr-sl2-classes).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A_\lambda$ | the generalized eigenspace of a locally finite operator for the eigenvalue $\lambda$ | @sec:jdgr-linear |
| $\sigma_s$, $\sigma_n$, $\sigma_u$ | the semisimple, the nilpotent and the unipotent part of a locally finite operator $\sigma$ | @sec:jdgr-linear |
| $\rho_g$ | the right translation $(\rho_gf)(x) = f(xg)$ of $k[G]$ | @sec:jdgr-jordan |
| $\lambda_h$ | the left translation $(\lambda_hf)(x) = f(h^{-1}x)$ of $k[G]$ | @sec:jdgr-jordan |
| $g_s$, $g_u$ | the semisimple and the unipotent part of an element $g$ of an algebraic group | @sec:jdgr-jordan |
| $G_s$, $G_u$ | the sets of the semisimple and of the unipotent elements of $G$ | @sec:jdgr-jordan |
| $X_s$, $X_n$ | the semisimple and the nilpotent part of an element $X$ of the Lie algebra | @sec:jdgr-jordan |
| $\pi_s$, $\pi_u$ | the homomorphisms $g \mapsto g_s$ and $g \mapsto g_u$ of a commutative group | @sec:jdgr-commutative |
| $\exp N$, $\log u$ | the exponential of a nilpotent matrix and the logarithm of a unipotent matrix, in characteristic $0$ | @sec:jdgr-characteristic |
| $\varphi_u$ | the homomorphism $\mathbb{G}_a \to G$ with $\varphi_u(1) = u$, for a unipotent $u$ in characteristic $0$ | @sec:jdgr-characteristic |
| $\mathcal{N}$ | the set of the nilpotent $n \times n$ matrices | @sec:jdgr-elements |
| $C(g)$ | the conjugacy class of $g$ | @sec:jdgr-elements |
