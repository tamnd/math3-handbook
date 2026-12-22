---
title: "Link: Characters of finite abelian groups"
---

This section is for readers of N8 Fourier Analysis. No later chapter needs it.

## Characters of finite abelian groups {#sec:anch-n8-link link=N8}

N8, Chapter 9 defines a character for every finite abelian group $G$ (@def:fagr-character): a function $\chi \colon G \to \mathbb{C}$ with $|\chi| = 1$ that turns the operation of $G$ into a product. For $G = (\mathbb{Z}/q\mathbb{Z})^\times$, extended by $0$, these are the functions of @def:anch-character (@def:fagr-dirichlet-character). The theorems of Section 4.2 are then special cases.

| Here | In N8 |
|---|---|
| $\varphi(q)$ characters modulo $q$ (@thm:anch-count) | $\hat G$ has as many elements as $G$ (@thm:fagr-dual-size) |
| products for coprime moduli | characters of $G \times H$ (@prop:fagr-product) |
| the relation @eq:anch-orthogonality-n | @thm:fagr-orthogonality |
| one class as a mean (@eq:anch-class-sum) | @prop:fagr-progression |

We used primitive roots, so we got a formula for each character. N8 extends a character from a subgroup to a larger group, one element at a time, and this works for every finite abelian group.

The waves $n \mapsto e(\frac{an}{q})$ are the characters of the additive group $\mathbb{Z}/q\mathbb{Z}$ (@prop:fagr-cyclic-characters). In the notation of @def:fagr-fourier for this group, the transform of a primitive character $\chi$ at the wave with the number $a$ is
$$ \hat\chi(a) = \frac1q \sum_{n \bmod q} \chi(n) \, e\Big( \frac{-an}{q} \Big) = \frac{\chi(-1) \, g(\chi)}{q} \, \overline{\chi(a)} , $$
by @eq:anch-gauss-shift. The inversion formula @thm:fagr-inversion is @eq:anch-chi-expansion. Plancherel's identity (@thm:fagr-plancherel) says $\frac{\varphi(q)}{q} = \varphi(q) \frac{|g(\chi)|^2}{q^2}$, and this is $|g(\chi)| = \sqrt q$.

In the indices of @eq:anch-index-form the sums $\sum_a c_a \chi(a)$ for all $\chi$ are Fourier transforms on a product of cyclic groups, so the fast Fourier transform (@thm:fagr-fft) can find all of them together.

N8 proves Dirichlet's theorem up to one point: that $L(1, \chi) \neq 0$ for $\chi \neq \chi_0$. Chapter 5 of this book gives the proof.
