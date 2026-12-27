---
title: What C9 recalls from T4 and P1
---

This book does not define again what T4, P1 and the rest of its closure have defined. This page lists what it recalls, one short paragraph for each group of ideas, in the order in which the chapters first use them. Each paragraph names the labels of the earlier volumes, so you can open the definition or the theorem itself. The page ends with the small systems that run through the book. A short Python program checked every number of this page.

## Used from Chapter 1 on

**Conditional probability.** P1 defined $\mathbb{P}(A \mid B)$ (@def:conditional-probability) and proved the law of total probability and Bayes's rule (@thm:total-probability, @thm:bayes). The union bound says that the probability of a union is at most the sum of the probabilities (@thm:union-bound). Every chapter uses these rules, and Chapter 1 writes perfect secrecy with them.

**Expectation and its inequalities.** The expectation of a discrete random variable is the sum of its values with their probabilities as weights (@def:expectation-discrete). Markov's inequality uses the mean to bound the probability that a nonnegative variable is large (@thm:markov-inequality). Chebyshev's inequality uses the variance (@thm:chebyshev-inequality), and Jensen's inequality compares $\varphi(\mathbb{E}[X])$ with $\mathbb{E}[\varphi(X)]$ for a convex $\varphi$ (@thm:jensen). Chapter 2 needs Chebyshev for variables that are only pairwise independent. Chapters 8 and 9 use Jensen for algorithms that run an adversary two times.

**Tail bounds.** The average of $n$ independent variables with values in an interval of length 1 misses its mean by $\varepsilon$ or more with probability at most $2e^{-2n\varepsilon^2}$ (@thm:hoeffding). The bound of Chernoff is of the same kind (@thm:chernoff-bound). Chapter 1 turns a small advantage into near certainty with it.

**The distance of two laws.** The total variation distance is the largest difference that two laws give to one event (@def:total-variation). It is half the sum of the differences (@prop:markov-tv-formula), and a coupling bounds it from above (@lem:coupling-inequality). Chapter 1 reads it as the best advantage of any adversary, and Chapters 2, 9 and 10 use it again.

**The birthday problem.** Among $n$ independent uniform choices from $N$ values, all are different with probability at most $e^{-n(n-1)/(2N)}$ (@prop:birthday). The expected number of equal pairs is $n(n-1)/(2N)$, so a repeat has at most this probability. Chapters 2, 3 and 4 use both bounds.

**Running time.** D1 defined the running time of an algorithm as a function of the size of the input (@def:running-time), and the notation $O(g(n))$ (@def:big-o). Chapter 1 builds the efficient adversary on them.

## Used from Chapter 2 on

**Generators for simulation.** The pseudorandom generator of P1 is a map on a finite set of states (@def:pseudorandom-generator). It repeats sooner or later (@prop:sim-period), and RANDU is a bad one (@alg:randu). A linear feedback shift register over $\mathbb{F}_2$ has a period of at most $2^n - 1$ on $n$ cells (@def:ffld-lfsr, @prop:ffld-lfsr-period). Such generators serve simulation. Chapter 2 defines a stronger kind, whose output no efficient adversary can tell from random bits.

**Fast powers.** T1 computes $a^e \bmod n$ with at most $2\log_2 e$ products (@alg:zn-power-mod, @prop:zn-power-cost). Chapters 2, 5, 6, 8 and 9 use it in each scheme.

**Squares modulo $n$.** Euler's criterion decides whether $a$ is a square modulo a prime (@thm:qres-euler-criterion). A square modulo a prime $p \equiv 3 \pmod 4$ has the root $a^{(p+1)/4}$ (@prop:qres-root-3-mod-4), and the algorithm of Tonelli and Shanks finds a root for every odd prime (@thm:qres-tonelli-shanks). Modulo a product of two different odd primes, a square that is a unit has four roots (@prop:qres-mod-n-count). The Jacobi symbol is computed without factoring (@def:rcp-jacobi, @alg:rcp-jacobi). Chapter 2 uses squares in a generator, Chapter 5 in Rabin's scheme, and Chapter 6 to break an assumption.

## Used from Chapter 3 on

**Finite fields.** For each prime power $q$ there is a field with $q$ elements (@def:ffld-finite-field, @thm:ffld-existence). A5 multiplies in the field with 256 elements, whose elements are bytes (@alg:ffld-arith). Chapter 3 uses this field in AES, and Chapter 4 uses larger ones in authentication codes.

## Used from Chapter 4 on

**Roots of polynomials.** A nonzero polynomial of degree $d$ over a domain has at most $d$ roots there (@prop:idom-roots). Chapter 4 turns this into a proof of who wrote a text, and Chapter 9 into short proofs.

**The rho method.** Pollard's method looks for a repeated value in a sequence $x_{i+1} = f(x_i)$ with little memory (@alg:prt-pollard-rho, @prop:prt-rho-birthday). A random walk on $n$ elements meets itself after about $\sqrt{\pi n/2}$ steps on average (@thm:eccr-rho-bound). Chapter 4 finds collisions of hash functions with it, and Chapter 6 finds logarithms.

## Used from Chapter 5 on

**RSA.** F1 proved that the power $d$ undoes the power $e$ modulo $N = pq$ (@prop:pc-rsa-correct). T1 made decryption faster with the Chinese remainder theorem (@thm:zn-crt-map, @alg:zn-crt, @prop:prt-rsa-crt). Carmichael's function $\lambda_C(N)$ is the least exponent that sends every unit to 1 (@def:ord-carmichael), and for $N = pq$ it is the least common multiple of $p - 1$ and $q - 1$ (@prop:ord-carmichael-formula). The proof of F1 needs only $ed \equiv 1$ modulo $p - 1$ and modulo $q - 1$, so $d$ may be the inverse of $e$ modulo $\lambda_C(N)$. Chapter 5 studies what an adversary can do.

**Primes and factors.** T1 tests primes by the method of Miller and Rabin, where at most a quarter of the bases fail for an odd composite number (@alg:prt-miller-rabin, @thm:prt-miller-rabin). It factors by the methods of Fermat and Pollard (@prop:prt-fermat-factor, @alg:prt-pollard-p-1). Chapter 5 uses the test to make keys, and the methods to say which keys are bad.

**Convergents.** If a fraction $p/q$ is closer to $x$ than $1/(2q^2)$, then it is a convergent of $x$. T1 proved this for irrational $x$ (@thm:cfr-legendre-criterion). Chapter 5 needs the case of a rational $x$ for Wiener's attack, and proves it there.

## Used from Chapter 6 on

**Orders and logarithms.** Each prime $p$ has a primitive root (@thm:ord-primitive-p). The powers of an element $g$ of order $n$ depend only on the exponent modulo $n$ (@prop:ord-divides). The exponent is the discrete logarithm (@def:ord-index). Baby steps and giant steps find it in about $2\sqrt{n}$ products (@alg:ord-bsgs), and the method of Pohlig and Hellman reduces it to the prime factors of $n$ (@prop:eccr-pohlig-hellman). Chapter 6 asks which of these methods can be improved.

**Cyclic groups.** In a finite group the order of a subgroup divides the order of the group (@thm:cos-lagrange). A cyclic group of order $n$ has exactly one subgroup for each divisor of $n$ (@thm:cos-cyclic-subgroups). So in a group of prime order every element but the neutral one is a generator, and Chapters 6, 8 and 9 use such groups.

## Used from Chapter 7 on

**The group of a curve.** T4 defined the group of the points of an elliptic curve (@def:glaw-group, @thm:glaw-group-law) with its formulas (@prop:glaw-formulas). Over $\mathbb{F}_q$ the number of points is within $2\sqrt{q}$ of $q + 1$ (@thm:ecff-hasse), and the group is a product of at most two cyclic groups (@thm:ecff-structure). A curve is supersingular when $p$ divides the trace of Frobenius (@def:ecff-supersingular). Chapter 7 chooses its curves by these facts.

**Logarithms and signatures on curves.** T4 defined the discrete logarithm problem on a curve (@def:eccr-dlp), the exchange (@def:eccr-ecdh), the ladder (@alg:eccr-ladder) and the signatures of ECDSA (@def:eccr-ecdsa, @prop:eccr-ecdsa-correct). A nonce used for two different messages gives the key away (@prop:eccr-nonce-reuse). Chapters 7 and 8 start from these, and Chapter 10 needs only a few known bits of each nonce.

**The kernel of reduction.** Take a curve with integer coefficients. Its rational points with the prime $p$ in the denominators of the coordinates form a group together with $O$, and $t = x/y$ is close to additive on it (@lem:tors-denominators, @thm:tors-filtration). Chapter 7 uses the $p$-adic form to break anomalous curves.

**Isogenies and the Weil pairing.** An isogeny is a map of curves that respects the groups (@def:isog-isogeny). Vélu's formulas give one with any finite kernel (@thm:isog-velu), and each has a dual (@thm:isog-dual). When the characteristic does not divide $n$, the Weil pairing sends two points of order dividing $n$ to an $n$-th root of 1, and it is bilinear (@def:isog-weil-pairing, @thm:isog-weil-properties). Miller's algorithm computes it (@alg:isog-miller). Chapter 7 attacks with the pairing and then builds with it.

## Used from Chapter 9 on

**Graphs.** D1 defined isomorphisms of graphs (@def:graph-isomorphism), colorings (@def:coloring) and the Petersen graph (@def:graph-petersen). The first zero-knowledge proofs of Chapter 9 are about them.

## Used from Chapter 10 on

**Subgroups of $\mathbb{Z}^n$.** The rows of a matrix of integers form a basis of $\mathbb{Z}^n$ exactly when its determinant is $\pm 1$ (@prop:fab-unimodular). When $\det A \ne 0$, the index of the subgroup spanned by the rows is $|\det A|$ (@prop:fab-index-det).

**Orthogonal vectors and volume.** The Gram-Schmidt process makes a basis orthogonal, one vector at a time (@alg:gram-schmidt, @thm:gram-schmidt). The absolute value of a determinant is the volume of the parallelepiped that the rows span (@thm:det-volume). Chapter 10 builds the LLL algorithm on both.

**The normal law and the theta function.** P1 studied the normal distribution (@def:normal-law). N5 defined the theta function $\sum_n e^{-\pi n^2 t}$ and stated its functional equation, which N8 proves (@def:gz-theta, @prop:gz-theta). Chapter 10 puts a normal law on a lattice, and the equation says how smooth it is on $\mathbb{Z}$.

## Used from Chapter 11 on

**Quotient rings and cyclotomic polynomials.** A4 built the quotient of a ring by an ideal (@def:rquo-quotient-ring) and added a root of an irreducible polynomial to a field (@thm:rquo-adjoin-root). For $n$ a power of 2, $X^n + 1$ is the cyclotomic polynomial $\Phi_{2n}$ (@def:cycl-cyclotomic-polynomial). It is irreducible over $\mathbb{Q}$ (@thm:cycl-irreducible), and A5 found its factors modulo a prime that does not divide the index $2n$ (@thm:cycl-mod-q). Chapter 11 works in the ring $\mathbb{Z}_q[X]/(X^n + 1)$.

**The discrete Fourier transform.** A2 defined the transform over $\mathbb{C}$ (@def:cip-dft, @prop:cip-dft-unitary). Chapter 11 uses its twin over a finite field.

**Rejection sampling.** A sampler draws from one law, and it keeps or rejects each draw so that the kept ones have another law (@def:rejection-sampler, @thm:rejection-correct). The signatures of Chapter 11 reject answers that would show the key.

## The running systems

Five small systems run through the book.

- **The RSA key** with $N = 1019 \cdot 1013 = 1032247$ and $e = 3$. Here $\lambda_C(N) = 515108$, and the secret exponent is $d = 171703$. The text 2024 becomes $2024^3 \bmod N = 461920$. Chapters 5 and 8 use the modulus.
- **The group of order 1019** modulo $P = 2039 = 2 \cdot 1019 + 1$, with the generator $g = 4$. The secrets 123 and 456 have the public values 572 and 1777 and the shared value 348. Chapters 6, 8 and 9 use it.
- **Three curves over $\mathbb{F}_{1019}$.** The curve $y^2 = x^3 - 3x + 41$ has 1021 points, a prime number. The curve $y^2 = x^3 + x$ has 1020 points and is supersingular. The curve $y^2 = x^3 + 5x + 33$ has 1019 points and is anomalous. Chapters 7, 8 and 10 use them.
- **The lattice** with the good basis $(4, 1), (1, 3)$ and the bad basis $(23, 14), (37, 23)$. Its determinant is 11, and its shortest nonzero vector is $(1, 3)$, of length $\sqrt{10} = 3.162278$. Chapter 10 uses it.
- **A small case of Regev's scheme** with the dimension $n = 4$, the modulus $q = 521$ and $m = 80$ equations, with errors in $\{-1, 0, 1\}$. The sum of 80 errors is at most 80, and decryption is correct when the sum is below $q/4 = 130.25$. Chapter 10 uses it.
