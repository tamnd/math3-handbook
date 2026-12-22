---
title: "Link: the periods of an elliptic curve"
---

This section is for readers of T4. The rest of the volume does not use it.

## The elliptic logarithm is an Abel-Jacobi map {#sec:ajac-link-t4-periods link=T4}

Let $E$ be an elliptic curve over $\mathbb{C}$ with the point $O$ at infinity and the invariant differential $\omega$. In the lattice form it is $Y^2 = 4X^3 - g_2 X - g_3$ with $\omega = dX/Y$. As in @ex:ajac-cubic, $E(\mathbb{C})$ is a compact Riemann surface of genus $1$, and $\omega$ is a basis of its holomorphic differentials.

*The periods.* T4 defines the set $\Lambda_E$ with closed paths in $E(\mathbb{C})$ that avoid four points (@def:ctor-periods). A closed path on a surface can be moved away from finitely many points by a homotopy inside small discs, and this does not change the integral of a holomorphic differential. So $\Lambda_E$ is the period lattice $\Lambda$ of this chapter, and $\mathbb{C}/\Lambda_E$ is the Jacobian of $E(\mathbb{C})$. A period matrix is $\tau = \omega_2/\omega_1$ for a basis $\omega_1, \omega_2$ of $\Lambda_E$ with $\operatorname{Im} \tau > 0$.

*The map.* With the base point $O$ the map $A(P) = \int_O^P \omega$ is the Abel-Jacobi map. It is the inverse of the parametrization by $\wp$ and $\wp'$. On the real points it is the elliptic logarithm of @sec:ctor-real.

*The group law.* Let a line meet $E$ in $P$, $Q$ and $R$, and let $\ell$ be the quotient of its equation by the equation of the line at infinity. If the line does not go through $O$, then $\operatorname{div} \ell = P + Q + R - 3O$, and @thm:ajac-abel gives $A(P) + A(Q) + A(R) = 0$. So $A$ turns the rule for three points on a line into addition in $\mathbb{C}/\Lambda_E$. By @thm:ajac-embedding it is an injective map. This is a second proof that the chord and tangent rule is associative over $\mathbb{C}$.

*Maps.* Let $f \colon E \to E'$ be a holomorphic map of elliptic curves with $f(O) = O'$. Then $f^* \omega' = \alpha \omega$ for some $\alpha \in \mathbb{C}$, since $\Omega(E)$ has dimension $1$. Integration along a path from $O$ to $P$ gives
$$ A'(f(P)) = \alpha \, A(P) . $$ {#eq:ajac-link-maps}
So $f$ is multiplication by $\alpha$ on the Jacobians, as @thm:ctor-maps says, and it respects the group laws.
