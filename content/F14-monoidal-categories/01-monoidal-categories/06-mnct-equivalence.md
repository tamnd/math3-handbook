---
title: Equivalences
---

The matrix category and the category of finite-dimensional spaces are equivalent (@thm:eqv-mat-vect). The functor $n \mapsto K^n$ respects the products. Does its inverse, which needs a basis of each space, respect them too? We first answer a more general question about adjoint functors, and the answer for equivalences then takes a few lines.

## Adjoint pairs

Let $L \colon \mathcal{C} \to \mathcal{D}$ be left adjoint to $R \colon \mathcal{D} \to \mathcal{C}$, with unit $\eta \colon 1 \Rightarrow R \circ L$ and counit $\varepsilon \colon L \circ R \Rightarrow 1$. A morphism $h \colon L(A) \to X$ has the transpose $R(h) \circ \eta_A \colon A \to R(X)$, and $f \colon A \to R(X)$ has the transpose $\varepsilon_X \circ L(f) \colon L(A) \to X$. These are inverse bijections (@thm:adj-unit-counit). For free vector spaces and the forgetful functor, the map $V \times W \to V \otimes W$ on the right side of the adjunction comes from the isomorphism $K^{(X \times Y)} \cong K^{(X)} \otimes K^{(Y)}$ on the left side. This is general.

::: theorem thm:mnct-adjoint (Monoidal structures on adjoint functors)
Let $\mathcal{C}$ and $\mathcal{D}$ be monoidal categories and $L \dashv R$ as above.

1. If $(L, \psi, \psi_0)$ is oplax monoidal, then $R$ is lax monoidal with
$$ \varphi_{X, Y} = R\bigl( (\varepsilon_X \otimes \varepsilon_Y) \circ \psi_{R(X), R(Y)} \bigr) \circ \eta_{R(X) \otimes R(Y)} , \qquad \varphi_0 = R(\psi_0) \circ \eta_I . $$ {#eq:mnct-mate}
2. If $(R, \varphi, \varphi_0)$ is lax monoidal, then $L$ is oplax monoidal with
$$ \psi_{A, B} = \varepsilon_{L(A) \otimes L(B)} \circ L\bigl( \varphi_{L(A), L(B)} \circ (\eta_A \otimes \eta_B) \bigr) , \qquad \psi_0 = \varepsilon_I \circ L(\varphi_0) . $$ {#eq:mnct-mate-back}
3. These two rules are inverse to each other. They give a bijection between the oplax structures on $L$ and the lax structures on $R$.
4. Let $\psi$ and $\varphi$ correspond, and let $\psi$ and $\psi_0$ be isomorphisms. Then $\eta$ and $\varepsilon$ are monoidal natural transformations for the composites $R \circ L$ and $L \circ R$ of @prop:mnct-compose.
:::

The morphisms $\psi$ and $\varphi$ are called *mates*. @fig:mnct-mates shows how one becomes the other. The plan of the proof: the formula @eq:mnct-mate says that two maps are transposes of each other. We rewrite this as two square equations, @eq:mnct-mate-counit and @eq:mnct-mate-unit. Then we prove each axiom for $\varphi$ by taking transposes of both sides and moving all $\varepsilon$ to the left.

::: figure fig:mnct-mates {fig=f14-mnct-mates width=0.95}
An oplax structure on a left adjoint $L$ becomes a lax structure on the right adjoint $R$. The three arrows on top and on the right are the unit $\eta$, then $R$ applied to $\psi$, then $R$ applied to the two counits. Their composite is $\varphi$. The lower row is the case of free vector spaces and the forgetful functor: a pair of vectors becomes a basis vector, then a tensor of basis vectors, and then the tensor $v \otimes w$.
:::

::: proof
*Two equations for mates.* The first formula of @eq:mnct-mate says that $\varphi_{X, Y}$ is the transpose of $(\varepsilon_X \otimes \varepsilon_Y) \circ \psi_{R(X), R(Y)}$. Equivalently,
$$ \varepsilon_{X \otimes Y} \circ L(\varphi_{X, Y}) = (\varepsilon_X \otimes \varepsilon_Y) \circ \psi_{R(X), R(Y)} . $$ {#eq:mnct-mate-counit}
The first formula of @eq:mnct-mate-back says that $\psi_{A, B}$ is the transpose of $\varphi_{L(A), L(B)} \circ (\eta_A \otimes \eta_B)$. Equivalently,
$$ R(\psi_{A, B}) \circ \eta_{A \otimes B} = \varphi_{L(A), L(B)} \circ (\eta_A \otimes \eta_B) . $$ {#eq:mnct-mate-unit}
Let $\varphi$ and $\psi$ be natural. We claim that @eq:mnct-mate-counit for all $X, Y$ is equivalent to @eq:mnct-mate-unit for all $A, B$. Suppose that the first holds. The transpose of the right-hand side of @eq:mnct-mate-unit is
$$ \begin{aligned} \varepsilon_{L(A) \otimes L(B)} \circ L(\varphi_{L(A), L(B)}) \circ L(\eta_A \otimes \eta_B) &= (\varepsilon_{L(A)} \otimes \varepsilon_{L(B)}) \circ \psi_{RL(A), RL(B)} \circ L(\eta_A \otimes \eta_B) \\ &= (\varepsilon_{L(A)} \otimes \varepsilon_{L(B)}) \circ (L(\eta_A) \otimes L(\eta_B)) \circ \psi_{A, B} = \psi_{A, B} , \end{aligned} $$
by the naturality of $\psi$ and the triangle identities (@def:adj-unit-counit). The transpose of the left-hand side is $\psi_{A, B}$ too, so @eq:mnct-mate-unit holds. The other direction is dual. The two formulas give natural families, since each is a composite of natural transformations. So @eq:mnct-mate and @eq:mnct-mate-back are inverse to each other on natural transformations. For $\varphi_0$ and $\psi_0$ this holds as well, since they are transposes of each other.

*Three factors.* Let $\psi$ be oplax and $\varphi$ its mate. We show @eq:mnct-lax-assoc for $R$. We write $\varepsilon \otimes \varepsilon \otimes \varepsilon$ with brackets as needed, and we leave out the indices of $\varepsilon$. The transpose of $R(\alpha) \circ \varphi_{X \otimes Y, Z} \circ (\varphi_{X, Y} \otimes 1)$ is
$$ \begin{aligned} \alpha \circ \varepsilon \circ L(\varphi_{X \otimes Y, Z}) \circ L(\varphi_{X, Y} \otimes 1) &= \alpha \circ (\varepsilon \otimes \varepsilon) \circ \psi_{R(X \otimes Y), R(Z)} \circ L(\varphi_{X, Y} \otimes 1) \\ &= \alpha \circ \bigl( (\varepsilon \circ L(\varphi_{X, Y})) \otimes \varepsilon \bigr) \circ \psi_{R(X) \otimes R(Y), R(Z)} \\ &= \alpha \circ ((\varepsilon \otimes \varepsilon) \otimes \varepsilon) \circ (\psi_{R(X), R(Y)} \otimes 1) \circ \psi_{R(X) \otimes R(Y), R(Z)} \\ &= (\varepsilon \otimes (\varepsilon \otimes \varepsilon)) \circ \alpha \circ (\psi_{R(X), R(Y)} \otimes 1) \circ \psi_{R(X) \otimes R(Y), R(Z)} . \end{aligned} $$
The steps are @eq:mnct-mate-counit, the naturality of $\psi$, again @eq:mnct-mate-counit, and the naturality of $\alpha$. In the same way, the transpose of $\varphi_{X, Y \otimes Z} \circ (1 \otimes \varphi_{Y, Z}) \circ \alpha$ is
$$ (\varepsilon \otimes (\varepsilon \otimes \varepsilon)) \circ (1 \otimes \psi_{R(Y), R(Z)}) \circ \psi_{R(X), R(Y) \otimes R(Z)} \circ L(\alpha) . $$
The two are equal by @eq:mnct-oplax-assoc for the objects $R(X)$, $R(Y)$ and $R(Z)$. So the two sides of @eq:mnct-lax-assoc are equal.

*The unit.* The transpose of $R(\lambda_X) \circ \varphi_{I, X} \circ (\varphi_0 \otimes 1)$ is
$$ \lambda_X \circ (\varepsilon_I \otimes \varepsilon_X) \circ \psi_{R(I), R(X)} \circ L(\varphi_0 \otimes 1) = \lambda_X \circ (\psi_0 \otimes \varepsilon_X) \circ \psi_{I, R(X)} = \varepsilon_X \circ \lambda_{LR(X)} \circ (\psi_0 \otimes 1) \circ \psi_{I, R(X)} . $$
We used the naturality of $\psi$ with $\varepsilon_I \circ L(\varphi_0) = \psi_0$, and then the naturality of $\lambda$. By @eq:mnct-oplax-unit the last map is $\varepsilon_X \circ L(\lambda_{R(X)})$, the transpose of $\lambda_{R(X)}$. The equation for $\rho$ is proved in the same way. This proves part 1. Part 2 is part 1 for the opposite categories, where $R^{\mathrm{op}}$ is the left adjoint of $L^{\mathrm{op}}$, and part 3 follows.

*Part 4.* The composite $R \circ L$ has the structure $\chi = R(\psi^{-1}) \circ \varphi_{L(A), L(B)}$, and @eq:mnct-mate-unit says $\eta_{A \otimes B} = \chi_{A, B} \circ (\eta_A \otimes \eta_B)$. This is the first equation of @eq:mnct-transformation for $\eta$. The composite $L \circ R$ has the structure $L(\varphi_{X, Y}) \circ \psi_{R(X), R(Y)}^{-1}$, and @eq:mnct-mate-counit is the equation for $\varepsilon$. The unit equations are $\varphi_0 = R(\psi_0) \circ \eta_I$ and $\psi_0 = \varepsilon_I \circ L(\varphi_0)$.
:::

For the free vector space functor, $\psi(e_{(x, y)}) = e_x \otimes e_y$. The theorem gives the lax structure
$$ (v, w) \mapsto e_{(v, w)} \mapsto e_v \otimes e_w \mapsto v \otimes w $$
on the forgetful functor. This is the one from F6. Note the directions: a strong left adjoint gives a right adjoint that is lax and often not strong.

## Equivalences of monoidal categories

::: definition def:mnct-monoidal-equivalence (Monoidal equivalence)
A **monoidal equivalence** is a strong monoidal functor $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ such that $F$ is an equivalence of categories. If there is one, then $\mathcal{C}$ and $\mathcal{D}$ are monoidally equivalent.
:::

The definition asks nothing of the inverse functor. The next theorem says that nothing is missing. By @thm:adj-adjoint-equivalence each equivalence has an adjoint quasi-inverse: a functor $G$ with natural isomorphisms $\eta \colon 1 \Rightarrow G \circ F$ and $\varepsilon \colon F \circ G \Rightarrow 1$ that satisfy the triangle identities.

::: theorem thm:mnct-equivalence (The inverse of a monoidal equivalence)
Let $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ be a monoidal equivalence, and let $(G, \eta, \varepsilon)$ be an adjoint quasi-inverse of $F$. Then there is exactly one strong monoidal structure $(\gamma, \gamma_0)$ on $G$ for which $\eta$ and $\varepsilon$ are monoidal natural transformations.
:::

::: proof
*Existence.* The functor $F$ is left adjoint to $G$, and $(F, \varphi^{-1}, \varphi_0^{-1})$ is oplax. By @thm:mnct-adjoint, $G$ gets a lax structure $(\gamma, \gamma_0)$ for which $\eta$ and $\varepsilon$ are monoidal. The formula @eq:mnct-mate shows that $\gamma$ and $\gamma_0$ are composites of isomorphisms, so the structure is strong.

*Uniqueness.* If $\varepsilon$ is monoidal, then
$$ \varepsilon_{X \otimes Y} \circ F(\gamma_{X, Y}) \circ \varphi_{G(X), G(Y)} = \varepsilon_X \otimes \varepsilon_Y , \qquad \varepsilon_I \circ F(\gamma_0) \circ \varphi_0 = 1_I . $$
All maps here except $F(\gamma_{X, Y})$ and $F(\gamma_0)$ are given isomorphisms, so these two are determined. Since $F$ is faithful (@thm:eqv-criterion), $\gamma$ and $\gamma_0$ are determined.
:::

The proof of the uniqueness uses $\varepsilon$ only. So we need the triangle identities for the existence. Take $F = G = 1$ on $\mathsf{Vect}_K$ with $\varepsilon = 1$ and $\eta = c$, where $c \neq 0, 1$. If $\varepsilon$ is monoidal, then $\gamma = 1$, and then $\eta$ is monoidal only for $c = c^2$. So for an arbitrary quasi-inverse the statement is false.

## Transport of structure

Often one category has a product, and we want to have it on an equivalent category, for example on a skeleton.

::: proposition prop:mnct-transport (Transport of a monoidal structure)
Let $\mathcal{D}$ be a monoidal category, $\mathcal{C}$ a category and $F \colon \mathcal{C} \to \mathcal{D}$ a fully faithful functor. Suppose that we choose

- for all objects $A$ and $B$ of $\mathcal{C}$ an object $A \boxtimes B$ of $\mathcal{C}$ and an isomorphism $\varphi_{A, B} \colon F(A) \otimes F(B) \to F(A \boxtimes B)$;
- an object $J$ of $\mathcal{C}$ and an isomorphism $\varphi_0 \colon I \to F(J)$.

Then there is exactly one monoidal structure on $\mathcal{C}$ with the product $A \boxtimes B$ on objects and the unit $J$ for which $(F, \varphi, \varphi_0)$ is a strong monoidal functor.
:::

If $F$ is an equivalence with quasi-inverse $G$, such choices exist: $A \boxtimes B = G(F(A) \otimes F(B))$ and $J = G(I)$, with the maps $\varepsilon^{-1}$.

::: proof
For $f \colon A \to A'$ and $g \colon B \to B'$ the naturality of $\varphi$ requires
$$ F(f \boxtimes g) = \varphi_{A', B'} \circ (F(f) \otimes F(g)) \circ \varphi_{A, B}^{-1} . $$
Since $F$ is fully faithful, exactly one morphism $f \boxtimes g$ satisfies this, and $\boxtimes$ is a functor since $\otimes$ is one. The equations @eq:mnct-lax-assoc and @eq:mnct-lax-unit also have the form $F(\alpha) = \dots$, $F(\lambda) = \dots$ and $F(\rho) = \dots$ with isomorphisms on the right. So they fix $\alpha$, $\lambda$ and $\rho$ on $\mathcal{C}$. These are natural, since all maps on the right are natural and $F$ is faithful, and they are isomorphisms, since $F$ is fully faithful (@lem:eqv-reflect).

We must check the pentagon and the triangle. For each bracketing $P$ of objects of $\mathcal{C}$, the maps $\varphi$ and $\varphi_0$ build an isomorphism $\varphi_P$ from the same bracketing of the images in $\mathcal{D}$ to $F(P)$. For example, $\varphi_P = \varphi_{A \boxtimes B, C} \circ (\varphi_{A, B} \otimes 1)$ for $P = (A \boxtimes B) \boxtimes C$. Let $e \colon P \to Q$ be an edge of the pentagon in $\mathcal{C}$ and $e'$ the same edge in $\mathcal{D}$. Then
$$ F(e) \circ \varphi_P = \varphi_Q \circ e' . $$
For $e = \alpha_{A, B, C}$ this is the definition of $\alpha$. For $e = \alpha_{A \boxtimes B, C, D}$ we also use the naturality of $\alpha$ in $\mathcal{D}$ for the map $\varphi_{A, B}$, and in the same way for the other two edges with a product as an index. For $e = \alpha_{A, B, C} \boxtimes 1$ and $e = 1 \boxtimes \alpha_{B, C, D}$ we use the naturality of $\varphi$. So the two routes $r$ and $s$ of the pentagon in $\mathcal{C}$ satisfy $F(r) \circ \varphi_P = \varphi_Q \circ r'$ and $F(s) \circ \varphi_P = \varphi_Q \circ s'$. In $\mathcal{D}$ we have $r' = s'$. Since $\varphi_P$ is an isomorphism and $F$ is faithful, $r = s$. The triangle follows in the same way.
:::

::: example ex:mnct-transport (Two skeletons)
1. *Matrices from ordered bases.* Let $F \colon \mathrm{Mat}_K \to \mathsf{Vect}_K$ be the functor $n \mapsto K^n$, with the basis $e_0, \dots, e_{n-1}$. Choose $m \boxtimes n = mn$ and
$$ \varphi_{m, n} \colon K^m \otimes K^n \to K^{mn} , \qquad e_i \otimes e_k \mapsto e_{in + k} . $$
This is the order of the Kronecker product. So $A \boxtimes B$ is the Kronecker product of matrices, and the associator sends $e_{(in + k)p + l}$ to $e_{i(np) + (kp + l)}$, which is the same vector. The transported structure is the strict one of the table in @sec:mnct-examples. If we order the pairs by columns, with $e_i \otimes e_k \mapsto e_{i + km}$, we get $B \boxtimes A$ in the place of $A \boxtimes B$, and it is strict too.
2. *Finite sets.* The sets $[n] = \{0, \dots, n - 1\}$ form a skeleton of the category of finite sets. With $[m] \boxtimes [n] = [mn]$ and the bijections $(i, k) \mapsto in + k$ we get a monoidal structure on the skeleton with $(f \boxtimes g)(in + k) = f(i) n' + g(k)$ for $f \colon [m] \to [m']$ and $g \colon [n] \to [n']$. The associator is the identity for the same reason as before.
:::

In both examples a good choice of $\varphi$ gives a strict structure. Can we always choose so well? Chapter 2 shows that each monoidal category is equivalent to a strict one. For the skeleton itself the answer is no: the next section has a category for which, as Chapter 2 proves, no choice on a skeleton is strict.

::: check chk:mnct-equivalence
1. In @thm:mnct-adjoint let $L$ be strong. Does $R$ have to be strong? Give an example.
2. Let $F \colon \mathcal{C} \to \mathcal{D}$ be a monoidal equivalence with the quasi-inverse $G$. Show that the functor $G$ is a monoidal equivalence.
3. In part 2 of @ex:mnct-transport compute $f \boxtimes 1_{[2]}$ for the map $f \colon [2] \to [2]$ that exchanges $0$ and $1$.
:::
