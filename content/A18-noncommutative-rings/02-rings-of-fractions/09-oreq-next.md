---
title: What comes next
---

## The division ring of the Weyl algebra

A free algebra on two letters cannot lie in $A_1(k)$. Let $a, b \in B_d$. The words of length at most $m$ in $a$ and $b$ lie in $B_{d m}$, which has dimension $(d m + 1)(d m + 2)/2$. There are $2^{m+1} - 1$ such words, and for large $m$ this number is larger, so the words are linearly dependent. In the division ring $D_1(k)$ the answer changes. Makar-Limanov proved in 1983 that for a field $k$ of characteristic $0$, the division ring $D_1(k)$ contains a free algebra on two generators [@makarlimanov1983; @bellrogalski2012]. We state this and do not prove it. So a ring of polynomial growth can have a division ring of fractions that contains a free algebra.

Makar-Limanov later stated a conjecture: a division algebra that is finitely generated as a division algebra and has infinite dimension over its center contains a free algebra on two generators. Bell and Rogalski treat the conjecture as open in 2012 and prove it for some division rings of fractions of skew polynomial rings [@bellrogalski2012]. No general answer is known to us.

## Fractions of matrices

Malcev's example shows that the absence of zero divisors is not enough for a ring to lie in a division ring. Cohn changed the question from elements to square matrices. A homomorphism from a ring $R$ to a division ring decides which square matrices over $R$ become invertible. Cohn showed that this set of matrices determines the division ring that the image of $R$ generates, up to isomorphism over $R$. For the free algebra there is a universal division ring of fractions, the free field, in which every full matrix becomes invertible. A square $n \times n$ matrix is full if it is not a product of an $n \times m$ and an $m \times n$ matrix with $m < n$ [@herberasanchez2015].

## Fractions with zero divisors

For a domain, Ore's theorem asks for a division ring. A ring with zero divisors has no division ring of fractions. But it may have a semisimple ring of fractions, such as a ring of matrices over a division ring. Chapter 4 proves Goldie's theorem, which says when this happens. Its proof uses @thm:oreq-localization with $S$ the set of regular elements. Chapter 7 studies the rings $K[t; \sigma]$ of @sec:oreq-free-embeds in general.
