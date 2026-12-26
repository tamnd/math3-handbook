---
title: Summary
---

- In the exchange, Alice sends $g^a$, Bob sends $g^b$, and both compute $g^{ab}$. An adversary who replaces both messages by $g^e$ shares a key with each party, and neither party can see it (@prop:dlgc-man-in-the-middle). Authentication is the cure.
- The three problems are the discrete logarithm, the computational problem (@def:dlgc-cdh) and the decisional problem (@def:dlgc-ddh). Each is at least as easy as the one before (@prop:dlgc-order). In $(\mathbb{Z}/p\mathbb{Z})^\times$ the Legendre symbol solves the decisional problem with advantage $\frac12$ (@prop:dlgc-ddh-fails), so the chapter works in groups of prime order.
- A random map multiplies the defect $z - xy$ of a triple by a uniform $w$ (@lem:dlgc-randomize). So a distinguisher with advantage $\varepsilon$ decides every triple with $O(\log(1/\delta)/\varepsilon^2)$ calls (@thm:dlgc-self-reduction).
- ElGamal encryption sends $(g^r, m h^r)$ (@def:dlgc-elgamal). It is CPA-secure exactly when the decisional problem is hard (@thm:dlgc-elgamal). It is malleable, so it fails under chosen ciphertexts. With a random oracle, hashed ElGamal needs only the computational problem (@prop:dlgc-hashed-elgamal).
- The light scheme of Cramer and Shoup adds a test that only the key owner can run. It is secure against queries before the challenge, with $\mathrm{Adv} \le \mathrm{Adv}_{\mathrm{DDH}} + (Q + 1)/q$ (@thm:dlgc-cramer-shoup). With a collision-resistant hash, the full scheme is CCA-secure (@prop:dlgc-cramer-shoup-full).
- The rho method and the kangaroos (@alg:dlgc-kangaroo) use about $\sqrt{q}$ operations. A generic algorithm with $m$ operations wins with probability at most $((m + 2)^2/2 + 1)/q$ (@thm:dlgc-generic-bound).
- Index calculus finds the logarithms of small primes from smooth powers and then any logarithm (@alg:dlgc-index-calculus). Its cost is subexponential in $p$, so $p$ must have thousands of bits while $q$ and curve groups need only twice the security level. One precomputation for $p$ serves all exchanges with this $p$.
- A discrete logarithm is hidden in the period lattice of $f(s, t) = g^s h^{-t}$, and a dual pair gives it (@prop:dlgc-period-lattice). Shor's quantum algorithm finds such pairs in polynomial time (@thm:dlgc-shor).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(\mathbb{G}, q, g)$ | a cyclic group of prime order $q$ with generator $g$, from a group generator $\mathrm{Gen}$ | @sec:dlgc-assumptions |
| $\mathrm{Adv}_{\mathrm{CDH}}$, $\mathrm{Adv}_{\mathrm{DDH}}$ | the advantages for the computational and the decisional problem | @sec:dlgc-assumptions |
| $\left(\frac{y}{p}\right)$ | the Legendre symbol of $y$ modulo $p$ | @sec:dlgc-assumptions |
| $d = z - xy$ | the defect of the triple $(g^x, g^y, g^z)$ | @sec:dlgc-self-reduction |
| $(c_1, c_2)$ | an ElGamal ciphertext | @sec:dlgc-elgamal |
| $(u_1, u_2, e, v)$ | a ciphertext of Cramer and Shoup | @sec:dlgc-cramer-shoup |
| $\sigma$ | an encoding of $\mathbb{Z}/q\mathbb{Z}$ by strings in the generic group model | @sec:dlgc-generic |
| $L_p[\alpha, c]$ | the subexponential function of the cost of index calculus | @sec:dlgc-index-calculus |
| $L$ | the period lattice $\{(s, t) : s \equiv tx \pmod q\}$ | @sec:dlgc-quantum |
