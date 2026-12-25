---
title: Solutions
---

## Check yourself

::: answer chk:mlch-opening
1. It moves $b$, $c$ and $d$ by $\alpha_{b, c, d}$, multiplied by $a$ from the left and by $e$ from the right.
2. One step leads to $a(b(c(de)))$. Two steps lead into it, from $((ab)c)(de)$ and from $(ab)((cd)e)$.
3. The step of the outer brackets, with $x = ab$, $y = cd$ and $z = e$, gives $(ab)((cd)e)$. The step inside the left factor gives $(a(b(cd)))e$.
:::

::: answer chk:mlch-formal
1. The plain word is $a, b, a$ and the normal form is $a \otimes (b \otimes a)$.
2. The words $a$, $I \otimes a$ and $a \otimes I$.
3. No. All parts of a formal expression keep the plain word, and $a, b$ and $b, a$ are different sequences.
4. No. The word of the source is $(x \otimes x) \otimes x$ and the word of the target is $x \otimes (x \otimes x)$. The arrow $1_X$ is not the value of a formal morphism between these two words.
:::

::: answer chk:mlch-cayley
1. For example the constant map $f(0) = f(1) = f(2) = 0$. For $x = 0$ and $y = 1$ we get $f(x + y) = 0$ and $f(x) + y = 1$. Each map that is not a rotation is an answer.
2. The maps $f(y) = wy$ that write a fixed string $w = f(\text{empty string})$ in front.
3. The pentagon for $A$, $X$, $Y$ and $Z$.
4. The composite $A \otimes (B \otimes -) = (A \otimes B) \otimes -$, with $\gamma = 1$.
:::

::: answer chk:mlch-strictification
1. In Step 2, for the equation with $\Lambda(\rho_A)$. The two equations of Kelly's theorem that we use also depend on it.
2. It is a strict functor, because $\varphi$ and $\varphi_0$ are identities. In general it is not an isomorphism of categories. Take $\mathrm{Mat}_K$ and an invertible $n \times n$ matrix $P_n$ for each $n$. The functor $F(n) = n$, $F(A) = P_n A P_m^{-1}$ with $\gamma_{m, n} = P_{mn}(P_m^{-1} \otimes 1)$ is a module endofunctor. If $F$ is not the identity functor, it is isomorphic to $\Lambda(1)$ but not equal to any $\Lambda(k)$.
3. The monoid $M$ is isomorphic to the monoid of the maps $f \colon M \to M$ with $f(xy) = f(x)y$, by $a \mapsto L_a$.
4. Yes. The two numbers of $e_i \otimes e_k \otimes e_l$ are $(i + km) + l(mn)$ and $i + (k + ln)m$, and they are equal.
:::

::: answer chk:mlch-coherence
1. Faithfulness is used in the last step, to go from $\Lambda(f) = \Lambda(g)$ to $f = g$. Strictness is used for $N(v)$, which has no brackets, so that $N(v) = N(w)$. It is used again in the claim, where the structure maps of $\mathcal{D}$ are identities.
2. Yes, both are formal morphisms $I \otimes I \to I$. The proof of the coherence theorem uses only the first two equations of @thm:mnct-kelly, so we could deduce the third one from it. The first two equations must be proved before.
3. For $a \otimes b$ and $c \otimes d$ the maps $n$ are identities. So $n_v = j_{(a, b), (c, d)} = (1 \otimes j_{b, (c, d)}) \circ \alpha_{a, b, c \otimes d} = \alpha_{a, b, c \otimes d}$.
4. Not of part 1, because $f$ is not formal. The equation is the naturality of $\alpha$, a case of part 2.
:::

::: answer chk:mlch-limits
1. The proof needs an object with $N \times N = N$ and with more than one map $N \to N$. For a finite set this forces $N$ to have at most one element, and then there is one map only.
2. The number $5$ stands for $(1, 1)$, since $6 = 2 \cdot 3$. The map sends this to $(2, 2)$, the number $4 \cdot 5 - 1 = 19$.
3. No. The exchange $\sigma$ is not formal.
4. Strictness gives the equation for $\beta$ without an associator. Skeletality gives $D_a \otimes D_b = D_{a + b}$, so that $\mu_{a, b}$ is an automorphism and has a scalar $\beta(a, b)$.
:::

::: answer chk:mlch-functors
1. One is $\varphi_{X, Y}$. The other is $F(\rho_X \otimes 1_Y) \circ \varphi_{X \otimes I, Y} \circ (\varphi_{X, I} \otimes 1) \circ ((1 \otimes \varphi_0) \otimes 1) \circ (\rho^{-1}_{F(X)} \otimes 1)$. They are equal by the third equation of @def:mcc-monoidal-functor and the naturality of $\varphi$.
2. The objects of $\mathcal{C}'$ are the finite sequences of elements of $M$. There is one morphism between two sequences if they have the same product in $M$, and none otherwise. The functor $G$ applies the homomorphism to each entry.
3. The factors are $c^{2 - 1}$ for $G(f)$ and $c^{1 - 3}$ for $G(g)$. Their product is $c^{-1} = c^{2 - 3}$, the factor of $G(g \circ f)$.
:::

::: answer chk:mlch-rewriting
1. The measure of $(ab)((cd)e)$ is $2 + 1 + 2 + 1 = 6$, and that of the last word is $4$. So there are at most two steps. Two steps are possible, one for $ab$ and one for $(cd)e$, and both are needed. So each route has two steps.
2. The results are $((ab)c)(de)$, $((ab)(cd))e$ and $((a(bc))d)e$. The first and the second start a pentagon, with the blocks $ab$, $c$, $d$, $e$. The second and the third start a pentagon with the blocks $a$, $b$, $c$, $d$. The first and the third start a square, since the third step happens inside the block $(ab)c$ of the first.
3. By @eq:mlch-normalize it is $c_{(a), b} \circ (c_{(), a} \otimes 1) \circ \alpha_{I, a, b}^{-1} = \alpha_{I, a, b}^{-1}$. The target is $(I \otimes a) \otimes b$.
4. No. The two sides are not formal morphisms between the same words, and the equation is false in general.
:::

## Exercises

::: solution exr:mlch-words
The plain words are $a, b, c, b$, then $a, a$, and the empty sequence. The normal forms are $a \otimes (b \otimes (c \otimes b))$, $a \otimes a$ and $I$. The plain words are different, so there is no formal morphism between two different words of the list.
:::

::: solution exr:mlch-which-formal
1. Both are formal, from the word $I \otimes (I \otimes a)$ to $I \otimes a$. So they are equal.
2. The exchange map is not formal, and the two maps are different on $e_1 \otimes e_2$.
3. They are not formal, since $f$ is any morphism. They are equal by the naturality of $\alpha$.
4. The first is formal. The second is not the value of a composite in $\mathcal{F}(S)$: the target word of the first factor is $t \otimes (t \otimes t)$, and the source word of the second is $(t \otimes t) \otimes t$. They are equal only if $\alpha_{T, T, T} = 1$, because $\alpha_{T, T, T}$ is invertible. In the first example of @sec:mlch-limits it is $-1$.
:::

::: solution exr:mlch-four
The words with their measures are $((ab)c)d$ with $3 + 2 + 1 = 6$, $(a(bc))d$ with $3 + 1 + 1 = 5$, $(ab)(cd)$ with $2 + 1 + 1 = 4$, $a((bc)d)$ with $1 + 2 + 1 = 4$, and $a(b(cd))$ with $3$. The steps are
$$ ((ab)c)d \to (a(bc))d \to a((bc)d) \to a(b(cd)) , \qquad ((ab)c)d \to (ab)(cd) \to a(b(cd)) . $$
These are the two routes, with $3$ and $2$ steps, and no other step exists. This is the pentagon.
:::

::: solution exr:mlch-strict-pentagon
1. All maps in both diagrams are identities, so both say $1 = 1$.
2. Naturality holds for all $a$, $l$ and $r$, because $M$ is commutative. The pentagon has two associators on one side and three on the other. A factor $1 \otimes a$ is $1 \cdot a = a$. So it says $a^2 = a^3$, and since $a$ is invertible, $a = 1$. The triangle says $l a = r$, so $l = r$. The answer is $a = 1$ and $l = r$, with any invertible element for $l$.
:::

::: solution exr:mlch-group-cayley
1. A functor $G \to G$ is a map $f$ of the set $G$. The isomorphism $\gamma$ is an identity, so $f(xy) = f(x) y$. The two rules hold, since all morphisms are identities. By @eq:mlch-equivariant and the text after it, the objects are the maps $L_a$. A natural transformation has identities as values, so the only morphisms are identities.
2. The functor $\Lambda$ sends $a$ to $L_a$. It is an equivalence between two categories with identity morphisms only, so it is a bijection on objects. It keeps the product and the unit. So $G$ is isomorphic to the monoid of the maps $L_a$.
3. Since $L_a \circ L_{a^{-1}} = L_1 = 1$, each $L_a$ is a permutation of the set $G$. This is the only place where we use inverses. For a monoid the maps $L_a$ need not be bijective.
:::

::: solution exr:mlch-loops
1. The identity $1_v$ is a formal morphism $v \to v$. By @thm:mlch-coherence $f = 1_v$, so $f(X) = 1$.
2. By part 1 the only formal morphism $a \otimes a \to a \otimes a$ has the identity as value. Take $u \neq 0$ in $V$. Then $c (u \otimes u) \neq u \otimes u$, since $u \otimes u \neq 0$ and $c \neq 1$.
3. The maps $(x \otimes y) \otimes z \mapsto x \otimes (y \otimes z)$ and $(x \otimes y) \otimes z \mapsto z \otimes (y \otimes x)$. They are different if $V$ has dimension at least $2$ and $W \neq 0$. The first is the associator, so it is formal. The second is not, since there is only one formal morphism $(a \otimes b) \otimes a \to a \otimes (b \otimes a)$. The two letters $a$ have the same value $V$, and the second map exchanges them.
:::

::: solution exr:mlch-free-monoid
1. A formal morphism $v \to w$ exists only if $\bar v = \bar w$, and the functor sends it to the identity of $\bar v$. We have $\overline{v \otimes w} = \bar v \, \bar w$ and $\bar I = ()$, so the functor is strict. It is full and faithful by @thm:mlch-coherence: there is exactly one morphism $v \to w$ if $\bar v = \bar w$, and none otherwise. It is surjective on objects, since $p$ is the plain word of $r(p)$. So it is an equivalence.
2. We need isomorphisms $r(p) \otimes r(q) \to r(p \, q)$, and there is exactly one formal choice, the map $j_{p, q}$ of the proof of @thm:mlch-coherence. For the unit take $1 \colon I \to r(())$. The three equations hold, since they are equations between formal morphisms. The functor is not strict: $r(a, b) \otimes r(c) = (a \otimes b) \otimes c$ is not the word $r(a, b, c)$.
3. An equivalence is full and faithful. Between $\bar v$ and $\bar w$ there is one morphism if they are equal and none otherwise. So the same holds for $v$ and $w$. The morphism is an isomorphism, as each formal morphism is.
:::

::: solution exr:mlch-invertible
1. In a skeletal category isomorphic objects are equal. So $A$ is invertible exactly if there is a $B$ with $A \otimes B = I = B \otimes A$. If $A$ and $A'$ are invertible with $B$ and $B'$, then $(A \otimes A') \otimes (B' \otimes B) = I$, and the same holds in the other order. The product is associative and $I$ is a unit, since the category is strict. So we have a group.
2. The proof of @prop:mlch-skeletal works with small changes. Put $D_a = F(K_a)$ and let $\beta(a, b)$ be the scalar of the automorphism $F(m_{a, b}) \circ \varphi$ of $D_a \otimes D_b = D_{ab}$. Scalars pass through the product by the same argument. The equation for $\beta$ becomes
$$ \beta(a, bc) \, \beta(b, c) = \omega(a, b, c) \, \beta(ab, c) \, \beta(a, b) , $$
so $\omega$ is the coboundary of $\beta$. We did not use the characteristic of $K$ or that $G$ is commutative.
3. Take the elements of $G$ as objects, with $\operatorname{End}(a) = K$ and with $0$ as the only morphism $a \to b$ for $a \neq b$. Let $a \otimes b = ab$, and let $\otimes$ be the product of $K$ on morphisms $s \colon a \to a$, $t \colon b \to b$. If one of the factors is $0$, the product is $0$. This is a strict monoidal category, and different objects are not isomorphic. The functor $a \mapsto K_a$, with $\varphi_{a, b} = m_{a, b}$ and $\varphi_0 = 1$, is strong monoidal because $\omega = 1$. It is full, faithful and essentially surjective.
:::

::: solution exr:mlch-left-module
1. Put $y = 1$. Then $f(x) = x f(1)$, so $f = R_a$ with $R_a(x) = xa$. We have $R_a(R_b(x)) = xba$, so $R_a \circ R_b = R_{ba}$.
2. The associator must go from $(A \otimes^{\mathrm{rev}} B) \otimes^{\mathrm{rev}} C = C \otimes (B \otimes A)$ to $(C \otimes B) \otimes A$. Take $\alpha_{C, B, A}^{-1}$. The left unit map of the new category is $\rho$, and the right one is $\lambda$. The pentagon and the triangle are those of $\mathcal{C}$ with the inverse arrows.
3. A left-module endofunctor of $\mathcal{C}$ is the same as a module endofunctor of $\mathcal{C}^{\mathrm{rev}}$, with $\gamma$ for $(X, Y)$ in the place of $\gamma$ for $(Y, X)$. So the rules of @def:mlch-module-endofunctor become
$$ F(\alpha_{X, Y, Z}^{-1}) \circ \gamma_{X, Y \otimes Z} \circ (1_X \otimes \gamma_{Y, Z}) = \gamma_{X \otimes Y, Z} \circ \alpha_{X, Y, F(Z)}^{-1} , \qquad F(\lambda_X) \circ \gamma_{I, X} = \lambda_{F(X)} . $$
For $F = - \otimes A$ take $\gamma_{X, Y} = \alpha_{X, Y, A}^{-1} \colon X \otimes (Y \otimes A) \to (X \otimes Y) \otimes A$. This is Step 1 of @thm:mlch-strictification for $\mathcal{C}^{\mathrm{rev}}$.
4. By @thm:mlch-strictification for $\mathcal{C}^{\mathrm{rev}}$, it is equivalent to $\mathcal{C}^{\mathrm{rev}}$, by $A \mapsto - \otimes A$. Part 1 shows the same change of order.
:::

::: solution exr:mlch-degree
1. A bracketing of $n$ letters has $n - 1$ products. Call the sequence of the letters of a product its block. A product other than the outer one is the left factor or the right factor of another product. If $x \otimes y$ is a left factor in $(x \otimes y) \otimes z$, there is a step from the word that removes the block of $x \otimes y$ and adds the block of $y \otimes z$. If $y \otimes z$ is a right factor in $x \otimes (y \otimes z)$, there is a step into the word, and the word at its start does not have the block of $y \otimes z$. So each of the $n - 2$ inner products gives one edge, and each edge at the word comes from one of them. The word at the other end has all blocks of the given word but one. So different products lead to different points, and there are $n - 2$ edges.
2. Each edge has two ends. So $V$ points have $V(n - 2)/2$ edges. For $n = 5$ this is $14 \cdot 3/2 = 21$, for $n = 6$ it is $42 \cdot 4/2 = 84$, and for $n = 7$ it is $132 \cdot 5/2 = 330$.
:::

::: solution exr:mlch-count
The results are in the table. The program counts the routes from a word as the sum over its next words, and keeps each result.

| Factors | Points | Edges | Routes | Shortest | Longest |
| --- | --- | --- | --- | --- | --- |
| 3 | 2 | 1 | 1 | 1 | 1 |
| 4 | 5 | 5 | 2 | 2 | 3 |
| 5 | 14 | 21 | 9 | 3 | 6 |
| 6 | 42 | 84 | 98 | 4 | 10 |
| 7 | 132 | 330 | 2981 | 5 | 15 |

The last two columns are $n - 2$ and $(n - 1)(n - 2)/2$, and the edges agree with @exr:mlch-degree. The test `TestGraph` checks all of these numbers.
:::

::: solution exr:mlch-lean
The proof by hand is the one of @ex:mlch-one-line. The lemma `leftUnitor_tensor_hom` is the first equation of @thm:mnct-kelly in the form $\lambda_{B \otimes C} = (\lambda_B \otimes 1_C) \circ \alpha_{I, B, C}^{-1}$. Then the two associators $\alpha_{I, B, C}$ cancel. The naturality of $\alpha$ moves $\lambda_B$ to the front, and the triangle ends the proof.

```lean
import Mathlib.Tactic.CategoryTheory.Monoidal.Basic
open CategoryTheory MonoidalCategory

example {V : Type*} [Category V] [MonoidalCategory V] (A B C : V) :
    (ρ_ A).hom ▷ B ▷ C ≫ (α_ A B C).hom =
      (α_ A (𝟙_ V) B).hom ▷ C ≫ (α_ A (𝟙_ V ⊗ B) C).hom ≫
        A ◁ (α_ (𝟙_ V) B C).hom ≫ A ◁ (λ_ (B ⊗ C)).hom := by
  monoidal

example {V : Type*} [Category V] [MonoidalCategory V] (A B C : V) :
    (ρ_ A).hom ▷ B ▷ C ≫ (α_ A B C).hom =
      (α_ A (𝟙_ V) B).hom ▷ C ≫ (α_ A (𝟙_ V ⊗ B) C).hom ≫
        A ◁ (α_ (𝟙_ V) B C).hom ≫ A ◁ (λ_ (B ⊗ C)).hom := by
  rw [← whiskerLeft_comp, leftUnitor_tensor_hom, Iso.hom_inv_id_assoc,
    ← associator_naturality_middle, ← comp_whiskerRight_assoc,
    MonoidalCategory.triangle]
```

The first proof does not tell you which axioms it uses. The second one shows them in the order of the text.
:::

::: solution exr:mlch-unit-rule
Take @eq:mlch-module-pentagon for the objects $X$, $I$, $Z$ and compose with $F(1_X \otimes \lambda_Z)$. On the left-hand side the triangle gives $F(1_X \otimes \lambda_Z) \circ F(\alpha_{X, I, Z}) = F(\rho_X \otimes 1_Z)$. By the naturality of $\gamma$ for $\rho_X$ we get
$$ F(\rho_X \otimes 1_Z) \circ \gamma_{X \otimes I, Z} \circ (\gamma_{X, I} \otimes 1_Z) = \gamma_{X, Z} \circ \bigl( (F(\rho_X) \circ \gamma_{X, I}) \otimes 1_Z \bigr) . $$
On the right-hand side the naturality of $\gamma$ for $\lambda_Z$ and the triangle for $F(X)$ and $Z$ give
$$ F(1_X \otimes \lambda_Z) \circ \gamma_{X, I \otimes Z} \circ \alpha_{F(X), I, Z} = \gamma_{X, Z} \circ (1_{F(X)} \otimes \lambda_Z) \circ \alpha_{F(X), I, Z} = \gamma_{X, Z} \circ (\rho_{F(X)} \otimes 1_Z) . $$
Since $\gamma_{X, Z}$ is an isomorphism, $(F(\rho_X) \circ \gamma_{X, I}) \otimes 1_Z = \rho_{F(X)} \otimes 1_Z$ for all $Z$. Put $Z = I$. By the naturality of $\rho$, two morphisms $g$ and $h$ with $g \otimes 1_I = h \otimes 1_I$ are equal. This gives @eq:mlch-module-unit.
:::

::: solution exr:mlch-termination
1. Let $m(w)$ be the sum, over all products $u \otimes v$ in $w$, of the number of letters of $u$, where each $I$ counts as a letter. A step for the associator lowers $m$ by the number of letters of $x$, as in @prop:mlch-routes. The step $I \otimes x \to x$ removes a product with a left factor of one letter. The step $x \otimes I \to x$ removes a product with the left factor $x$. Both take one letter away, so the left factors of the products around this part do not get larger. So $m$ falls by at least $1$ in each case.
2. We use induction on the number of letters. A word with one letter is $s = r(s)$ or $I = r(())$. Let no step start at $w = u \otimes v$. Then $u$ is not a product, because of the first kind of step, and $u \neq I$, because of the second. So $u = s$ is a letter of $S$. No step starts at $v$, so $v = r(p)$ for some $p$. If $p = ()$, then $v = I$, and the third kind of step is possible. So $p \neq ()$ and $w = s \otimes r(p) = r(s \, p)$.
3. Since $m \ge 0$, there are at most $m(v)$ steps, and the sequence ends at a word $w$ from which no step starts. By part 2, $w = r(p)$ for some $p$. Steps do not change the plain word, so $p = \bar w = \bar v$.
:::

::: solution exr:mlch-composite-functor
Let $\varphi$, $\varphi'$ and $\varphi''$ be the structures of $F$, $F'$ and $F'' = F' \circ F$. Then $\varphi''_{A, B} = F'(\varphi_{A, B}) \circ \varphi'_{F(A), F(B)}$ and $\varphi''_0 = F'(\varphi_0) \circ \varphi'_0$. We claim that the standard maps of @eq:mlch-standard-map satisfy
$$ \varphi''_v = F'(\varphi_v) \circ \varphi'_v $$
for each word $v$, where $\varphi'_v$ is the standard map of $F'$ for the objects $F(X_s)$. For a letter all three maps are identities, and for $I$ it is the formula for $\varphi''_0$. For a product, the naturality of $\varphi'$ gives
$$ \begin{aligned} \varphi''_{v \otimes w} &= F'(\varphi_{v(X), w(X)}) \circ \varphi'_{F(v(X)), F(w(X))} \circ \bigl( F'(\varphi_v) \otimes F'(\varphi_w) \bigr) \circ (\varphi'_v \otimes \varphi'_w) \\ &= F'(\varphi_{v(X), w(X)}) \circ F'(\varphi_v \otimes \varphi_w) \circ \varphi'_{v(FX), w(FX)} \circ (\varphi'_v \otimes \varphi'_w) = F'(\varphi_{v \otimes w}) \circ \varphi'_{v \otimes w} . \end{aligned} $$
On objects both functors apply $F' \circ F$ to each entry. For a morphism $f \colon \mathbf{X} \to \mathbf{Y}$ we get
$$ G_{F'}(G_F(f)) = \varphi_{F\mathbf{Y}}'^{-1} \circ F' \bigl( \varphi_{\mathbf{Y}}^{-1} \circ F(f) \circ \varphi_{\mathbf{X}} \bigr) \circ \varphi'_{F\mathbf{X}} = \varphi_{\mathbf{Y}}''^{-1} \circ F''(f) \circ \varphi''_{\mathbf{X}} = G_{F''}(f) . $$
:::

::: hint exr:mlch-direct
By @exr:mlch-termination each word has routes to its normal form. Show by induction on $m$ that all of them give the same formal morphism. Two steps from one word that overlap are of these kinds:

- two associators, closed by the pentagon;
- $(I \otimes y) \otimes z$, $(x \otimes I) \otimes z$ and $(x \otimes y) \otimes I$, each with an associator and with the removal of the unit, closed by the first equation of @thm:mnct-kelly, by the triangle and by the second equation of @thm:mnct-kelly;
- $I \otimes I$ with the two ways to remove a unit, closed by $\lambda_I = \rho_I$.

All other pairs give squares, by the naturality of $\alpha$, $\lambda$ and $\rho$ and since $\otimes$ is a functor.
:::
