---
title: Summary
---

- A polynomial $f \in K[x]$ of degree $n$ splits over $L$ when it is a constant times $n$ linear factors over $L$ (@def:splf-splits). A splitting field of $f$ is an extension over which $f$ splits and which its roots generate (@def:splf-splitting-field).
- Kronecker's construction adjoins one root at a time, as a class in $K_{i-1}[x]/(p)$. So every polynomial has a splitting field, of degree at most $n!$ (@thm:splf-existence); the degree even divides $n!$. A splitting field is a finite, and so algebraic, extension.
- Over $\mathbb{Q}$: $x^3 - 2$ gives $\mathbb{Q}(\sqrt[3]{2}, \omega)$ of degree 6, $x^4 - 2$ gives $\mathbb{Q}(\sqrt[4]{2}, i)$ of degree 8, $x^p - 1$ gives $\mathbb{Q}(\zeta_p)$ of degree $p - 1$, $x^4 + 1$ gives $\mathbb{Q}(\zeta_8) = \mathbb{Q}(i, \sqrt 2)$ of degree 4, and $x^3 - 3x + 1$ gives $\mathbb{Q}(2\cos\frac{2\pi}{9})$ of degree 3.
- An isomorphism $\sigma \colon K \to K'$ extends to $K(\alpha) \to K'(\alpha')$ exactly when $\alpha'$ is a root of $m_\alpha^\sigma$, in one way for each such root (@thm:splf-extension). By induction it extends to splitting fields, in at most $[L : K]$ ways, and in exactly $[L : K]$ ways when the roots are distinct (@thm:splf-uniqueness). So splitting fields are unique up to isomorphism.
- A K-automorphism of $L$ permutes the roots in $L$ of each polynomial over $K$, and on a splitting field it is determined by that permutation (@prop:splf-roots-permuted). For a splitting field, $\lvert\operatorname{Aut}(L/K)\rvert \le [L : K]$, with equality for distinct roots (@thm:splf-aut-bound).
- $\operatorname{Aut}(\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}) \cong V_4$ by sign changes, $\operatorname{Aut}(\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}) = 1$, and $\operatorname{Aut}(\mathbb{Q}(\sqrt[3]{2}, \omega)/\mathbb{Q}) \cong S_3$, the symmetries of the triangle of cube roots (@prop:splf-cbrt2-s3).
- Every symmetric polynomial is a unique polynomial in the elementary symmetric polynomials $e_1, \dots, e_n$ (@thm:splf-symmetric-fundamental). The proof removes the leading term with $c\,e_1^{a_1 - a_2}\cdots e_n^{a_n}$. So a symmetric expression in the roots of $f \in K[x]$ lies in $K$; for example $x^3 + y^3 + z^3 = e_1^3 - 3e_1e_2 + 3e_3$.
- Newton's identities $p_m - e_1p_{m-1} + \dots + (-1)^m m\,e_m = 0$ give the power sums from the $e_k$ and back (@prop:splf-newton-identities).
- The resultant $\operatorname{Res}(f, g) = a^n\prod g(\alpha_i)$ is 0 exactly when $f$ and $g$ have a common root, and it is the determinant of the Sylvester matrix. $\operatorname{Res}_x(f(x), g(y - x)) = \prod(y - \alpha_i - \beta_j)$ (@prop:splf-resultant-sum), which gives $y^6 - 6y^4 - 6y^3 + 12y^2 - 36y + 1$ for $\sqrt 2 + \sqrt[3]{3}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f^\sigma$ | the polynomial $f$ with $\sigma$ applied to each coefficient | @sec:splf-extend |
| $\operatorname{Aut}(L/K)$ | the group of K-automorphisms of a field extension $L/K$ | @sec:splf-automorphisms |
| $e_k$ | the $k$-th elementary symmetric polynomial in $x_1, \dots, x_n$ | @sec:splf-symmetric |
| $p_k$ | the power sum $x_1^k + \dots + x_n^k$ | @sec:splf-symmetric |
| $\operatorname{Res}(f, g)$ | the resultant of two polynomials $f$ and $g$ | @sec:splf-symmetric |
| $S(f, g)$ | the Sylvester matrix of two polynomials $f$ and $g$ | @sec:splf-symmetric |
