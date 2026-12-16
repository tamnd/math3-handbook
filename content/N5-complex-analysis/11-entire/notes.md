---
title: Notes
---

## History

Euler wrote down the product $\sin \pi z = \pi z \prod (1 - z^2/n^2)$ in his Introductio of 1748 [@euler1748]. He argued that a function with these zeros is a polynomial of infinite degree. From the product he read off $\sum 1/n^2 = \pi^2/6$ and the other sums of even powers. His argument did not exclude a factor without zeros, such as $e^{z}$, and a proof that the factor is $1$ came later.

Weierstrass gave that proof in a general form in his memoir of 1876 [@weierstrass1876]. He built an entire function with any given zeros from the factors $E_p$, and he showed that each entire function is such a product times $e^{g}$. In 1884 Gösta Mittag-Leffler, a student of Weierstrass, did the same for the poles and principal parts of a meromorphic function [@mittagleffler1884].

Jacques Hadamard studied the link between the growth of an entire function and its zeros in 1893 [@hadamard1893]. His aim was the zeta function of Riemann, and his theorem on the factor $e^{g}$ was a step to the prime number theorem of 1896. Johan Jensen published his formula in 1899 [@jensen1899]. Wilhelm Blaschke found the condition $\sum (1 - |a_n|) < \infty$ in 1915, in a paper on sequences of bounded holomorphic functions [@blaschke1915].

## Where it goes

Chapter 12 writes $1/\Gamma$ as a Weierstrass product of genus $1$, which is $e^{\gamma z}$ times the function $G$ of @exr:ent-gamma-preview, with Euler's constant $\gamma$. This gives the reflection formula from the sine product. In N1, Chapter 12, Wallis's product led to Stirling's formula, and @sec:ent-sine gives the product a second proof. In D2 the Jacobi triple product writes a theta series as an infinite product, and in plain words it counts partitions with a product of the same kind. Blaschke products are the start of the theory of Hardy spaces in N7, where each bounded holomorphic function on the disc is a Blaschke product times a function without zeros. In T3 the zeta function is a product over the primes, and Hadamard's theorem writes $\zeta$ as a product over its zeros. Chapter 13 uses the series of @exr:ent-mittag-leffler-proof to build the Weierstrass function $\wp$.

## Other books

[@ahlfors1979, Chapter 5] treats infinite products, the theorems of Weierstrass and Mittag-Leffler, Jensen's formula and Hadamard's theorem in the same order as here. [@steinshakarchi2003, Chapter 5] proves Jensen's formula first and uses it to prove Hadamard's theorem. [@titchmarsh1939, Chapter 8] gives a full account of the order of entire functions, with the lemma of Borel and Carathéodory.
