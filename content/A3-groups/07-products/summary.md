---
title: Summary
---

- The direct product $G \times H$ multiplies pairs place by place, and $(g, h)$ has order $\operatorname{lcm}(|g|, |h|)$ (@prop:sdp-order-lcm). For $\gcd(m, n) = 1$, $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ (@thm:sdp-crt) and $U(mn) \cong U(m) \times U(n)$ (@cor:sdp-units-crt).
- A group is the internal direct product of normal subgroups $H$ and $K$ with $H \cap K = \{e\}$ and $HK = G$, and then $G \cong H \times K$ (@thm:sdp-internal-direct). For example $D_6 \cong S_3 \times \mathbb{Z}/2$ (@prop:sdp-hexagon).
- An action $\varphi \colon H \to \operatorname{Aut}(N)$ gives the semidirect product $N \rtimes_\varphi H$ with $(n_1, h_1)(n_2, h_2) = (n_1 \varphi_{h_1}(n_2), h_1 h_2)$ (@thm:sdp-semidirect-group). A group with a normal subgroup $N$ and a complement $H$ is $N \rtimes H$ with $H$ acting by conjugation (@thm:sdp-internal-semidirect).
- Examples: $D_n \cong \mathbb{Z}/n \rtimes \mathbb{Z}/2$ (@prop:sdp-dihedral), $S_n \cong A_n \rtimes \mathbb{Z}/2$, the affine group $\mathbb{Z}/p \rtimes U(p)$, and the isometries $\mathbb{R}^2 \rtimes \mathrm{O}(2)$ of the plane.
- Twists related by automorphisms of $N$ and $H$ give isomorphic products (@prop:sdp-isomorphic-twists). For primes $p < q$ there is one group of order $pq$ when $p \nmid q - 1$, and two when $p \mid q - 1$ (@prop:sdp-order-pq).
- An extension of $N$ by $Q$ is a group $G$ with $N \trianglelefteq G$ and $G/N \cong Q$. It splits when $N$ has a complement (@def:sdp-split). $\mathbb{Z}/4$ and $Q_8$ do not split (@prop:sdp-q8-non-split). A normal subgroup of order prime to its index always has a complement (@thm:sdp-schur-zassenhaus).
- The wreath product $G \wr H = G^n \rtimes H$ lets $H \leq S_n$ shuffle $n$ copies of $G$ (@def:sdp-wreath). The symmetries of the cube $[-1, 1]^n$ form $\mathbb{Z}/2 \wr S_n$, of order $2^n n!$ (@prop:sdp-hyperoctahedral-order). The cube group of Rubik is the subgroup of index 12 in $(\mathbb{Z}/3 \wr S_8) \times (\mathbb{Z}/2 \wr S_{12})$ cut out by the three invariants.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N \rtimes_\varphi H$ | the semidirect product of $N$ and $H$ by the action $\varphi$ | @sec:sdp-semidirect |
| $G \wr H$ | the wreath product of $G$ by a group $H$ of permutations | @sec:sdp-wreath |
