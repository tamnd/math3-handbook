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

The proofs go in different directions. We used primitive roots, so we got a formula for each character and a table for the computer. N8 extends a character from a subgroup to a larger group, one element at a time. This needs no primitive root, and it works for every finite abelian group.

There are two groups in this chapter. The characters $\chi$ belong to the multiplicative group modulo $q$. The waves $n \mapsto e(\frac{an}{q})$ are the characters of the additive group $\mathbb{Z}/q\mathbb{Z}$ (@prop:fagr-cyclic-characters). The Gauss sum compares the two. In the notation of @def:fagr-fourier for the additive group, the transform of a primitive character $\chi$ at the wave with the number $a$ is
$$ \hat\chi(a) = \frac1q \sum_{n \bmod q} \chi(n) \, e\Big( \frac{-an}{q} \Big) = \frac{\chi(-1) \, g(\chi)}{q} \, \overline{\chi(a)} , $$
by @eq:anch-gauss-shift. So the transform of a primitive character is again a character, conjugated and multiplied by a constant. The inversion formula @thm:fagr-inversion is @eq:anch-chi-expansion. Plancherel's identity (@thm:fagr-plancherel) says $\frac{\varphi(q)}{q} = \varphi(q) \frac{|g(\chi)|^2}{q^2}$, and this is $|g(\chi)| = \sqrt q$. The functional equation of $L(s, \chi)$ uses the transform on $\mathbb{Z}/q\mathbb{Z}$ and the transform on $\mathbb{R}$ at the same time.

The fast Fourier transform (@thm:fagr-fft) helps with computing too. In the indices of @eq:anch-index-form the sums $\sum_a c_a \chi(a)$ for all $\chi$ are Fourier transforms on a product of cyclic groups. If the numbers $m_i$ are powers of $2$, all $\varphi(q)$ sums together need about $\varphi(q) \log_2 \varphi(q)$ steps in place of $\varphi(q)^2$. There are versions for other $m_i$. With this method one computes $L(1, \chi)$ for all characters modulo a large prime.

N8 proves Dirichlet's theorem up to one point: that $L(1, \chi) \neq 0$ for $\chi \neq \chi_0$. Chapter 5 of this book gives the proof.
