---
title: Summary
---

- The torus and $S^1 \vee S^1 \vee S^2$ have the same groups, and so do $\mathbb{C}P^2$ and $S^2 \vee S^4$. Products of cochains tell them apart (@sec:cup-examples).
- The cup product of a $p$-cochain and a $q$-cochain multiplies the value of the first on the front $p$-face by the value of the second on the back $q$-face. It satisfies the Leibniz formula, so it passes to cohomology (@def:cup-cup, @prop:cup-leibniz).
- The cohomology ring $H^*(X; R)$ is associative with a unit, natural for maps, computable on a Delta complex, and graded commutative: $a b = (-1)^{p q} b a$. The proof reverses the vertices of each simplex (@def:cup-ring, @thm:cup-properties, @thm:cup-commutative). Relative classes have products in $H^*(X, A \cup B; R)$ (@eq:cup-relative).
- On the torus $\alpha \beta = \gamma = - \beta \alpha$ and the squares vanish. On $M_g$ the matrix of the product on $H^1$ has $g$ blocks. Modulo $2$ the class of degree $1$ of $\mathbb{R}P^2$ has a square that is not $0$, and so does a class of the Klein bottle (@prop:cup-torus, @prop:cup-surfaces, @ex:cup-rp2, @ex:cup-klein).
- In a wedge sum, products of classes from different summands vanish. So the torus is not homotopy equivalent to $S^1 \vee S^1 \vee S^2$ (@prop:cup-wedge, @prop:cup-torus-not-wedge). Two algorithms compute the products and the matrix on $H^1$ (@alg:cup-aw, @alg:cup-table).
- The cross product $a \times b = p_1^* a \smile p_2^* b$ gives the Künneth formula $H^*(X; R) \otimes_R H^*(Y; R) \cong H^*(X \times Y; R)$ when the groups of $Y$ are free of finite rank. So $H^*(T^n)$ is an exterior algebra (@def:cup-cross, @thm:cup-kunneth, @prop:cup-tn).
- The rings $H^*(\mathbb{R}P^n; \mathbb{Z}/2)$ and $H^*(\mathbb{C}P^n)$ are truncated polynomial rings. The proof uses two linear subspaces that meet in one point (@thm:cup-projective, @lem:cup-local).
- An odd map $S^n \to S^{n-1}$ would induce a ring map that kills $\alpha^n$. So there is none, and each map $S^n \to \mathbb{R}^n$ takes the same value at two antipodal points. One hyperplane halves $n$ sets in $\mathbb{R}^n$ (@thm:cup-borsuk-ulam, @cor:cup-ham-sandwich).
- The Hopf invariant of $f \colon S^{2n-1} \to S^n$ is the square of the class of degree $n$ in the space $C_f$. The map of Hopf has $C_h = \mathbb{C}P^2$ and the invariant $\pm 1$, so it is not nullhomotopic. By Adams, the invariant $\pm 1$ occurs only for $n = 2$, $4$, $8$ (@def:cup-hopf-invariant, @thm:cup-hopf-map, @thm:cup-adams).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varphi \smile \psi$ | the cup product of two cochains or of two classes | @sec:cup-product |
| $a \times b$ | the cross product of classes of $X$ and $Y$, a class of $X \times Y$ | @sec:cup-kunneth |
| $H(f)$ | the Hopf invariant of a map $f \colon S^{2n-1} \to S^n$ | @sec:cup-hopf |
