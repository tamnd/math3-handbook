---
title: Strictification
---

We have a strict category $\mathcal{E}(\mathcal{C})$ and a candidate for a functor into it, $A \mapsto A \otimes -$. For a monoid $M$ the map $a \mapsto L_a$ was an isomorphism onto the maps that commute with the right multiplication. What do we get here?

## The theorem

::: theorem thm:mlch-strictification (Strictification)
Let $\mathcal{C}$ be a monoidal category. For an object $A$ and a morphism $f \colon A \to B$ let
$$ \Lambda(A) = (A \otimes - , \, \alpha_{A, -, -}) , \qquad \Lambda(f)_X = f \otimes 1_X . $$
With the maps $\varphi_{A, B} \colon \Lambda(A) \otimes \Lambda(B) \to \Lambda(A \otimes B)$ and $\varphi_0 \colon 1 \to \Lambda(I)$ given at $X$ by
$$ (\varphi_{A, B})_X = \alpha_{A, B, X}^{-1} , \qquad (\varphi_0)_X = \lambda_X^{-1} , $$ {#eq:mlch-lambda-structure}
$\Lambda \colon \mathcal{C} \to \mathcal{E}(\mathcal{C})$ is a monoidal equivalence. In particular, each monoidal category is monoidally equivalent to a strict one.
:::

The plan of the proof has four steps:

1. $\Lambda(A)$ is a module endofunctor, by the pentagon and Kelly's theorem.
2. $\varphi$ and $\varphi_0$ are morphisms of $\mathcal{E}(\mathcal{C})$ and satisfy the rules of a monoidal functor.
3. $\Lambda$ is full and faithful, since a morphism of $\mathcal{E}(\mathcal{C})$ is fixed by its value at $I$.
4. Each $(F, \gamma)$ is isomorphic to $\Lambda(F(I))$.

@fig:mlch-strictify shows the idea of Steps 3 and 4: the value at $I$ leads back to $\mathcal{C}$.

::: figure fig:mlch-strictify {fig=f14-mlch-strictify width=0.95}
The proof as a square of functors, and the same square for one object $A$. The functor $\Lambda$ on top sends $A$ to the multiplication by $A$ from the left. The arrow on the left is the identity, and the arrow on the right takes the value at $I$. The square commutes up to the isomorphism $\rho_A \colon A \otimes I \to A$. The right column is the reason why nothing is lost: an object $(F, \gamma)$ is recovered from $F(I)$, and a morphism $\theta$ from $\theta_I$.
:::

::: proof
*Step 1.* For $F = A \otimes -$ and $\gamma_{X, Y} = \alpha_{A, X, Y}$ the rule @eq:mlch-module-pentagon is
$$ (1_A \otimes \alpha_{X, Y, Z}) \circ \alpha_{A, X \otimes Y, Z} \circ (\alpha_{A, X, Y} \otimes 1_Z) = \alpha_{A, X, Y \otimes Z} \circ \alpha_{A \otimes X, Y, Z} , $$
the pentagon for $A$, $X$, $Y$, $Z$. The rule @eq:mlch-module-unit is $(1_A \otimes \rho_X) \circ \alpha_{A, X, I} = \rho_{A \otimes X}$, the second equation of @thm:mnct-kelly. For $f \colon A \to B$ the rule @eq:mlch-module-morphism is $(f \otimes 1_{X \otimes Y}) \circ \alpha_{A, X, Y} = \alpha_{B, X, Y} \circ ((f \otimes 1_X) \otimes 1_Y)$, the naturality of $\alpha$. So $\Lambda$ is a functor to $\mathcal{E}(\mathcal{C})$.

*Step 2.* We work with the inverse maps $\psi_{A, B} = \varphi_{A, B}^{-1}$ and $\psi_0 = \varphi_0^{-1}$, so
$$ (\psi_{A, B})_X = \alpha_{A, B, X} \colon (A \otimes B) \otimes X \to A \otimes (B \otimes X) , \qquad (\psi_0)_X = \lambda_X \colon I \otimes X \to X . $$
They are natural in $X$, and $\psi_{A, B}$ is natural in $A$ and $B$. Are they morphisms of $\mathcal{E}(\mathcal{C})$? By @eq:mlch-module-product the object $\Lambda(A) \otimes \Lambda(B)$ has the structure map $(1_A \otimes \alpha_{B, X, Y}) \circ \alpha_{A, B \otimes X, Y}$. So the rule @eq:mlch-module-morphism for $\psi_{A, B}$ is
$$ \alpha_{A, B, X \otimes Y} \circ \alpha_{A \otimes B, X, Y} = (1_A \otimes \alpha_{B, X, Y}) \circ \alpha_{A, B \otimes X, Y} \circ (\alpha_{A, B, X} \otimes 1_Y) , $$
the pentagon for $A$, $B$, $X$, $Y$. The rule for $\psi_0$ is $\lambda_{X \otimes Y} \circ \alpha_{I, X, Y} = \lambda_X \otimes 1_Y$, the first equation of @thm:mnct-kelly.

Next we check the equations of @def:mcc-monoidal-functor. All maps in them are isomorphisms and $\mathcal{E}(\mathcal{C})$ is strict, so we may take inverses on both sides. The first equation becomes
$$ (\psi_{A, B} \otimes 1) \circ \psi_{A \otimes B, C} = (1 \otimes \psi_{B, C}) \circ \psi_{A, B \otimes C} \circ \Lambda(\alpha_{A, B, C}) . $$
At $X$ the factor $\psi_{A, B} \otimes 1$ is $\alpha_{A, B, C \otimes X}$, and $1 \otimes \psi_{B, C}$ is $1_A \otimes \alpha_{B, C, X}$, by the formula for $\theta \otimes \kappa$ in @prop:mlch-endofunctors-strict. So the equation at $X$ is
$$ \alpha_{A, B, C \otimes X} \circ \alpha_{A \otimes B, C, X} = (1_A \otimes \alpha_{B, C, X}) \circ \alpha_{A, B \otimes C, X} \circ (\alpha_{A, B, C} \otimes 1_X) , $$
the pentagon for $A$, $B$, $C$, $X$. The two equations for the unit become $(\psi_0 \otimes 1) \circ \psi_{I, A} = \Lambda(\lambda_A)$ and $(1 \otimes \psi_0) \circ \psi_{A, I} = \Lambda(\rho_A)$. At $X$ they are
$$ \lambda_{A \otimes X} \circ \alpha_{I, A, X} = \lambda_A \otimes 1_X , \qquad (1_A \otimes \lambda_X) \circ \alpha_{A, I, X} = \rho_A \otimes 1_X . $$
The first is an equation of @thm:mnct-kelly, and the second is the triangle. So $(\Lambda, \varphi, \varphi_0)$ is a strong monoidal functor.

*Step 3.* Let $f, g \colon A \to B$ with $\Lambda(f) = \Lambda(g)$. Then $f \otimes 1_I = g \otimes 1_I$. The naturality of $\rho$ says $f \circ \rho_A = \rho_B \circ (f \otimes 1_I)$, and $\rho_A$ is an isomorphism. So $f = g$, and $\Lambda$ is faithful. Now let $\theta \colon \Lambda(A) \to \Lambda(B)$ be a morphism of $\mathcal{E}(\mathcal{C})$. Put $f = \rho_B \circ \theta_I \circ \rho_A^{-1}$. By the naturality of $\rho$ again, $\rho_B \circ (f \otimes 1_I) = f \circ \rho_A = \rho_B \circ \theta_I$. So $\Lambda(f)$ and $\theta$ have the same value at $I$. By @lem:mlch-value they are equal, and $\Lambda$ is full.

*Step 4.* Let $(F, \gamma)$ be a module endofunctor. We claim that
$$ \tau_Y = F(\lambda_Y) \circ \gamma_{I, Y} \colon F(I) \otimes Y \to F(I \otimes Y) \to F(Y) $$
is an isomorphism $\Lambda(F(I)) \to (F, \gamma)$. It is a natural isomorphism, and @eq:mlch-module-morphism holds because
$$ \begin{aligned} \tau_{X \otimes Y} \circ \alpha_{F(I), X, Y} &= F(\lambda_{X \otimes Y}) \circ \gamma_{I, X \otimes Y} \circ \alpha_{F(I), X, Y} \\ &= F(\lambda_{X \otimes Y} \circ \alpha_{I, X, Y}) \circ \gamma_{I \otimes X, Y} \circ (\gamma_{I, X} \otimes 1_Y) \\ &= F(\lambda_X \otimes 1_Y) \circ \gamma_{I \otimes X, Y} \circ (\gamma_{I, X} \otimes 1_Y) \\ &= \gamma_{X, Y} \circ ((F(\lambda_X) \circ \gamma_{I, X}) \otimes 1_Y) = \gamma_{X, Y} \circ (\tau_X \otimes 1_Y) . \end{aligned} $$
The steps are @eq:mlch-module-pentagon for $I$, $X$, $Y$, then the first equation of @thm:mnct-kelly, and then the naturality of $\gamma$ for $\lambda_X$.

By Steps 3 and 4 and @thm:eqv-criterion, $\Lambda$ is an equivalence of categories.
:::

The pentagon came three times, each time with the free place $X$ or $Y$ at another position. A strict monoidal category together with a monoidal equivalence from $\mathcal{C}$ is a **strictification** of $\mathcal{C}$. By @thm:mnct-equivalence there is also a monoidal equivalence back to $\mathcal{C}$.

*Size.* If $\mathcal{C}$ is large, its functors are not elements of a class. Then we keep only the products $\Lambda(A_1) \otimes \dots \otimes \Lambda(A_n)$ with $n \ge 0$, one for each finite sequence of objects. They are closed under $\otimes$, they contain the unit, and Steps 1 to 4 hold for them. In @sec:mlch-coherence we apply the theorem to the small category $\mathcal{F}(S)$ only.

## Two strictifications

Is the strict category always so large? For spaces there is a small model.

::: example ex:mlch-matrices (Matrices as a strict model)
Let $K$ be a field. The category $\mathrm{Mat}_K$ has the objects $0, 1, 2, \dots$, and a morphism $m \to n$ is an $n \times m$ matrix. The functor $n \mapsto K^n$ is an equivalence to the finite-dimensional spaces (@thm:eqv-mat-vect). With the Kronecker product, $\mathrm{Mat}_K$ is strict monoidal. The maps
$$ K^m \otimes K^n \to K^{mn} , \qquad e_i \otimes e_k \mapsto e_{in + k} \qquad (0 \le i < m, \; 0 \le k < n) $$
make the functor strong monoidal. For three factors, the two ways to number the basis vector $e_i \otimes e_k \otimes e_l$ of $K^m \otimes K^n \otimes K^p$ give $(in + k)p + l$ and $i(np) + (kp + l)$, the same number. So matrices calculate without brackets, and this is why nobody writes them there.
:::

In this model each class of isomorphic spaces has one object, the number $n$. That is an extra piece of luck. The next example has a category where the strictification must keep different isomorphic objects.

::: example ex:mlch-graded-strict (The strictification of graded spaces with a cocycle)
Let $\omega$ be a normalized 3-cocycle of $G$, and $\mathcal{C} = \mathsf{Vect}_K(G, \omega)$. We look at the objects $K_a$, one copy of $K$ in degree $a$. The functor $\Lambda(K_a) = K_a \otimes -$ shifts the degrees by $a$, and its $\gamma$ is multiplication by $\omega(a, x, y)$ on vectors of degrees $x$ and $y$. By @eq:mlch-module-product, the product $\Lambda(K_a) \otimes \Lambda(K_b)$ shifts by $ab$, and its $\gamma$ is multiplication by
$$ \omega(b, x, y) \, \omega(a, bx, y) . $$
The object $\Lambda(K_{ab})$ shifts by $ab$ too, but with $\omega(ab, x, y)$. The two are isomorphic by the scalars $\omega(a, b, x)$ in degree $x$, and in general they are not equal.

Take $G = \mathbb{Z}/2$ and the sign of @prop:mnct-z2, so $\omega(a, b, c) = (-1)^{abc}$. We identify $K_1 \otimes (K_1 \otimes V)$ with $V$ as a space. Then $\Lambda(K_1) \otimes \Lambda(K_1)$ is the identity functor with $\gamma = (-1)^{xy + (1 + x)y} = (-1)^y$. The unit object is the identity functor with $\gamma = 1$. The scalars $\theta_x = \omega(1, 1, x) = (-1)^x$ give an isomorphism $\theta$ between them, since $\theta_{x + y} = (-1)^y \, \theta_x$. The associator of the strict category is an identity. Where did the sign go? Look at $T \otimes T \otimes T$ for $T = \Lambda(K_1)$. We can apply $\theta$ to the first two factors or to the last two. By the formula for the product of morphisms, these two maps to $T$ are $\theta_{1 + x} = (-1)^{1 + x}$ and $\theta_x = (-1)^x$ in degree $x$. They differ by $-1$.
:::

In the original category there is one isomorphism $m \colon K_1 \otimes K_1 \to K_0$ up to scalars, and $m \otimes 1$ and $1 \otimes m$ differ by the sign of $\alpha$. In the strict category $\alpha$ is gone and the same two maps still differ. The strictification moved the sign from the associator into the choice of the isomorphism. @prop:mlch-skeletal shows that it cannot be removed.

::: check chk:mlch-strictification
1. Where does the proof use the triangle?
2. Let $\mathcal{C}$ be strict. Is $\Lambda \colon \mathcal{C} \to \mathcal{E}(\mathcal{C})$ a strict functor? Is it an isomorphism of categories?
3. What does @thm:mlch-strictification say for a monoid $M$, seen as a monoidal category with identity morphisms only?
4. In @ex:mlch-matrices number the pairs in the other order, $e_i \otimes e_k \mapsto e_{i + km}$. Is the associator still the identity?
:::
