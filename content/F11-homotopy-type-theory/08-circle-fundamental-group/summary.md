---
title: Summary
---

- The $k$-th homotopy group of a pointed type is the set truncation of its $k$-fold loop type (@def:scir-homotopy-group). It is a group, commutative for $k \ge 2$, and a pointed map gives a homomorphism, with composites going to composites (@lem:scir-loop-shift, @prop:scir-groups). Truncation is needed, since the loop type itself may have higher paths (@pit:scir-truncate). The groups above the level of an $n$-type are trivial, and so are the groups up to the level of an $n$-connected type (@prop:scir-vanishing).
- The powers $p^z$ of a loop obey the laws of exponents (@eq:scir-powers, @lem:scir-powers).
- The universal cover $\mathrm{code}$ is the family over the circle with the fiber $\mathbb{Z}$ and the transport $\mathrm{succ}$ along $\mathrm{loop}$ (@def:scir-cover). Its total space is contractible (@prop:scir-cover-contractible). The swap on $\mathbf{2}$ gives instead a total space that is a circle (@ex:scir-double).
- The loops of the circle are the integers: $\Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}$, with $\mathrm{loop}^z$ for $z$ (@thm:scir-loops). So $\pi_1(S^1) \cong \mathbb{Z}$ as groups, and the higher homotopy groups of the circle are trivial (@cor:scir-circle-groups).
- The winding number of a loop is its code. It sends a product of loops to a sum, and a word in $\mathrm{loop}$ and $\mathrm{loop}^{-1}$ to the end of its walk (@def:scir-winding, @prop:scir-winding). It is defined on paths, and needs no quotient, since the loops of the circle form a set (@pit:scir-wind-classes).
- Each point of the circle has loops equivalent to $\mathbb{Z}$, but not by one family of paths (@lem:scir-loops-everywhere, @pit:scir-conjugation). A map of the circle to itself is a point with a degree (@thm:scir-self-maps), and the classes of maps are the integers (@cor:scir-classes).
- The loops of a bouquet of circles on a type with decidable equality are the reduced words, and its fundamental group is the free group (@thm:scir-bouquet). The same proof with $A \equiv \mathbf{1}$ gives the integers again.
- The proof has the shape of the proof by covering spaces in Volume G5. For an arbitrary set $A$ the fundamental group of the bouquet is still the free group. The book records as an open question whether the bouquet is then a $1$-type. A preprint, not refereed as of December 2026, gives a positive answer (@sec:scir-bouquet, @sec:scir-classical).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda_n(A, a)$ | the path from $\Omega^{n+1}(A, a)$ to $\Omega(\Omega^n(A, a))$ in the type of pointed types | @sec:scir-homotopy-groups |
| $\pi_k(A, a)$ | the $k$-th homotopy group of a pointed type, the set truncation of $\Omega^k(A, a)$ | @sec:scir-homotopy-groups |
| $p^z$ | the power of a loop $p$ to an integer $z$ | @sec:scir-homotopy-groups |
| $z + w$ | the sum of two integers, by recursion on $w$ | @sec:scir-homotopy-groups |
| $\mathrm{code}$ | the universal cover of the circle, the family $P_{(\mathbb{Z}, \mathrm{succ})}$ | @sec:scir-cover |
| $\tau(z)$, $\tau'(z)$ | the paths from a transport in $\mathrm{code}$ along $\mathrm{loop}$ or $\mathrm{loop}^{-1}$ to $\mathrm{succ}(z)$ or $\mathrm{pred}(z)$ | @sec:scir-cover |
| $\mathrm{encode}$, $\mathrm{decode}$ | the maps between $\mathrm{base} = x$ and $\mathrm{code}(x)$ | @sec:scir-encode |
| $\mathrm{wind}(p)$ | the winding number of a loop $p$ of the circle | @sec:scir-winding |
| $\varphi_x$ | the equivalence from $x = x$ to $\mathbb{Z}$ at a point $x$ of the circle | @sec:scir-maps |
| $\deg(f)$ | the degree of a map $f$ of the circle to itself | @sec:scir-maps |
| $m_n$ | the map of the circle that winds $n$ times around | @sec:scir-maps |
| $W_A$, $\mathrm{pt}$, $\ell_a$ | the bouquet of circles on $A$, its point and its loop for $a : A$ | @sec:scir-bouquet |
| $\mathrm{Red}(A)$ | the set of reduced words in the letters $a^{+}$ and $a^{-}$ for $a : A$ | @sec:scir-bouquet |
| $\sigma_x$ | the map that adds the letter $x$ to a reduced word and reduces | @sec:scir-bouquet |
