---
title: Summary
---

- A coset of a subspace $W$ is a set $v + W$. Two cosets are equal or disjoint, and $u + W = v + W$ exactly when $u - v \in W$ (@prop:quo-coset-equal). The solution set of a solvable system $Ax = b$ is a coset of $\ker A$.
- The cosets form the quotient space $V/W$, with $(u + W) + (v + W) = (u + v) + W$ and $c(v + W) = cv + W$. These rules do not depend on the representatives. The quotient map $q(v) = v + W$ is linear and onto, with kernel $W$.
- If a basis of $W$ is extended to a basis of $V$, the cosets of the new vectors form a basis of $V/W$. In finite dimension $\dim V/W = \dim V - \dim W$ (@thm:quo-dimension).
- In $F^n/W$ each coset has one normal form, found by reduction against the reduced echelon basis of $W$ (@alg:quo-normal-form).
- A linear map that is zero on $W$ factors through $V/W$ in exactly one way (@thm:quo-universal). The first isomorphism theorem: $V/\ker T \cong \operatorname{im} T$. It gives rank-nullity again.
- The second isomorphism theorem: $U/(U \cap W) \cong (U + W)/W$. The third: $(V/U)/(W/U) \cong V/W$ for $U \subseteq W$. The subspaces of $V/U$ match the subspaces of $V$ that contain $U$.
- The codimension of $W$ is $\dim V/W$. It can be finite in infinite dimension. The multiples of a polynomial $p$ have codimension $\deg p$ in $F[x]$, and the remainder is the normal form.
- A sequence of maps is exact when each image is the next kernel. Every short exact sequence $0 \to U \to V \to W \to 0$ of vector spaces splits, so $\dim V = \dim U + \dim W$. For abelian groups this can fail.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V/W$ | the quotient of a vector space by a subspace | @sec:quo-quotient-space |
| $\operatorname{codim} W$ | the codimension of a subspace | @sec:quo-codimension |
