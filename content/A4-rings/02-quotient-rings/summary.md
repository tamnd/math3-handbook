---
title: Summary
---

- For an ideal $I$ of $R$, the cosets $a + I$ form the quotient ring $R/I$, with $(a + I) + (b + I) = (a + b) + I$ and $(a + I)(b + I) = ab + I$ (@def:rquo-quotient-ring). The product is well defined exactly when $I$ is a two-sided ideal (@prop:rquo-well-defined). The quotient map $R \to R/I$ is onto with kernel $I$, so the ideals are exactly the kernels.
- First isomorphism theorem: $R/\ker\varphi \cong \varphi(R)$ (@thm:rquo-first-isomorphism). So $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$, $F[x]/(x - a) \cong F$, $\mathbb{Z}[x]/(x^2 - 2) \cong \mathbb{Z}[\sqrt 2]$ and $\mathbb{Z}[i]/(2 + i) \cong \mathbb{Z}/5$.
- The ideals of $R/I$ match the ideals of $R$ that contain $I$ (@thm:rquo-correspondence). Third theorem: $(R/I)/(J/I) \cong R/J$. Second theorem: $S/(S \cap I) \cong (S + I)/I$ for a subring $S$.
- In a commutative ring, $P$ is prime exactly when $R/P$ is a domain, and $M$ is maximal exactly when $R/M$ is a field (@thm:rquo-prime-maximal). Maximal ideals are prime. The prime ideals of $\mathbb{Z}$ are $(0)$ and the $(p)$. In $\mathbb{Z}[x]$, $(x)$ is prime but not maximal, and $(2, x)$ is maximal.
- Every proper ideal lies in a maximal ideal, by Zorn's lemma (@prop:rquo-maximal-exists). The ring needs a $1$ for this. The maximal ideals of $C[0, 1]$ are the ideals $M_c$ of the functions that vanish at a point.
- For $f$ of degree $n$ over a field $F$, the quotient $F[x]/(f)$ is a field exactly when $f$ is irreducible. Then it contains $F$, the class $\alpha$ of $x$ is a root of $f$, and $1, \alpha, \dots, \alpha^{n-1}$ is a basis (@thm:rquo-adjoin-root). This gives $\mathbb{Q}(\sqrt 2)$, $\mathbb{F}_4$, $\mathbb{F}_8$ and $\mathbb{F}_9$. Inverses come from the extended Euclidean algorithm (@alg:rquo-quotient-field).
- Quotient spaces, quotient groups and quotient rings are one construction, with the same isomorphism theorems. For an operator $T$, $F[T] \cong F[x]/(m_T)$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R/I$ | the quotient ring of a ring $R$ by an ideal $I$ | @sec:rquo-quotients |
| $a + I$ | the class of $a$ in $R/I$, the coset of the ideal $I$ that contains $a$ | @sec:rquo-quotients |
