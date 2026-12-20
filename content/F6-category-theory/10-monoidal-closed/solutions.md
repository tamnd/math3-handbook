---
title: Solutions
---

## Check yourself

::: answer chk:mcc-opening
1. Let $f \colon V \to W$ be linear. Then $f(\lambda(c \otimes v)) = f(c v) = c f(v) = \lambda((1_K \otimes f)(c \otimes v))$. The pure tensors span $K \otimes V$, so $f \circ \lambda_V = \lambda_W \circ (1_K \otimes f)$.
2. The swap fixes $e_1 \otimes e_1$ and $e_2 \otimes e_2$ and exchanges $e_1 \otimes e_2$ and $e_2 \otimes e_1$. Its matrix has the rows $(1, 0, 0, 0)$, $(0, 0, 1, 0)$, $(0, 1, 0, 0)$ and $(0, 0, 0, 1)$.
3. Take $F(X) = X + 1$ and $G(X) = X \times \{0, 1\}$. For $|X| = n$ finite, $|G(F(X))| = 2 n + 2$ and $|F(G(X))| = 2 n + 1$, so the two functors are not isomorphic at any finite set.
:::

::: answer chk:mcc-monoidal
1. $\alpha((a, b), c) = (a, (b, c))$, $\lambda(\ast, a) = a$ and $\rho(a, \ast) = a$. On $((a, \ast), b)$ the left side of @eq:mcc-triangle gives $(a, (\ast, b))$ and then $(a, b)$, and the right side gives $(a, b)$.
2. $A \otimes B = \begin{pmatrix} 1 B & 2 B \end{pmatrix}$, the $2 \times 4$ matrix with the rows $(0, 1, 0, 2)$ and $(1, 0, 2, 0)$. So it is a morphism from $4 = 2 \cdot 2$ to $2 = 1 \cdot 2$.
3. All three are identities, $1_{a b c}$, $1_a$ and $1_a$, since a discrete category has no other morphisms.
:::

::: answer chk:mcc-coherence
1. Five objects have $\frac{1}{5} \binom{8}{4} = 14$ bracketings. The long path passes through $((W X) Y) Z$, $(W (X Y)) Z$, $W ((X Y) Z)$ and $W (X (Y Z))$.
2. The left side sends $(a \otimes c) \otimes b$ to $a \otimes (c \otimes b)$ and then to $a \otimes c b$. The right side sends it to $c a \otimes b$. Both equal $c (a \otimes b)$.
3. Let $(F, \varphi, \varphi_0)$ and $(G, \psi, \psi_0)$ be lax, and put $\chi_{A, B} = G(\varphi_{A, B}) \circ \psi_{F(A), F(B)}$ and $\chi_0 = G(\varphi_0) \circ \psi_0$. Then $\chi$ is natural. In the associativity law for $\chi$, move $G(\varphi_{A, B}) \otimes 1$ past $\psi$ by the naturality of $\psi$, apply $G$ to the law for $F$, then use the law for $G$, and move $\psi$ back. The unit laws follow in the same way.
:::

::: answer chk:mcc-braided
1. The left side sends $((a, b), c)$ to $(a, (b, c))$, $((b, c), a)$ and $(b, (c, a))$. The right side sends it to $((b, a), c)$, $(b, (a, c))$ and $(b, (c, a))$.
2. $\sigma(u \otimes v) = v \otimes u$, $\sigma(v \otimes w) = - w \otimes v$, and, since $u \otimes w$ is odd, $\sigma(v \otimes (u \otimes w)) = - (u \otimes w) \otimes v$.
3. $\sigma_{1, A}(\ast, a) = (a, \ast)$, and $\rho_A^{-1}(\lambda_A(\ast, a)) = \rho_A^{-1}(a) = (a, \ast)$.
:::

::: answer chk:mcc-monoid-objects
1. By @thm:mcc-monoid-objects these are the monoids $\{e, x\}$. Either $x^2 = e$, which gives $\mathbb{Z}/2$, or $x^2 = x$, which gives $\{1, 0\}$ under multiplication. So there are two, up to isomorphism.
2. $K^{(M)}$ has the basis $e_1, e_x$ with $e_1 e_1 = e_1$, $e_1 e_x = e_x e_1 = e_x$ and $e_x e_x = e_1$. It is the group algebra of $\mathbb{Z}/2$, isomorphic to $K[t]/(t^2 - 1)$.
3. $T(\mu_X)$ gives $(2, \mu_X(2, (1, b))) = (2, (0, b))$, and then $\mu_X$ gives $(2, b)$.
:::

::: answer chk:mcc-closed
1. $\varphi(h)(u)$ is the linear form $v \mapsto u_1 v_1 + u_2 v_2$, which is $u_1 e_1^\ast + u_2 e_2^\ast$ in the dual basis. So the matrix of $\varphi(h)$ is the identity.
2. $\hat{f}(0) = (0, 1)$, $\hat{f}(1) = (1, 2)$ and $\hat{f}(2) = (2, 0)$.
3. $U \Rightarrow \varnothing$ is the interior of $(-\infty, 0]$, the set $(-\infty, 0)$. The union with $U$ is $\mathbb{R} \setminus \{0\}$, so the law $a \vee \neg a = 1$ fails.
:::

::: answer chk:mcc-lambda
1. In the context $y : B, x : A$ the term $\langle x, y \rangle$ is $\langle \pi_2, \pi_1 \rangle \colon [B] \times [A] \to [A] \times [B]$, and the answer is its transpose. In $\mathsf{Set}$ it sends $y$ to the map $x \mapsto (x, y)$.
2. $[\operatorname{fst} \langle x, y \rangle] = \pi_1 \circ \langle \pi_1, \pi_2 \rangle = \pi_1 = [x]$.
3. The type gives $a \Rightarrow (b \Rightarrow a) = 1$ for all four choices, since $b \wedge a \le a$. The term is the only morphism $1 \to 1$.
:::

## Exercises

::: solution exr:mcc-set-sum
The elements of $(A + B) + C$ are $(0, (0, a))$, $(0, (1, b))$ and $(1, c)$, and $\alpha$ sends them to $(0, a)$, $(1, (0, b))$ and $(1, (1, c))$. The unitors are $\lambda(1, a) = a$ and $\rho(0, a) = a$. These are the coproduct maps of the second instance in @sec:mcc-monoidal, so the pentagon holds. The elements of $(A + \varnothing) + B$ are $(0, (0, a))$ and $(1, b)$. Both sides of @eq:mcc-triangle send them to $(0, a)$ and $(1, b)$.
:::

::: solution exr:mcc-set-monoid
The maximum is associative, and $\max(0, a) = \max(a, 0) = a$, so the three equations hold. For the minimum, $\min(0, 1) = 0 \ne 1$, so the first unit law fails. The minimum has the unit $2$.
:::

::: solution exr:mcc-set-hom
The map $g \mapsto g(\ast)$ is a bijection $B^1 \to B$. There is exactly one map $A \to 1$ and exactly one map $\varnothing \to B$. $B^A$ has $3^2 = 9$ elements, and $\operatorname{ev}(g, 1) = g(1) = 0$.
:::

::: solution exr:mcc-discrete
On morphisms $1_m \otimes 1_n = 1_{m n}$, so $\otimes$ is a functor. Since $(m n) p = m (n p)$ and $e m = m = m e$, the associator and the unitors can be identities, and then the pentagon and the triangle hold. A braiding needs a morphism $m n \to n m$, which exists only when $m n = n m$, and it is then the identity. So a braiding exists exactly when $M$ is commutative. All its components are identities, so it is unique, and the hexagons hold.
:::

::: solution exr:mcc-set-pentagon
For maps $f$, $g$ and $h$, both $(f \times (g \times h)) \circ \alpha$ and $\alpha \circ ((f \times g) \times h)$ send $((a, b), c)$ to $(f(a), (g(b), h(c)))$. Let $\beta$ be natural. At three sets with one element there is one map, so $\beta_{1, 1, 1} = \alpha_{1, 1, 1}$. For $a \in A$, $b \in B$ and $c \in C$, let $a, b, c$ also denote the maps from $1$. Naturality gives
$$ \beta_{A, B, C}((a, b), c) = (a \times (b \times c))(\beta_{1, 1, 1}((\ast, \ast), \ast)) = (a, (b, c)) . $$
Both sides of @eq:mcc-pentagon are natural transformations from $((- \times -) \times -) \times -$ to $- \times (- \times (- \times -))$, and the same argument shows that there is only one.
:::

::: solution exr:mcc-matrix-algebra
Matrix multiplication is bilinear, so it gives a linear map $\mu$ by @thm:tp-universal, with $\mu(E_{ij} \otimes E_{kl}) = E_{il}$ when $j = k$ and $0$ otherwise. The unit is $\eta(c) = c (E_{11} + E_{22})$. Then $\mu(\eta(1) \otimes E_{kl}) = E_{kk} E_{kl} = E_{kl} = \lambda(1 \otimes E_{kl})$, and the right unit law is the same.
:::

::: solution exr:mcc-cat-ccc
Put $\operatorname{ev}(F, a) = F(a)$ and $\operatorname{ev}(\theta, u) = \theta_{a'} \circ F(u) = F'(u) \circ \theta_a$ for $\theta \colon F \Rightarrow F'$ and $u \colon a \to a'$. This is the horizontal composite of $\theta$ with $u$, where $u$ is read as a natural transformation between functors from the one-point category. So $\operatorname{ev}$ keeps composites by @thm:fnt-interchange. For $F \colon \mathcal{X} \times \mathcal{A} \to \mathcal{B}$, put $\hat{F}(x) = F(x, -)$, and for $v \colon x \to x'$ let $\hat{F}(v)$ have the components $F(v, 1_a)$. Then $\operatorname{ev} \circ (\hat{F} \times 1) = F$, and this equation fixes $\hat{F}$ on objects and on morphisms.
:::

::: solution exr:mcc-sign-unique
On $V_i \otimes W_j$ the map $\sigma$ is $c^{i j}$ times the swap, and $c \ne 0$, so it is an isomorphism. It is natural because morphisms keep degrees. In the first hexagon on $(a \otimes b) \otimes c$ with homogeneous factors, the left side gives the factor $c^{|a| \, |b \otimes c|}$ and the right side $c^{|a| |b|} c^{|a| |c|}$. For three odd vectors, $|b \otimes c| = 0$, so the factors are $1$ and $c^2$. Conversely, if $c^2 = 1$ then $c^k$ depends only on $k$ modulo $2$, so both hexagons hold. So $c = 1$ gives the swap and $c = -1$ the sign rule.
:::

::: solution exr:mcc-zero-initial
By @eq:mcc-closed, $\mathcal{C}(0 \times X, Y) \cong \mathcal{C}(0, Y^X)$, which has one element, so $0 \times X$ is initial. Let $f \colon X \to 0$. Then $\pi_1 \circ \langle 1_X, f \rangle = 1_X$. The object $X \times 0 \cong 0 \times X$ is initial, so $\langle 1_X, f \rangle \circ \pi_1 = 1_{X \times 0}$. So $X$ is initial, and $f$ is a morphism between initial objects, an isomorphism.
:::

::: solution exr:mcc-prove-vect-closed
Take the bases $e_i$, $f_k$ and $g_l$. The column of the matrix $H$ of $h$ at $e_i \otimes f_k$ holds the coordinates of $h(e_i \otimes f_k)$, so $H$ is $p \times m n$. The space $\operatorname{Hom}(V, W)$ has the basis of the matrix units $E_{lk}$, so its dimension is $p n$. The coordinate of $\varphi(h)(e_i)$ at $E_{lk}$ is the coordinate of $h(e_i \otimes f_k)$ at $g_l$. So the matrix of $\varphi(h)$ is $p n \times m$, and $\varphi$ moves each of the $p m n$ entries of $H$ to one place. It is a bijection. Naturality is the computation in the proof of @thm:mcc-vect-closed.
:::

::: solution exr:mcc-prove-set-ccc
$\operatorname{ev}(\hat{f}(x), a) = \hat{f}(x)(a) = f(x, a)$, so @eq:mcc-transpose holds. If $g \colon X \to B^A$ satisfies $\operatorname{ev} \circ (g \times 1_A) = f$, then $g(x)(a) = f(x, a)$ for all $a$, so $g(x) = \hat{f}(x)$ for each $x$.
:::

::: solution exr:mcc-prove-presheaf
The functor $y$ and the composition make $G^F$ a presheaf. For $u \colon c' \to c$, naturality of $\theta$ sends $(1_c, s)$ to $(u, F(u) s)$, so $G(u)(\theta_c(1_c, s)) = \theta_{c'}(u, F(u) s) = \operatorname{ev}_{c'}(G^F(u)(\theta), F(u) s)$, and $\operatorname{ev}$ is natural. By the Yoneda lemma $\widetilde{X(u) x} = \tilde{x} \circ y(u)$, which makes $\hat{h}$ natural, and $\check{g}$ is natural as a composite. Then $\check{\hat{h}}_c(x, s) = h_c(\tilde{x}_c(1_c), s) = h_c(x, s)$. In the other order, at $v \colon d \to c$,
$$ \hat{\check{g}}_c(x)_d(v, s) = g_d(X(v) x)_d(1_d, s) = g_c(x)_d(v, s) , $$
by the naturality of $g$. For the category $0 \to 1$, the presheaf $y(1)$ is terminal and $y(0)(1) = \varnothing$. So $G^F(1)$ is the set of natural transformations $F \Rightarrow G$, $G^F(0)$ is the set of maps $F(0) \to G(0)$, and the restriction sends $\theta$ to $\theta_0$.
:::

::: solution exr:mcc-prove-monads
The tensor product of $\theta$ with itself is the horizontal composite, with $(\theta \ast \theta)_X = T'(\theta_X) \circ \theta_{T(X)}$ (@def:fnt-horizontal). So the conditions $\theta \circ \mu = \mu' \circ (\theta \otimes \theta)$ and $\theta \circ \eta = \eta'$ read as stated at each $X$. For a homomorphism $k \colon M \to N$, let $\theta_X(m, x) = (k(m), x)$. Both sides of the first condition send $(m, (n, x))$ to $(k(m) k(n), x) = (k(m n), x)$, and $\theta_X(e, x) = (k(e), x) = (e', x)$.
:::

::: solution exr:mcc-prove-distributive
Use the adjunction, the universal property of $A + B$ and the adjunction again:
$$ \mathcal{C}((A + B) \times C, X) \cong \mathcal{C}(A + B, X^C) \cong \mathcal{C}(A, X^C) \times \mathcal{C}(B, X^C) \cong \mathcal{C}(A \times C, X) \times \mathcal{C}(B \times C, X) . $$
The last set is $\mathcal{C}((A \times C) + (B \times C), X)$. By @eq:adj-natural the transpose of $\hat{h} \circ i_1$ is $h \circ (i_1 \times 1_C)$. So the composite sends $h$ to $h \circ d$, where $d$ is the morphism of the statement. A natural bijection given by composition with $d$ makes $d$ an isomorphism, by the dual of @cor:yon-iso. For $0$, $\mathcal{C}(0 \times C, X) \cong \mathcal{C}(0, X^C)$ has one element.
:::

::: solution exr:mcc-coherence
For a word $W$ in $n$ variables, let $N(W)$ be the sum, over the factors $P \otimes Q$ of $W$, of the number of variables in $P$. A step $(A \otimes B) \otimes C \to A \otimes (B \otimes C)$ lowers $N$ by the number of variables in $A$. The right bracketed word $R$ has the least value $n - 1$, and it is the only word with that value. So each path of steps ends at $R$ after at most $N(W) - n + 1$ steps.

Use induction on $N(W)$. Let two paths start with the steps $s_1 \colon W \to W_1$ and $s_2 \colon W \to W_2$. If $s_1$ and $s_2$ act on disjoint factors, apply each after the other; the two squares commute because $\otimes$ is a functor. If one step acts inside a factor that the other moves as a whole, the naturality of $\alpha$ gives the square. Otherwise the two steps overlap on a factor $((A \otimes B) \otimes C) \otimes D$, and the pentagon closes the two paths. In all cases there is a word $V$ with paths from $W_1$ and $W_2$ to $V$ that form a commuting diagram. By induction, all paths from $W_1$ to $R$ agree, and so do all paths from $W_2$ and from $V$. So the two given paths agree.

Let $c_W \colon W \to R$ be the common morphism. For each step $s \colon W \to W'$, $c_{W'} \circ s = c_W$. So a formal morphism $W \to W'$, a composite of steps and of their inverses, equals $c_{W'}^{-1} \circ c_W$.
:::

::: solution exr:mcc-lambek-scott
Compose $x : A \vdash t : B$ and $y : B \vdash s : C$ by substitution, as $s[t / y]$, with the variable as identity. Substitution is associative, so $\mathcal{T}$ is a category. The type $1$ is terminal by the rule that each term of type $1$ is $\langle\rangle$. The product $A \times B$ has the projections $\operatorname{fst} x$ and $\operatorname{snd} x$, the pairing exists by the rules for $\operatorname{fst}$ and $\operatorname{snd}$, and it is unique by $\langle \operatorname{fst} p, \operatorname{snd} p \rangle = p$. The evaluation is $z : (A \to B) \times A \vdash (\operatorname{fst} z) (\operatorname{snd} z) : B$. The transpose of $z : X \times A \vdash t : B$ is $\lambda a. t[\langle x, a \rangle / z]$. The $\beta$ rule gives @eq:mcc-transpose, and the $\eta$ rule gives uniqueness.

The interpretation is a functor by the substitution rule of @sec:mcc-lambda, and it respects the equations by @prop:mcc-beta-eta. Let $\Phi \colon \mathcal{T} \to \mathcal{C}$ keep the structure and agree with $[-]$ on the base types. It agrees on all types. Each term is built from variables by pairs, projections, applications and abstractions, which @eq:mcc-interpretation writes with $\pi_i$, $\langle -, - \rangle$, $\operatorname{ev}$ and transposes. $\Phi$ keeps all of these, so $\Phi(t) = [t]$ by induction on $t$.
:::

::: solution exr:mcc-compute
Rational arithmetic is exact, so the checks have no rounding errors. On spaces with only even vectors `Assoc` gives identity matrices, as in @fig:mcc-pentagon. The Kronecker product is associative, so both sides of the naturality equal $a \otimes b \otimes c$. `Natural` returns true for all random choices, as @sec:mcc-opening predicts. `Pentagon` and `Hexagons` return true on all graded dimensions, by @prop:mcc-graded-symmetric. For sets with at most $3$ elements, `AllMaps` lists $|Z|^{|X| |Y|}$ maps, and `Curry` sends them one to one onto the $(|Z|^{|Y|})^{|X|}$ maps $X \to Z^Y$. For $|X| = |Y| = |Z| = 3$ both numbers are $3^9 = 19683$.
:::

::: solution exr:mcc-lean
The bijection of an adjunction is `homEquiv`:

```lean
import Mathlib.CategoryTheory.Monoidal.Closed.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] [MonoidalClosed C] (A X Y : C) :
    (A ⊗ X ⟶ Y) ≃ (X ⟶ (ihom A).obj Y) :=
  (ihom.adjunction A).homEquiv X Y
```

The counit of `ihom.adjunction A` is `ihom.ev A`, from $A \otimes [A, Y]$ to $Y$.
:::
