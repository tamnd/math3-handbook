---
title: Poisson brackets on a manifold
---

The bracket $\{f, g\} = \omega(X_f, X_g)$ is a function on $M$ for any two smooth functions $f$ and $g$. It measures how $f$ changes along the flow of $g$, since $\{f, g\} = df(X_g) = X_g f$. Now $(M, \omega)$ is any symplectic manifold, and the functions need no compact support.

::: proposition prop:hflw-bracket-rules (Rules for the bracket) {lean="none: Mathlib has no symplectic manifolds and no Poisson bracket of functions"}
For smooth functions $f, g, k$ on $M$ and a symplectomorphism $\psi$ of $M$:

1. the bracket is bilinear over $\mathbb{R}$ and $\{g, f\} = -\{f, g\}$;
2. $\{fg, k\} = f\{g, k\} + \{f, k\}g$ (the rule of Leibniz);
3. $\{f, \{g, k\}\} + \{g, \{k, f\}\} + \{k, \{f, g\}\} = 0$ (Jacobi's identity);
4. $[X_f, X_g] = -X_{\{f, g\}}$;
5. $\{f \circ \psi, g \circ \psi\} = \{f, g\} \circ \psi$;
6. in a Darboux chart $\{f, g\} = \sum_i \bigl( \frac{\partial f}{\partial q_i}\frac{\partial g}{\partial p_i} - \frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q_i} \bigr)$.
:::

::: proof
Rule 1 holds because $\omega$ is bilinear and skew, and rule 2 because $X_k$ is a derivation. Rule 4 is @prop:hflw-commutator with $\omega(X_g, X_f) = -\{f, g\}$. In a Darboux chart $X_g$ has the components $\partial g/\partial p_i$ and $-\partial g/\partial q_i$, and this gives rule 6. For rule 5, let $v$ be a tangent vector of $M$. Since $\psi$ keeps $\omega$, we have $\omega(d\psi X_{f \circ \psi}, d\psi v) = \omega(X_{f \circ \psi}, v) = df(d\psi v)$. So $\psi$ carries $X_{f \circ \psi}$ to $X_f$, and in the same way $X_{g \circ \psi}$ to $X_g$. For rule 3 we apply both sides of rule 4 to $k$. On the left side
$$ [X_f, X_g]k = X_f\{k, g\} - X_g\{k, f\} = \{\{k, g\}, f\} - \{\{k, f\}, g\} . $$
On the right side $-X_{\{f, g\}}k = -\{k, \{f, g\}\}$. By rule 1 the difference of the two sides is the sum in rule 3.
:::

By @thm:darb-darboux each point has a Darboux chart. So rules 2 and 3 can also be read off from the calculation of C8 on $\mathbb{R}^{2n}$. The proof above uses no coordinates. It shows that Jacobi's identity is the statement on brackets of fields, seen on functions.

## When flows commute

::: proposition prop:hflw-commuting (Constant functions and commuting flows) {lean="none: Mathlib has no symplectic manifolds and no commuting theorem for flows on manifolds"}
Let $f$ and $g$ be smooth functions on $M$.

1. $f$ is constant along each solution of the flow of $g$ exactly if $\{f, g\} = 0$.
2. Let $X_f$ and $X_g$ be complete. Then $\varphi_f^s \circ \varphi_g^t = \varphi_g^t \circ \varphi_f^s$ for all $s, t \in \mathbb{R}$ exactly if $\{f, g\}$ is locally constant.
:::

::: proof
The derivative of $f$ along a solution of the flow of $g$ is $\{f, g\}$, and a solution starts at each point. This is part 1. By @thm:vff-commuting-flows the flows commute exactly if $[X_f, X_g] = 0$. By rule 4 this says $X_{\{f, g\}} = 0$, that is, $d\{f, g\} = 0$.
:::

The two conditions are different. If $\{f, g\}$ is a constant $c \ne 0$, the flows commute, but $f$ grows along the flow of $g$ with the speed $c$.

::: example ex:hflw-translations (Two translations of the plane)
For $a \in \mathbb{R}^{2n}$ let $\ell_a(z) = \omega_0(a, z)$. Then $\omega_0(a, \cdot) = d\ell_a$, so the flow of $\ell_a$ is the translation $z \mapsto z + ta$. For two vectors
$$ \{\ell_a, \ell_b\} = \omega_0(a, b) . $$ {#eq:hflw-linear-bracket}
The translations commute, and the bracket is a constant. It is $0$ only if $\omega_0(a, b) = 0$. For $n = 1$ the constant is the oriented area of the parallelogram of $a$ and $b$.

The maps have forgotten this area, but a larger space keeps it. On $\mathbb{R}^{2n} \times \mathbb{R}$ let $T_a(z, s) = \bigl( z + a, s + \frac12\omega_0(a, z) \bigr)$. A calculation gives
$$ T_aT_b(z, s) = \bigl( z + a + b,\; s + \tfrac12\omega_0(a, z) + \tfrac12\omega_0(b, z) + \tfrac12\omega_0(a, b) \bigr) . $$
So $T_aT_bT_a^{-1}T_b^{-1}$ is the shift of $s$ by $\omega_0(a, b)$. These lifts do not commute, and the commutator is the bracket. Section 5.7 in Chapter 5 uses them for a group that acts in place of the translations.
:::

## Closed manifolds

::: proposition prop:hflw-bracket-integral (The integral of a bracket) {lean="none: Mathlib has no integration of differential forms on manifolds"}
Let $M$ be a closed symplectic manifold of dimension $2n$. Then
$$ \int_M \{f, g\}\,\omega^n = 0 $$ {#eq:hflw-bracket-integral}
for all smooth functions $f$ and $g$. If $\{f, g\}$ is locally constant, then it is $0$.
:::

::: proof
The flow of $X_g$ keeps $\omega^n$. So by the product rule and Cartan's formula
$$ \{f, g\}\,\omega^n = L_{X_g}(f\omega^n) = d\bigl( i_{X_g}(f\omega^n) \bigr) . $$
The integral of an exact form over a closed oriented manifold is $0$ (@prop:stk-exact-zero). The same holds for each component of $M$, and $\omega^n$ has a positive integral over each component. So a locally constant bracket is $0$.
:::

So on a closed manifold no two functions satisfy $\{f, g\} = 1$, although each Darboux chart has the functions $q_1$ and $p_1$ with this bracket. The two flows of functions $f$ and $g$ commute on a closed manifold exactly if $f$ is constant along the flow of $g$. On the torus the constant fields $\partial_x$ and $\partial_y$ commute and $\omega(\partial_x, \partial_y) = 1$. They are not Hamiltonian, so there is no contradiction.

The proposition also gives a good choice of the constant in $H$. Let $M$ be closed and connected, and let $C^\infty_0(M)$ be the space of the smooth functions with $\int_M f\,\omega^n = 0$. By @eq:hflw-bracket-integral it is closed under the bracket, so it is a [[lie-algebra|Lie algebra]]. Each function is the sum of a constant and a function in this space, in exactly one way. So the map
$$ C^\infty_0(M) \to \{ \text{Hamiltonian fields} \} , \qquad f \mapsto -X_f , $$ {#eq:hflw-normalized}
is one to one and onto. By rule 4 it is an isomorphism of Lie algebras: $[-X_f, -X_g] = -X_{\{f, g\}}$. The sign in the map comes from our convention, and it cannot be dropped. In this sense $C^\infty_0(M)$ is the Lie algebra of the group $\operatorname{Ham}(M)$. This is a guide and not a definition here, because the group is not a manifold of finite dimension.

::: check chk:hflw-bracket
1. Compute $\{\frac12|z|^2, q\}$ and $\{\frac12|z|^2, p\}$ on $\mathbb{R}^2$, and describe the flows.
2. Let $\{f, g\} = 0$ and $\{f, k\} = 0$. Show that $\{f, \{g, k\}\} = 0$.
3. Which function in $C^\infty_0(S^2)$ has the same field as $h^2$ for the height $h$?
:::
