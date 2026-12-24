---
title: Summary
---

- A field extension $L/K$ is a field $L$ with a subfield $K$ (@def:fext-extension). Then $L$ is a vector space over $K$, and its dimension is the degree $[L : K]$. The extension is finite when the degree is. The intermediate fields form the lattice of intermediate fields; $\mathbb{Q}(\sqrt 2, \sqrt 3)$ has five of them.
- $K(S)$ is the smallest subfield of $L$ that contains $K$ and $S$ (@def:fext-adjoin). It is simple when $S$ is one element. $\mathbb{Q}(\sqrt 2, \sqrt 3) = \mathbb{Q}(\sqrt 2 + \sqrt 3)$ (@prop:fext-sqrt2-sqrt3).
- An element $\alpha$ is algebraic over $K$ when it is a root of a nonzero polynomial over $K$, and transcendental otherwise (@def:fext-algebraic). Its minimal polynomial $m_\alpha$ is the monic generator of the kernel of $f \mapsto f(\alpha)$, and it is irreducible.
- $K(\alpha) \cong K[x]/(m_\alpha)$, with the basis $1, \alpha, \dots, \alpha^{n-1}$, so $[K(\alpha) : K] = \deg m_\alpha$ (@thm:fext-simple-structure, @thm:fext-degree-minpoly). For a transcendental $\alpha$, $K(\alpha)$ is a copy of the field of rational functions.
- Products in $K(\alpha)$ are products modulo $m_\alpha$, and inverses come from the extended Euclidean algorithm: $1/(1 + \sqrt[3]{2} + \sqrt[3]{4}) = \sqrt[3]{2} - 1$.
- Multiplication by $\alpha$ is a linear map whose minimal polynomial is $m_\alpha$; on $K(\alpha)$ its matrix is the companion matrix of $m_\alpha$. Its determinant and trace are the field norm and the field trace (@def:fext-norm-trace). The norm is multiplicative, and $N(1 + \sqrt[3]{2}) = 3$.
- The tower law $[L : K] = [L : E][E : K]$ makes degrees divide. So $[\mathbb{Q}(\sqrt[3]{2}, \omega) : \mathbb{Q}] = 6$, and $\sqrt 2 + \sqrt[3]{3}$ has degree 6. The compositum $EF$ has $[EF : F] \le [E : K]$, and $[EF : K] = [E : K][F : K]$ when these degrees are coprime (@prop:fext-compositum-degree).
- A finite extension is algebraic (@thm:fext-finite-algebraic). The minimal polynomial is the first linear dependence among the powers. The algebraic elements form a subfield (@thm:fext-algebraic-subfield), so the algebraic numbers form a field $\overline{\mathbb{Q}}$, which is algebraic but not finite over $\mathbb{Q}$. Algebraic over algebraic is algebraic (@thm:fext-algebraic-tower).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L/K$ | a field extension: a field $L$ with a subfield $K$ | @sec:fext-extensions |
| $[L : K]$ | the degree of $L$ over $K$, the dimension of $L$ as a space over $K$ | @sec:fext-extensions |
| $K(S)$, $K(\alpha)$ | the smallest subfield of $L$ that contains $K$ and $S$, or $K$ and $\alpha$ | @sec:fext-adjoin |
| $m_\alpha$, $m_{\alpha, K}$ | the minimal polynomial of an element $\alpha$ over $K$ | @sec:fext-algebraic |
| $\mu_\beta$ | the linear map $x \mapsto \beta x$ of $L$ over $K$ | @sec:fext-compute |
| $N_{L/K}(\beta)$ | the field norm of $\beta$, the determinant of multiplication by $\beta$ | @sec:fext-compute |
| $\operatorname{Tr}_{L/K}(\beta)$ | the field trace of $\beta$, the trace of multiplication by $\beta$ | @sec:fext-compute |
| $EF$ | the compositum of two subfields $E$ and $F$ of a field | @sec:fext-tower |
| $\overline{\mathbb{Q}}$ | the field of algebraic numbers in ℂ | @sec:fext-finite-algebraic |
