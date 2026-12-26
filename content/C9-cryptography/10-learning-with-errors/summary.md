---
title: Summary
---

- A lattice is the set of integer combinations of independent vectors (@def:latw-lattice). Two bases of one lattice differ by an integer matrix with determinant $\pm 1$, so $\det L$ is the volume of every cell (@prop:latw-bases). The running lattice $y \equiv 3x \pmod{11}$ has the good basis $(1, 3)$, $(3, -2)$ and the bad basis $(23, 14)$, $(37, 23)$. Its dual has the basis $\frac{1}{11}(3, -1)$, $\frac{1}{11}(2, 3)$ (@def:latw-dual, @ex:latw-dual).
- Minkowski's theorem gives a nonzero lattice vector of length at most $\sqrt n\, (\det L)^{1/n}$ (@cor:latw-shortest). It proves existence and gives no algorithm. SVP, CVP, GapSVP, SIVP and BDD ask for short or close vectors within a factor $\gamma$ (@def:latw-problems).
- LLL reduces a basis in polynomial time. Its first vector is at most $2^{(n-1)/2} \lambda_1(L)$ (@alg:latw-lll, @thm:latw-lll). The nearest plane algorithm finds a lattice point within $\frac12 \sqrt{\sum_i \lvert b_i^* \rvert^2}$ of a target (@prop:latw-babai). With a bad basis both fail.
- Signatures whose nonces are below $K \ll N$ give a lattice with the key in a short vector (@prop:latw-nonce-attack). For the toy curve with $N = 1021$ and $K = 256$, seven signatures give the key in more than 95 percent of the trials (@ex:latw-nonce).
- SIS asks for a short nonzero $z$ with $Az \equiv 0 \pmod q$ (@def:latw-sis). The map $z \mapsto Az \bmod q$ is then a hash function that resists collisions (@prop:latw-ajtai-hash). Ajtai's theorem connects SIS on random matrices to SIVP on every lattice (@thm:latw-ajtai).
- LWE hides $s$ in $b = sA + e \bmod q$ with small errors $e$ (@def:latw-lwe). For a prime $q$ of polynomial size, its search and decision forms are equivalent (@thm:latw-search-decision). The secret may come from the error law (@prop:latw-normal-form). LWE is BDD in the lattice $\Lambda_q(A)$ (@prop:latw-primal).
- Regev's scheme encrypts a bit $\mu$ as $(Ax^{T}, \langle b, x \rangle + \mu \frac{q-1}{2})$ (@def:latw-regev). It decrypts correctly when the noise $E = \langle e, x \rangle$ has $\lvert E \rvert < \frac{q}{4} - \frac12$ (@prop:latw-regev-correct). The leftover hash lemma makes a random subset sum nearly uniform (@lem:latw-leftover-hash). So the scheme is secure under chosen plaintexts when decision LWE is hard (@thm:latw-regev-secure).
- The discrete Gaussian $D_{L + c, s}$ gives each point of a coset the weight $\rho_s(x)$ (@def:latw-discrete-gaussian). By the Poisson formula, once $s \ge \eta_\varepsilon(L)$, every coset has the mass $\rho_s(L + c) = (1 \pm \varepsilon)\, s^n / \det L$ (@prop:latw-poisson, @def:latw-smoothing, @lem:latw-smoothing). For $\mathbb{Z}$ the error is $0.0864$ at $s = 1$ and $6.97 \cdot 10^{-6}$ at $s = 2$.
- With samples of $D_{L, r}$, an LWE solver solves BDD in $L^*$ (@prop:latw-bdd-lwe). A quantum step turns BDD answers into narrower samples (@prop:latw-quantum-step). The iteration ends at short vectors (@alg:latw-iteration). So search LWE with Gaussian errors of width $\alpha q > 2\sqrt n$ is as hard as GapSVP and SIVP within a factor of order $n/\alpha$, for quantum algorithms (@thm:latw-regev-worst-case). Peikert removed the quantum step for GapSVP, with a large modulus (@thm:latw-peikert).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$, $B$ | a lattice and a basis of it, with the basis vectors as the rows of $B$ | @sec:latw-opening |
| $\det L$ | the determinant of a lattice of full rank, $\lvert \det B \rvert$ | @sec:latw-opening |
| $\mathcal{P}(B)$ | the cell $\{ t_1 b_1 + \cdots + t_n b_n : 0 \le t_i < 1 \}$ | @sec:latw-opening |
| $L^*$ | the dual lattice | @sec:latw-opening |
| $\lambda_i(L)$ | the $i$-th successive minimum | @sec:latw-minkowski |
| $\operatorname{dist}(t, L)$ | the least distance from $t$ to a point of $L$ | @sec:latw-minkowski |
| $\mathrm{SVP}_\gamma$, $\mathrm{CVP}_\gamma$, $\mathrm{GapSVP}_\gamma$, $\mathrm{SIVP}_\gamma$ | the lattice problems with the factor $\gamma$ | @sec:latw-minkowski |
| $\mathrm{BDD}_d$ | the bounded distance decoding problem with the distance $d$ | @sec:latw-minkowski |
| $b_i^*$, $\mu_{ij}$ | the Gram-Schmidt vectors and coefficients of a basis | @sec:latw-lll |
| $\delta$ | the parameter of the Lovász condition, here $\frac34$ | @sec:latw-lll |
| $\Lambda_q^{\perp}(A)$ | the lattice $\{ z \in \mathbb{Z}^m : Az \equiv 0 \pmod q \}$ | @sec:latw-sis |
| $\mathrm{SIS}_{n, q, \beta, m}$ | the short integer solution problem | @sec:latw-sis |
| $\chi$ | the law of the errors | @sec:latw-lwe |
| $\mathrm{LWE}_{n, q, \chi, m}$ | learning with errors | @sec:latw-lwe |
| $\Lambda_q(A)$ | the lattice $\{ y \in \mathbb{Z}^m : y \equiv sA \pmod q \}$ | @sec:latw-lwe |
| $(u, v)$ | a ciphertext of Regev's scheme | @sec:latw-regev |
| $\rho_s(x)$, $\rho_s(S)$ | the Gaussian function $e^{-\pi \lvert x \rvert^2 / s^2}$ and its sum over $S$ | @sec:latw-gaussian |
| $D_{L + c, s}$ | the discrete Gaussian on the coset $L + c$ | @sec:latw-gaussian |
| $\eta_\varepsilon(L)$ | the smoothing parameter | @sec:latw-gaussian |
| $\bar\Psi_\alpha$ | the rounded normal error law of width $\alpha q$ | @sec:latw-worst-case |
| $\mathrm{DGS}_\varphi$ | the problem of sampling $D_{L, r}$ for $r > \varphi(L)$ | @sec:latw-worst-case |
