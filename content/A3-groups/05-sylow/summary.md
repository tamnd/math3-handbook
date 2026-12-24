---
title: Summary
---

- Let $|G| = p^k m$ with $p \nmid m$. A Sylow $p$-subgroup is a subgroup of order $p^k$, and $n_p$ is the number of them (@def:syl-sylow-subgroup, @def:syl-number).
- The binomial coefficient $\binom{p^k m}{p^k}$ is congruent to $m$ modulo $p$ (@lem:syl-binomial-mod-p), from $(1 + x)^{p} \equiv 1 + x^{p}$.
- First theorem: a Sylow $p$-subgroup exists (@thm:syl-first). Wielandt's proof lets $G$ act on its subsets of size $p^k$ and takes the stabilizer of a set in an orbit of size prime to $p$.
- Second theorem: every $p$-subgroup lies in a conjugate of a given Sylow $p$-subgroup, so all Sylow $p$-subgroups are conjugate (@thm:syl-second).
- Third theorem: $n_p = [G : N_G(P)]$, $n_p$ divides $m$, and $n_p \equiv 1 \pmod p$ (@thm:syl-third). A Sylow subgroup is normal exactly when $n_p = 1$.
- $|\mathrm{GL}_n(\mathbb{F}_p)| = \prod_{i=0}^{n-1} (p^n - p^i)$, and the upper unitriangular matrices form a Sylow $p$-subgroup $U_n(\mathbb{F}_p)$ of order $p^{n(n-1)/2}$.
- If $p < q$ and $p \nmid q - 1$, every group of order $pq$ is cyclic. No group whose order is less than 60 and not a prime is simple; the proofs count Sylow subgroups and their elements, or act on the Sylow subgroups.
- Frattini argument: if $H$ is normal in $G$ and $P$ is a Sylow subgroup of $H$, then $G = H \, N_G(P)$. The normalizer of a Sylow subgroup is its own normalizer.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Syl}_p(G)$ | the set of the Sylow $p$-subgroups of $G$ | @sec:syl-question |
| $n_p$ | the number of Sylow $p$-subgroups | @sec:syl-question |
| $U_n(\mathbb{F})$ | the upper unitriangular $n$ by $n$ matrices over $\mathbb{F}$ | @sec:syl-matrix |
