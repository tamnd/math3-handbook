---
title: Groups that are not abelian
---

A reader of A8 knows a Fourier transform for every finite group. For an abelian group it is the transform of Section 9.3.

## Matrices of size one {#sec:fagr-link-a8 link=A8}

Let $G$ be a finite group, not always abelian, written as a product. A character of $G$ with values of modulus $1$ sees only a part of such a group: $\chi(xy) = \chi(yx)$, so $\chi$ cannot tell $xy$ from $yx$. A8 replaces the numbers $\chi(x)$ by matrices. Its Fourier transform (@def:msk-fourier) is
$$ \hat f(\rho) = \sum_{x \in G} f(x) \rho(x) $$
for each irreducible representation $\rho$ of $G$, and $f$ is recovered by @thm:chor-fourier-inversion as a sum of traces, with the size $d_\rho$ of the matrices as a factor. The proof there uses the orthogonality relations @thm:chor-orthogonality. For the characters of size one they are our @thm:fagr-orthogonality.

Let $G$ be abelian. Then all irreducible representations have $d_\rho = 1$, and they are the characters $\rho \in \hat G$. A8's transform has no conjugate and no factor $\frac{1}{|G|}$, so
$$ \hat f(\rho) \text{ in A8} \; = \; |G| \, \hat f(\overline{\rho}) \text{ in Section 9.3.} $$ {#eq:fagr-a8}
A8's inversion formula becomes $f(x) = \frac{1}{|G|} \sum_\rho \rho(x^{-1}) \sum_y f(y) \rho(y)$. With $\chi = \overline{\rho}$ we have $\rho(x^{-1}) = \chi(x)$, and by @eq:fagr-a8 this is @eq:fagr-inversion. Its second formula is Plancherel's identity in the same way. The number of characters is $|G|$ here because $\sum_\rho d_\rho^2 = |G|$ and every $d_\rho$ is $1$.
