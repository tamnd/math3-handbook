---
title: Symplectic fields and Hamiltonian fields
---

Let $(M, \omega)$ be a symplectic manifold. The field $X_H$ of a function keeps the form. The opening shows that other fields do this too.

::: definition def:hflw-symplectic-field (Symplectic field) {lean="none: Mathlib has no Lie derivative of differential forms on manifolds"}
A **symplectic vector field** is a smooth vector field $X$ on $M$ with $L_X\omega = 0$. It is a [[hamiltonian-vector-field|Hamiltonian field]] if $i_X\omega = dH$ for a smooth function $H$ on $M$.
:::

By @thm:tlie-invariance the condition $L_X\omega = 0$ says that the flow of $X$ keeps $\omega$, where it is defined. Since $\omega$ is closed, Cartan's formula gives $L_X\omega = d(i_X\omega)$. So
$$ X \text{ is symplectic} \iff i_X\omega \text{ is closed} , \qquad X \text{ is Hamiltonian} \iff i_X\omega \text{ is exact} . $$ {#eq:hflw-closed-exact}
The form $\omega$ is nondegenerate, so $X \mapsto i_X\omega$ is a linear isomorphism from vector fields to $1$-forms. It takes the symplectic fields onto the closed forms and the Hamiltonian fields onto the exact forms. On a small ball each closed $1$-form is exact (@thm:drc-poincare-lemma). So each symplectic field is Hamiltonian near each point, and the difference is global.

::: proposition prop:hflw-exact-sequence (Fields and cohomology) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Let $\mathfrak{X}(M, \omega)$ be the space of the symplectic fields. In the sequence
$$ 0 \to H^0(M) \to C^\infty(M) \to \mathfrak{X}(M, \omega) \to H^1(M) \to 0 $$ {#eq:hflw-exact-sequence}
let the maps be the inclusion of the locally constant functions, $H \mapsto X_H$, and $X \mapsto [i_X\omega]$. Then the image of each map is the kernel of the next one. So the symplectic fields modulo the Hamiltonian ones are isomorphic to $H^1(M)$.
:::

::: proof
The inclusion is one to one. We have $X_H = 0$ exactly if $dH = 0$, that is, if $H$ is locally constant (@prop:drc-h0). The class $[i_X\omega]$ is $0$ exactly if $i_X\omega$ is exact, that is, if $X = X_H$ for some $H$. A class in $H^1(M)$ contains a closed form $\alpha$, and $\alpha = i_X\omega$ for a unique field $X$, which is symplectic by @eq:hflw-closed-exact.
:::

If $H^1(M) = 0$, for example on $\mathbb{R}^{2n}$ and on $S^2$, then each symplectic field is Hamiltonian.

::: example ex:hflw-torus-fields (Constant fields on the torus)
On $T^2$ with $\omega = dx \wedge dy$ let $X = a\,\partial_x + b\,\partial_y$. Then $i_X\omega = a\,dy - b\,dx$. This form is closed, and its integral over the loop $s \mapsto (0, s)$ is $a$, over the loop $s \mapsto (s, 0)$ it is $-b$. The integral of an exact form over a loop is $0$. So $X$ is Hamiltonian only if $a = b = 0$. By @prop:drc-torus the classes $[dx]$ and $[dy]$ are a basis of $H^1(T^2)$. So each symplectic field on $T^2$ is a constant field plus the field of a function, in exactly one way.
:::

## The bracket of two symplectic fields

::: proposition prop:hflw-commutator (Brackets are Hamiltonian) {lean="none: Mathlib has no Lie derivative of differential forms on manifolds"}
Let $X$ and $Y$ be symplectic fields on $M$. Then
$$ i_{[X, Y]}\omega = d\bigl( \omega(Y, X) \bigr) . $$ {#eq:hflw-commutator}
So $[X, Y]$ is the Hamiltonian field of the function $\omega(Y, X)$.
:::

::: proof
Let $Z$ be a vector field. By @eq:tlie-lie-formula for the field $X$ and the form $\omega$, with $L_X\omega = 0$,
$$ \omega([X, Y], Z) = X\bigl( \omega(Y, Z) \bigr) - \omega(Y, [X, Z]) . $$
By the same formula for the $1$-form $i_Y\omega$, the right side is $(L_X(i_Y\omega))(Z)$. Since $i_Y\omega$ is closed, Cartan's formula gives $L_X(i_Y\omega) = d(i_X i_Y\omega) = d(\omega(Y, X))$.
:::

For $X = X_f$ and $Y = X_g$ the function is $\omega(X_g, X_f) = -\{f, g\}$. So $[X_f, X_g] = -X_{\{f, g\}}$, as in @prop:cano-bracket-fields. On $\mathbb{R}^2$ with $f = q$ and $g = \frac12p^2$ we can see the sign. Here $X_f = -\partial_p$ and $X_g = p\,\partial_q$, so $[X_f, X_g] = -\partial_q$. And $\{f, g\} = p$ has the field $\partial_q$.

The proposition says more than this formula, because $X$ and $Y$ need not have functions. On the torus the function $\omega(Y, X)$ of two constant fields is constant, and their bracket is $0$. In general the symplectic fields are a Lie algebra, and the bracket sends each pair into the subspace of the Hamiltonian fields. So the bracket on the quotient is $0$, and the quotient $H^1(M)$ carries nothing but a vector space structure. This is a first sign that the missing information is a class which adds up along a path. @sec:hflw-flux makes this precise.

::: check chk:hflw-fields
1. For which functions $u$ on $T^2$ is $u(x, y)\,\partial_x$ a symplectic field? For which of them is it Hamiltonian?
2. On $\mathbb{R}^2 \setminus \{ 0 \}$ let $X = z/|z|^2$ be the radial field. Show that it is symplectic and not Hamiltonian.
3. Let $M$ have three components. What is the dimension of the kernel of $H \mapsto X_H$?
:::
