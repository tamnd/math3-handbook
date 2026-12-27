---
title: Which categories arise
---

Let $\Gamma$ be a finite group, and let $\mathcal{C}$ be the category of the $\Gamma$-graded spaces $V = \bigoplus_{a \in \Gamma} V_a$ of finite dimension. Let $\omega$ forget the grading. Is $\mathcal{C}$ the category of representations of some group?

A natural endomorphism of $\omega$ multiplies each $V_a$ by a number $\theta(a)$, as in @sec:tnfg-opening. So $\operatorname{End}(\omega) = K^\Gamma$. The part $V_a \otimes W_b$ has the degree $ab$, so $\theta$ acts there by $\theta(ab)$. This is the coproduct of the Hopf algebra $K^\Gamma$ (@ex:hpfm-bialgebras), and $\mathcal{C}$ is the category of its modules. If $\Gamma$ is not abelian, then $V \otimes W$ and $W \otimes V$ need not be isomorphic, and $\mathcal{C}$ is not monoidally equivalent to $\operatorname{Rep}_K(G)$ for any $G$.

In general properties of the category and of $\omega$ become properties of the algebra $\operatorname{End}(\omega)$ (@fig:tnfg-recognition).

::: figure fig:tnfg-recognition {fig=f14-tnfg-recognition width=0.95}
From the category to the Hopf algebra and back. Each row has a structure on $\mathcal{C}$ and $\omega$, and the structure on $H = \operatorname{End}(\omega)$ that belongs to it.
:::

::: theorem thm:tnfg-recognition (Reconstruction of a Hopf algebra)
Let $K$ be a field, and let $\mathcal{C}$ be an abelian linear monoidal category over $K$ with a projective generator. Let each object have a left dual, and let all spaces $\operatorname{Hom}(X, Y)$ have finite dimension. Let $(\omega, \varphi, \varphi_0) \colon \mathcal{C} \to \mathsf{Vect}_K$ be a strong monoidal functor that is $K$-linear, exact and faithful. Then $H = \operatorname{End}(\omega)$ is a Hopf algebra of finite dimension with
$$ \theta_{X \otimes Y} \circ \varphi_{X, Y} = \varphi_{X, Y} \circ \sum (\theta_1)_X \otimes (\theta_2)_Y , \qquad \theta_I \circ \varphi_0 = \varepsilon(\theta) \, \varphi_0 , $$ {#eq:tnfg-coproduct}
where $\Delta(\theta) = \sum \theta_1 \otimes \theta_2$. The functor $X \mapsto \omega(X)$, with $\theta$ acting by $\theta_X$ and with the structure $(\varphi, \varphi_0)$, is a monoidal equivalence $\mathcal{C} \to \mathsf{mod}_H$.
:::

Conversely, for a finite-dimensional Hopf algebra $H$ the category $\mathsf{mod}_H$ with the forgetful functor satisfies all conditions (@thm:rphf-bialgebra, @prop:rphf-dual), and $\operatorname{End}(\omega) = H$ by @cor:tnfg-end-algebra.

For the proof we first find an object that represents $\omega$.

::: lemma lem:tnfg-representable (Left exact functors on modules)
Let $A$ be a finite-dimensional algebra over $K$, and let $F$ be a $K$-linear left exact functor from $\mathsf{mod}_A$ to the spaces of finite dimension. Then there are a module $Q$ in $\mathsf{mod}_A$ and an isomorphism $F(M) \cong \operatorname{Hom}_A(Q, M)$, natural in $M$.
:::

::: proof
The dual space $A^*$ is a left $A$-module by $(af)(x) = f(xa)$. For $\xi \in M^*$ the map $c_\xi \colon M \to A^*$ with $c_\xi(m)(x) = \xi(xm)$ is a map of modules, as in @eq:tnfg-coefficient, and $c_{\operatorname{ev}_1} = 1$ for the form $\operatorname{ev}_1(f) = f(1)$ on $A^*$. The maps $\rho_a \colon A^* \to A^*$ with $\rho_a(f)(x) = f(ax)$ are maps of modules, and $\rho_b \rho_a = \rho_{ab}$. So $Q = F(A^*)^*$ is a left $A$-module by $(aq)(y) = q(F(\rho_a) y)$. For $y \in F(M)$ and $q \in Q$ let $\Phi_M(y)(q) \in M$ be the vector with $\xi(\Phi_M(y)(q)) = q(F(c_\xi) y)$ for all $\xi \in M^*$. It exists, since the right side is linear in $\xi$.

*$\Phi_M(y)$ is a map of modules.* For the form $\xi a \colon m \mapsto \xi(am)$ we have $c_{\xi a} = \rho_a \circ c_\xi$. So $\xi(a \, \Phi_M(y)(q)) = q(F(\rho_a) F(c_\xi) y) = \xi(\Phi_M(y)(aq))$.

*$\Phi$ is natural*, because $c_\zeta \circ f = c_{\zeta \circ f}$ for each map of modules $f$.

*$\Phi_M$ is bijective for $M = A^*$.* A map of modules $f \colon Q \to A^*$ is $c_\xi$ for $\xi = \operatorname{ev}_1 \circ f$, so $f \mapsto \operatorname{ev}_1 \circ f$ is an isomorphism $\operatorname{Hom}_A(Q, A^*) \cong Q^*$. It sends $\Phi(y)$ to $q \mapsto q(y)$. So $\Phi$ becomes the isomorphism of $F(A^*)$ with its bidual. By additivity $\Phi_M$ is also bijective for $M = (A^*)^n$.

*All $M$.* The maps $c_\xi$ for a basis of $M^*$ embed $M$ into some $(A^*)^m$. We do the same for the cokernel and get an exact sequence $0 \to M \to (A^*)^m \to (A^*)^n$. Since $F$ and $\operatorname{Hom}_A(Q, -)$ are left exact, $F(M)$ and $\operatorname{Hom}_A(Q, M)$ are the kernels of two maps that $\Phi$ identifies.
:::

*Proof of @thm:tnfg-recognition.* By @prop:rgpv-functor-dual and @thm:rgpv-dualizable-modules each $\omega(X)$ has finite dimension.

*Step 1: $\omega$ is represented.* By @lem:rgpv-generator there is an equivalence $E \colon \mathsf{mod}_A \to \mathcal{C}$ for some finite-dimensional algebra $A$. By @lem:tnfg-representable $\omega \circ E \cong \operatorname{Hom}_A(Q, -)$ for some $Q$. Let $P = E(Q)$. Then $\omega \cong \operatorname{Hom}(P, -)$. Since $\omega$ is exact and faithful, $P$ is a projective generator.

*Step 2: the algebra $H$.* We apply @lem:rgpv-generator to $P$: the functor $\operatorname{Hom}(P, -)$ is an equivalence from $\mathcal{C}$ to the finite-dimensional left modules over $\operatorname{End}(P)^{\mathrm{op}}$. By @thm:yon-lemma each natural endomorphism of $\operatorname{Hom}(P, -)$ is $f \mapsto f \circ b$ for one $b \in \operatorname{End}(P)$. First $b'$ and then $b$ gives $f \circ b' \circ b$, so this is the algebra $\operatorname{End}(P)^{\mathrm{op}}$. Hence $H \cong \operatorname{End}(P)^{\mathrm{op}}$, and $X \mapsto \omega(X)$ is an equivalence $\hat{\omega} \colon \mathcal{C} \to \mathsf{mod}_H$.

*Step 3: the coproduct.* By the equivalence $\hat{\omega}$ and @lem:tnfg-two-variables the endomorphisms of $\omega(X_1) \otimes \dots \otimes \omega(X_n)$ that are natural in all $X_i$ are the elements of $H^{\otimes n}$. The maps $\varphi_{X, Y}^{-1} \circ \theta_{X \otimes Y} \circ \varphi_{X, Y}$ are natural in $X$ and $Y$. So they are the action of one element $\Delta(\theta)$ of $H \otimes H$. The second equation of @eq:tnfg-coproduct defines $\varepsilon(\theta)$. Composites go to composites, so $\Delta$ and $\varepsilon$ are homomorphisms of algebras.

Let $\varphi_3 = \varphi_{X \otimes Y, Z} \circ (\varphi_{X, Y} \otimes 1)$. Then $(\Delta \otimes 1) \Delta(\theta)$ acts on $\omega(X) \otimes \omega(Y) \otimes \omega(Z)$ as $\varphi_3^{-1} \circ \theta_{(X \otimes Y) \otimes Z} \circ \varphi_3$, and $(1 \otimes \Delta) \Delta(\theta)$ acts in the same way with the other bracket. The two are equal by @eq:mnct-lax-assoc and naturality of $\theta$ for the associator, so $\Delta$ is coassociative.

For the counit let $w = \varphi_0(1)$, and apply @eq:tnfg-coproduct with $X = I$ to $w \otimes y$. By @eq:mnct-lax-unit the map $\varphi_{I, Y}(w \otimes -)$ is the inverse of $\omega(\lambda_Y)$. So we get $\varphi_{I, Y}(w \otimes \theta_Y y) = \varphi_{I, Y}(w \otimes \sum \varepsilon(\theta_1) \theta_2 y)$, hence $\theta = \sum \varepsilon(\theta_1) \theta_2$. The other law follows with $Y = I$. So $H$ is a bialgebra. By @eq:tnfg-coproduct the maps $\varphi$ and $\varphi_0$ are maps of $H$-modules for the action @eq:rphf-tensor-action. So $\hat{\omega}$ is a strong monoidal functor and an equivalence, and its quasi-inverse is monoidal by @thm:mnct-equivalence.

*Step 4: the antipode.* By @prop:rgpv-functor-dual the space $\omega(X^*)$ is a left dual of $\omega(X)$. Its maps $\operatorname{ev} \colon \omega(X^*) \otimes \omega(X) \to K$ and $\operatorname{coev}$ are composites of $\varphi$, $\varphi_0$ and images of morphisms of $\mathcal{C}$, so they are maps of $H$-modules. For $\theta \in H$ define $S(\theta)_X$ by
$$ \operatorname{ev}(\theta_{X^*} f \otimes v) = \operatorname{ev}(f \otimes S(\theta)_X v) . $$ {#eq:tnfg-antipode}
This family is natural: for $j \colon X \to Y$ the mate $j^*$ satisfies $\operatorname{ev}(\omega(j^*) f \otimes v) = \operatorname{ev}(f \otimes \omega(j) v)$ by @eq:rgpv-slide, and $\theta$ commutes with $\omega(j^*)$. So both $\operatorname{ev}(f \otimes S(\theta)_Y \omega(j) v)$ and $\operatorname{ev}(f \otimes \omega(j) S(\theta)_X v)$ are $\operatorname{ev}(\omega(j^*) \theta_{Y^*} f \otimes v)$. Hence $S(\theta) \in H$.

Since $\operatorname{ev}$ is a map of $H$-modules, $\varepsilon(\theta) \operatorname{ev}(f \otimes v) = \sum \operatorname{ev}(\theta_1 f \otimes \theta_2 v) = \sum \operatorname{ev}(f \otimes S(\theta_1) \theta_2 v)$. So $\sum S(\theta_1) \theta_2 = \varepsilon(\theta) 1$. Now let $\operatorname{coev}(1) = \sum_i e_i \otimes e^i$. Then $\sum_i e_i \operatorname{ev}(e^i \otimes v) = v$ for all $v$. Since $\operatorname{coev}$ is a map of $H$-modules, $\sum \sum_i \theta_1 e_i \otimes \theta_2 e^i = \varepsilon(\theta) \sum_i e_i \otimes e^i$. We evaluate the second factors on $v$. By @eq:tnfg-antipode the left side becomes $\sum \sum_i \theta_1 e_i \operatorname{ev}(e^i \otimes S(\theta_2) v) = \sum \theta_1 S(\theta_2) v$, and the right side is $\varepsilon(\theta) v$. So $S$ satisfies @eq:hpfm-antipode, and $H$ is a Hopf algebra.

## Symmetric categories and groups

Let $\mathcal{C}$ also have a symmetry $\sigma$, and let $\omega$ respect it, with the flip $\tau(v \otimes w) = w \otimes v$ of spaces:
$$ \omega(\sigma_{X, Y}) \circ \varphi_{X, Y} = \varphi_{Y, X} \circ \tau . $$ {#eq:tnfg-symmetric}
This is the condition of a braided functor (@def:brcr-braided-functor). Since $\theta$ is natural for $\sigma_{X, Y}$, the flip commutes with the action of $\Delta(\theta)$. So $\Delta(\theta) = \tau \Delta(\theta)$, and $H$ is cocommutative. Is a cocommutative Hopf algebra a group algebra?

::: lemma lem:tnfg-primitive (No primitive elements)
A bialgebra $H$ of finite dimension over a field of characteristic 0 has no [[primitive-element-of-a-coalgebra|primitive element]] except $0$.
:::

::: proof
Let $x \neq 0$ be primitive. The counit law gives $x = \varepsilon(x) 1 + x$, so $\varepsilon(x) = 0$. There is a least $n \geq 1$ with $x^n = \sum_{i < n} a_i x^i$ for some $a_i \in K$. If $n = 1$, then $x = a_0 1$, and $\varepsilon$ gives $a_0 = 0$ and $x = 0$. Hence $n \geq 2$, and the elements $x^i \otimes x^j$ with $i, j < n$ are linearly independent. Since $x \otimes 1$ and $1 \otimes x$ commute,
$$ \Delta(x^n) = x^n \otimes 1 + 1 \otimes x^n + \sum_{k = 1}^{n - 1} \binom{n}{k} x^k \otimes x^{n - k} . $$
We replace $x^n$ by $\sum a_i x^i$ in the first two terms. Then the coefficient of $x \otimes x^{n - 1}$ is $n$. But $\Delta(x^n) = \sum_{i < n} a_i \Delta(x^i)$ has only terms $x^k \otimes x^l$ with $k + l < n$, so the coefficient is $0$. This is false in characteristic 0.
:::

::: theorem thm:tnfg-cocommutative (Cocommutative Hopf algebras)
Let $K$ be an algebraically closed field of characteristic 0, and let $H$ be a cocommutative Hopf algebra of finite dimension. Then the group-like elements of $H$ form a finite group $G$, and $H = K[G]$.
:::

::: proof
The dual $A = H^*$ is a commutative Hopf algebra (@thm:hpfm-dual) with the unit $\varepsilon$ and the product $bb'(x) = \sum b(x_1) b'(x_2)$. An element $g \in H$ is a linear form on $A$. It is a homomorphism of algebras exactly if $\Delta(g) = g \otimes g$ and $\varepsilon(g) = 1$. So the set $G$ of the group-like elements is the set of the homomorphisms $A \to K$. The element $1 \in H$ is the counit $\varepsilon_A(b) = b(1)$. Let $I$ be its kernel.

*Step 1: $I = I^2$.* Let $D$ be a linear form on $A$ with $D(1) = 0$ and $D(I^2) = 0$. Then $D(b b') = D(b) \varepsilon_A(b') + \varepsilon_A(b) D(b')$, since this holds for $b, b' \in I$ and if $b$ or $b'$ is 1. As an element of $H$ it satisfies $\Delta(D) = D \otimes 1 + 1 \otimes D$. So $D = 0$ by @lem:tnfg-primitive, and $I = I^2$.

*Step 2: a factor at the neutral element.* Let $x_1, \dots, x_n$ be a basis of $I$. Since $I = I \cdot I$, we have $x_i = \sum_j a_{ij} x_j$ with $a_{ij} \in I$. Multiply the matrix $1 - (a_{ij})$ by its adjugate: the determinant $u$ of $1 - (a_{ij})$ satisfies $u x_j = 0$ for all $j$, and $\varepsilon_A(u) = 1$. Since $b - \varepsilon_A(b) 1 \in I$, we get $b u = \varepsilon_A(b) u$ for all $b \in A$.

*Step 3: translation.* The group-like elements form a group, with $g^{-1} = S(g)$ (@sec:hpfm-antipode). For $g \in G$ the map $T_g(b) = \sum b_1 g(b_2)$ is a homomorphism of algebras $A \to A$ with $\varepsilon_A \circ T_g = g$, and its inverse is $T_{g^{-1}}$. Let $u_g = T_g^{-1}(u)$. Then
$$ b u_g = T_g^{-1} \bigl( T_g(b) u \bigr) = g(b) u_g , \qquad g(u_g) = \varepsilon_A(u) = 1 . $$ {#eq:tnfg-points-idempotents}
So $u_g^2 = u_g$. For $g \neq h$ choose $b$ with $g(b) \neq h(b)$. Then $g(b) u_g u_h = b u_g u_h = h(b) u_g u_h$, so $u_g u_h = 0$, and $h(u_g) = h(u_g) h(u_h) = 0$. In particular the $u_g$ are linearly independent, and $G$ is finite.

*Step 4: nothing is left.* Let $e = 1 - \sum_g u_g$. This is an idempotent with $h(e) = 1 - 1 = 0$ for each $h \in G$. Suppose $e \neq 0$. Then $eA$ is a nonzero commutative algebra with the unit $e$. Its quotient by a maximal ideal is a finite extension field of $K$, so it is $K$. The composite $b \mapsto eb$, $A \to eA \to K$, is a homomorphism $h$ with $h(e) = 1$, a contradiction. So $\sum_g u_g = 1$, and $b = \sum_g g(b) u_g$ for each $b \in A$. Hence $\dim H = \dim A = \lvert G \rvert$. The elements of $G$ are linearly independent in $H$ (@prop:hpfm-grouplike), so they are a basis, and $H = K[G]$.
:::

::: corollary cor:tnfg-finite-groups (Representation categories of finite groups)
Let $K$ be algebraically closed of characteristic 0, and let $\mathcal{C}$ and $\omega$ be as in @thm:tnfg-recognition. If $\mathcal{C}$ is symmetric and $\omega$ satisfies @eq:tnfg-symmetric, then $G = \operatorname{Aut}^{\otimes}(\omega)$ is a finite group, and $X \mapsto \omega(X)$ is a braided equivalence $\mathcal{C} \to \operatorname{Rep}_K(G)$ for the flip on $\operatorname{Rep}_K(G)$.
:::

::: proof
By the two theorems $H = \operatorname{End}(\omega)$ is $K[G]$ for the group $G$ of its group-like elements. By @eq:tnfg-coproduct these are the monoidal natural transformations $\omega \Rightarrow \omega$. They are invertible, since $G$ is a group. The functor respects the symmetry by @eq:tnfg-symmetric.
:::

::: example ex:tnfg-not-group (Both conditions on the field are needed)
1. *Characteristic $p$.* Let $H = K[y]/(y^p)$ with $y$ primitive. This is well defined, since $(y \otimes 1 + 1 \otimes y)^p = y^p \otimes 1 + 1 \otimes y^p = 0$. It has only one group-like element (@exr:tnfg-alpha-p), so it is no group algebra.
2. *A field that is too small.* Let $H = \mathbb{Q}^{\mathbb{Z}/3}$. It is cocommutative, since $\mathbb{Z}/3$ is abelian. Its group-like elements are the homomorphisms $\mathbb{Z}/3 \to \mathbb{Q}^\times$, and there is only the trivial one. Over $\mathbb{C}$ there are three, and $\mathbb{C}^{\mathbb{Z}/3} \cong \mathbb{C}[\mathbb{Z}/3]$ (@prop:hpfm-fourier).
:::

Both Hopf algebras still belong to an *affine group scheme* (Chapter 11).

::: check chk:tnfg-recognition
1. Let $\mathcal{C}$ be the category of finite-dimensional spaces. What is $\operatorname{End}(\omega)$ for $\omega(V) = V \oplus V$? Can this functor be strong monoidal?
2. Where in the proof of @thm:tnfg-cocommutative did we use that $K$ is algebraically closed, and where the characteristic 0?
:::
