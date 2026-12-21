---
title: Cuspidal characters and finite fields
---

## Cuspidal characters and finite fields {#sec:mck-a5-link link=A5}

This section links the chapter to A5, and the rest of the book does not depend on it.

A5, Chapter 5, proves that for each $q$ there is a field $E$ with $q^2$ elements that contains $F$. It also proves that $E^{\times}$ is cyclic of order $q^2 - 1$, and that the Frobenius map $x \mapsto x^q$ generates the automorphisms of $E$ over $F$. Section 6.6 met this field inside $G$: an elliptic matrix is an element of $E^{\times} \setminus F^{\times}$, acting on $E \cong F^2$. Two such elements are conjugate in $G$ exactly when they are equal or exchanged by $x \mapsto x^q$. The elliptic torus $E^{\times} \subseteq G$ plays for the cuspidal characters the part that $T$ plays for the principal series.

The cuspidal characters are indexed by the characters $\varphi$ of the cyclic group $E^{\times}$ with $\varphi^q \ne \varphi$, where $\varphi^q(x) = \varphi(x^q)$, taken up to $\varphi \sim \varphi^q$. There are $q^2 - 1$ characters $\varphi$, and $q - 1$ of them satisfy $\varphi^q = \varphi$, namely those that factor through the norm $x \mapsto x^{q+1}$ onto $F^{\times}$. So there are $(q^2 - q)/2$ pairs, the number of cuspidal characters found in @thm:mck-gl2-degrees. One builds the character of $\varphi$ from $\mathrm{St}$, a principal series character and $\operatorname{Ind}_{E^{\times}}^G\varphi$, and its value at an elliptic element $\zeta$ is $-(\varphi(\zeta) + \varphi(\zeta^q))$ [@fultonharris1991, Section 5.2]. So the split classes, with eigenvalues in $F$, carry the principal series, and the elliptic classes, with eigenvalues in $E$ and not in $F$, carry the cuspidal characters.
