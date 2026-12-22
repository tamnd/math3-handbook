---
title: Notes
---

## History

Dirichlet introduced the characters modulo $q$ and the functions $L(s, \chi)$ in his memoir of 1837 on primes in progressions [@dirichlet1837]. He used them for real $s > 1$. The sums $g(\chi_p)$ are older: Gauss has the square of the sum in the Disquisitiones [@gauss1801], and he published the proof of the sign in 1811 [@gauss1811]. The proof of @thm:anch-quadratic-gauss follows a method of Dirichlet, with a Fourier series in place of Gauss's polynomials [@davenport2000, Chapter 2].

Hurwitz continued $L(s, \chi)$ for real characters in 1882 and proved the functional equation, with the functions that now have his name [@hurwitz1882]. Pólya proved @thm:anch-polya-vinogradov for primitive characters in 1918 [@polya1918]. Vinogradov found the inequality in the same year, independently. Schur gave an elementary proof for every modulus, printed directly after Pólya's paper [@schur1918] (@exr:anch-schur). Davenport and Heilbronn showed in 1936 that a functional equation without an Euler product does not keep zeros away from $\sigma > 1$ [@davenportheilbronn1936]. @exr:anch-off-line has a function of this kind.

## Where it goes

Chapter 5 proves $L(1, \chi) \neq 0$ and Dirichlet's theorem, and it uses @thm:anch-polya-vinogradov for the size of an error. Chapter 6 puts @prop:anch-near-one and @cor:anch-log-derivative together and finds a region without zeros, with one possible exception for real characters. Chapter 7 counts the zeros of $L(s, \chi)$ and writes $\psi(x, \chi)$ as a sum over them. Chapter 8 bounds $L(1, \chi_D)$ from below for all $D$. Chapter 10 uses the Gauss sums of all primitive characters at the same time, in the large sieve.

## Other books

Davenport's book has all of this chapter in short sections [@davenport2000, Chapters 1, 2, 4, 5, 9, 12 and 23]. Montgomery and Vaughan give more detail and many exercises [@montgomeryvaughan2007, Chapters 4, 9 and 10]. Iwaniec and Kowalski treat characters and Gauss sums as a part of a larger theory [@iwanieckowalski2004, Chapters 3 to 5].

Mathlib has much of this chapter [@mathlib2026]. The orthogonality relations are `DirichletCharacter.sum_characters_eq_zero` and `DirichletCharacter.sum_char_inv_mul_char_eq`. The primitive character of @thm:anch-primitive is `DirichletCharacter.primitiveCharacter`. The rule @eq:anch-gauss-shift is `gaussSum_mulShift_of_isPrimitive`. The functional equation is `DirichletCharacter.IsPrimitive.completedLFunction_one_sub`, and `DirichletCharacter.LFunction_apply_one_ne_zero` is the theorem of Chapter 5. A Lean module for this chapter would be `Math3/T3/Ch04Characters.lean`.
