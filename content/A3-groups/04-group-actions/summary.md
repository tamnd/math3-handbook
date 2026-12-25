---
title: Summary
---

- An action of a group $G$ on a set $X$ is a rule $g \cdot x$ with $e \cdot x = x$ and $g \cdot (h \cdot x) = (gh) \cdot x$ (@def:act-action). An action is the same as a homomorphism $G \to S_X$, and it is faithful when this homomorphism is one to one.
- The orbits $G \cdot x$ form a partition of $X$. The stabilizer $G_x$ is a subgroup, and $G_{g \cdot x} = g G_x g^{-1}$. An action with one orbit is transitive.
- Orbit-stabilizer theorem: $|G \cdot x| = [G : G_x]$, so $|G| = |G \cdot x| \cdot |G_x|$ (@thm:act-orbit-stabilizer). The cube has $6 \cdot 4 = 24$ rotations, and they act on the four diagonals as $S_4$.
- Cayley's theorem: every group of order $n$ is a subgroup of $S_n$, through the action on itself by left multiplication. The action on the cosets of a subgroup of index $n$ gives a homomorphism to $S_n$, and so a subgroup whose index is the smallest prime that divides $|G|$ is normal.
- Under conjugation the orbits are the conjugacy classes, with $|\operatorname{cl}(x)| = [G : C_G(x)]$, and a subgroup $H$ has $[G : N_G(H)]$ conjugates. The class equation is $|G| = |Z(G)| + \sum [G : C_G(x_i)]$.
- A $p$-group acting on $X$ has $|X| \equiv |X^P| \pmod p$. So a $p$-group other than $\{e\}$ has a center other than $\{e\}$, and every group of order $p^2$ is abelian.
- Burnside's lemma: the number of orbits is the average number of fixed points (@thm:act-burnside). It counts 6 shadings of a 2 by 2 grid, 14 necklaces of six beads in two colours and 10 two-colourings of the faces of a cube.
- Cauchy's theorem: if a prime $p$ divides $|G|$, then $G$ has an element of order $p$ (@thm:act-cauchy). The proof lets $\mathbb{Z}/p$ turn the $p$-tuples with product $e$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G \cdot x$ | the orbit of $x$ | @sec:act-orbits |
| $G_x$ | the stabilizer of $x$ | @sec:act-orbits |
| $X^g$ | the points fixed by $g$ | @sec:act-orbits |
| $X^G$ | the points fixed by every element of $G$ | @sec:act-orbits |
| $\operatorname{cl}(x)$ | the conjugacy class of $x$ | @sec:act-class-equation |
| $C_G(x)$ | the centralizer of $x$ | @sec:act-class-equation |
| $N_G(H)$ | the normalizer of the subgroup $H$ | @sec:act-class-equation |
