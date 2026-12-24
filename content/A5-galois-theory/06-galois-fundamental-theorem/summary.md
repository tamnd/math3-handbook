---
title: Summary
---

- The Galois group $\operatorname{Gal}(L/K)$ of a finite extension is its group of $K$-automorphisms (@def:ftgt-galois-group). The group $\operatorname{Gal}(f)$ of a separable polynomial is the group of its splitting field, and it acts faithfully on the roots (@def:ftgt-poly-group). The roots of an irreducible factor form one orbit, so $f$ is irreducible exactly when the action is transitive, and then $\deg f$ divides $\lvert\operatorname{Gal}(f)\rvert$ (@prop:ftgt-transitive).
- The running examples are $V_4$ for $\mathbb{Q}(\sqrt 2, \sqrt 3)$, $S_3$ for $\mathbb{Q}(\sqrt[3]{2}, \omega)$, the cyclic group of order $n$ for $\mathbb{F}_{p^n}/\mathbb{F}_p$, and $(\mathbb{Z}/7)^\times$ for $\mathbb{Q}(\zeta_7)$ (@ex:ftgt-four-groups).
- The fixed field $L^H$ of a group $H$ of automorphisms is the set of elements that every $h \in H$ fixes (@def:ftgt-fixed-field). Distinct characters of a group into a field are linearly independent (@thm:ftgt-dedekind). For a finite group $H$, $[L : L^H] = \lvert H\rvert$ and $\operatorname{Gal}(L/L^H) = H$ (@thm:ftgt-artin).
- A finite extension is Galois when it is normal and separable (@def:ftgt-galois-extension). This holds exactly when $L$ is the splitting field of a separable polynomial, when $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]$, and when the fixed field of $\operatorname{Aut}(L/K)$ is $K$ (@thm:ftgt-galois-equiv). The minimal polynomial of $\alpha$ is the product of $x - \sigma(\alpha)$ over its orbit (@prop:ftgt-orbit-minpoly). $L/E$ is Galois for every intermediate field $E$ (@prop:ftgt-galois-over-intermediate).
- The fundamental theorem: for $L/K$ finite Galois with group $G$, $H \mapsto L^H$ and $E \mapsto \operatorname{Gal}(L/E)$ are inverse bijections that reverse inclusion. $[L : E] = \lvert\operatorname{Gal}(L/E)\rvert$ and $[E : K]$ is the index. $E/K$ is Galois exactly when $\operatorname{Gal}(L/E)$ is normal in $G$, and then $\operatorname{Gal}(E/K) \cong G/\operatorname{Gal}(L/E)$ (@thm:ftgt-fundamental). Conjugate fields belong to conjugate subgroups (@prop:ftgt-conjugate-fields).
- A generator of $L^H$ is an orbit sum, the sum of the distinct $h(\alpha)$ for $h \in H$, of a suitable $\alpha$, tested by the degree of its minimal polynomial (@alg:ftgt-fixed-generator). $\mathbb{Q}(\sqrt 2, \sqrt 3)$ has five intermediate fields (@prop:ftgt-v4), and $\mathbb{Q}(\sqrt[3]{2}, \omega)$ has six, of which $\mathbb{Q}(\omega)$ is the only one strictly between $\mathbb{Q}$ and $L$ that is Galois over $\mathbb{Q}$ (@prop:ftgt-s3).
- The splitting field of $x^4 - 2$ has degree 8 and group $D_4$, acting on the square of roots. Its ten subgroups give ten fields, among them $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(i)$, $\mathbb{Q}(i\sqrt 2)$, $\mathbb{Q}(\sqrt[4]{2})$ and $\mathbb{Q}((1 + i)\sqrt[4]{2})$ (@prop:ftgt-d4).
- Every nonconstant complex polynomial has a complex root (@thm:ftgt-fta). The proof uses a Sylow 2-subgroup, the real roots of real polynomials of odd degree, and the square roots in $\mathbb{C}$.
- An algebraic $z \in \mathbb{C}$ is constructible exactly when the splitting field of its minimal polynomial has degree a power of 2 (@thm:ftgt-constructible-2group).
- For $L/K$ Galois and any $F$, $\operatorname{Gal}(LF/F) \cong \operatorname{Gal}(L/L \cap F)$. When $F/K$ is Galois too, $\operatorname{Gal}(LF/K)$ embeds in the product of the two groups, onto exactly when $L \cap F = K$ (@prop:ftgt-compositum).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Gal}(.)$ | the Galois group of an extension $L/K$, as $\operatorname{Gal}(L/K)$, or of a separable polynomial $f$, as $\operatorname{Gal}(f)$ | @sec:ftgt-group |
| $L^{H}$ | the fixed field of a group $H$ of automorphisms of a field $L$ | @sec:ftgt-fixed |
