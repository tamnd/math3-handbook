---
title: Summary
---

- The weights with integer values on all coroots form the weight lattice $\Lambda$, with the fundamental weights as a basis (@prop:hwm-lattice-basis). The index of $Q$ in $\Lambda$ is the determinant of the matrix $(\langle\alpha_i, \alpha_j\rangle)$ (@prop:hwm-index).
- The weights of a module of finite dimension lie in $\Lambda$, and $W$ permutes them with their multiplicities (@prop:hwm-weights-integral). Every orbit in $\Lambda$ has one dominant weight, and @alg:hwm-orbit lists the orbit.
- A highest weight vector is a weight vector that $\mathfrak{n}^+$ kills. A module that it generates has all weights $\leq \lambda$, weight spaces of finite dimension, and one maximal submodule (@thm:hwm-structure).
- The Verma module $M(\lambda)$ has the basis $y^av_\lambda$ (@prop:hwm-verma-free), and it maps onto every highest weight module of highest weight $\lambda$ (@prop:hwm-verma-universal). Its multiplicities are the numbers $p(\lambda - \mu)$ (@cor:hwm-verma-dims, @alg:hwm-verma-dims).
- For each $\lambda \in H^*$ there is, up to isomorphism, exactly one irreducible module $L(\lambda)$ of highest weight $\lambda$ (@thm:hwm-classification).
- $\dim L(\lambda)$ is finite if and only if $\lambda$ is dominant (@thm:hwm-dominant-finite). The modules $L(\lambda)$ with $\lambda \in \Lambda^+$ are, up to isomorphism, all irreducible modules of finite dimension (@cor:hwm-finite-classification).
- The weights of $L(\lambda)$ for $\lambda \in \Lambda^+$ are the orbits of the dominant $\mu \leq \lambda$ (@prop:hwm-weight-set, @alg:hwm-dominant).
- For $\mathfrak{sl}_n$, $L(\omega_k) \cong \Lambda^k\mathbb{C}^n$ (@prop:hwm-sl-n-fundamental). The dual of $L(\lambda)$ is $L(-w_0\lambda)$ (@prop:hwm-dual).
- For $\mathfrak{sl}_2$, $M(\lambda)$ is irreducible unless $\lambda$ is an integer $\geq 0$ (@prop:hwm-sl2-verma). In general, homomorphisms between Verma modules are injective (@prop:hwm-verma-injective), and the chains $\mu \preceq \lambda$ decide which ones exist (@sec:hwm-limits).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V_\mu$ | the weight space of $\mu$ in the module $V$ | @sec:hwm-highest |
| $\mathfrak{n}^+$, $\mathfrak{n}^-$ | the sum of the root spaces of the positive roots, and of the negative roots | @sec:hwm-highest |
| $\mu \leq \lambda$ | $\lambda - \mu$ is a sum of simple roots | @sec:hwm-highest |
| $\Lambda$ | the weight lattice | @sec:hwm-weights |
| $\omega_i$ | the fundamental weight with value 1 on the coroot of $\alpha_i$ and 0 on those of the other simple roots | @sec:hwm-weights |
| $\Lambda^+$ | the set of the dominant weights | @sec:hwm-weights |
| $M(\lambda)$, $v_\lambda$ | the Verma module of $\lambda$ and its generator | @sec:hwm-verma |
| $p(\gamma)$ | the Kostant partition function | @sec:hwm-verma |
| $N(\lambda)$, $L(\lambda)$ | the largest proper submodule of $M(\lambda)$, and the irreducible quotient | @sec:hwm-verma |
| $L(a, b)$ | the module $L(\lambda)$ for the weight $a \omega_1 + b \omega_2$ in rank two | @sec:hwm-examples |
| $\rho$ | half the sum of the positive roots | @sec:hwm-limits |
| $\mu \preceq \lambda$ | a chain of steps leads from $\lambda$ down to $\mu$ | @sec:hwm-limits |
