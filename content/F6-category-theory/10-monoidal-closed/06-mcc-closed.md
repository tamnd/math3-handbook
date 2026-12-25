---
title: Closed categories
---

In $\mathsf{Set}$ a map $X \times A \to B$ is the same as a map $X \to B^A$ (@prop:adj-exponential). This section asks for the same property in a monoidal category: the functor $- \otimes A$ must have a right adjoint.

## The internal hom

::: definition def:mcc-closed (Closed monoidal category)
A monoidal category $\mathcal{C}$ is a **closed monoidal category** when for each object $A$ the functor $- \otimes A \colon \mathcal{C} \to \mathcal{C}$ has a right adjoint $[A, -]$. So there are bijections
$$ \mathcal{C}(X \otimes A, Y) \cong \mathcal{C}(X, [A, Y]) , $$ {#eq:mcc-closed}
natural in $X$ and $Y$. The object $[A, Y]$ is the **internal hom** of $A$ and $Y$. The counit of the adjunction is the evaluation $\operatorname{ev} \colon [A, Y] \otimes A \to Y$.
:::

::: lean def:mcc-closed
:::

By @thm:adj-unique the right adjoint is unique up to a unique isomorphism, so being closed is a property of a monoidal category. For a morphism $u \colon A' \to A$, the transpose of $\operatorname{ev} \circ (1_{[A, Y]} \otimes u) \colon [A, Y] \otimes A' \to Y$ is a morphism $[A, Y] \to [A', Y]$. So the internal hom is a functor $\mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathcal{C}$, like the hom-functor. Mathlib asks for a right adjoint of $A \otimes -$ instead. In a symmetric monoidal category the braiding turns one form into the other.

::: theorem thm:mcc-vect-closed (Vector spaces are closed)
Let $K$ be a field. The monoidal category $(\mathsf{Vect}_K, \otimes, K)$ is closed, with $[V, W] = \operatorname{Hom}(V, W)$, the space of linear maps, and with $\operatorname{ev}(f \otimes v) = f(v)$.
:::

::: proof
By the universal property of the tensor product (@thm:tp-universal), the linear maps $U \otimes V \to W$ correspond to the bilinear maps $\beta \colon U \times V \to W$, by $h \mapsto (u, v) \mapsto h(u \otimes v)$. A map $\beta$ is bilinear exactly when each $\beta(u, -)$ is linear and $u \mapsto \beta(u, -)$ is a linear map $U \to \operatorname{Hom}(V, W)$. The composite bijection is
$$ \varphi(h)(u)(v) = h(u \otimes v) . $$
For linear maps $a \colon U' \to U$ and $k \colon W \to W'$, both $\varphi(k \circ h \circ (a \otimes 1_V))(u')(v)$ and $(k \circ \varphi(h)(a(u')))(v)$ equal $k(h(a(u') \otimes v))$. This is @eq:adj-natural, so $\varphi$ is an adjunction. Its counit is $\varphi^{-1}(1_{\operatorname{Hom}(V, W)})$, the map $f \otimes v \mapsto f(v)$.
:::

::: lean thm:mcc-vect-closed
:::

The same proof works for abelian groups with $\operatorname{Hom}(A, B)$ and for modules over a commutative ring. @fig:mcc-evaluation shows the evaluation for $\mathbb{Q}^2$ as a matrix.

::: figure fig:mcc-evaluation {fig=f6-mcc-evaluation width=0.95}
The evaluation morphism of an exponential object in $\mathsf{Set}$ and of the internal hom in $\mathsf{Vect}_{\mathbb{Q}}$. (a) The map $\operatorname{ev} \colon Z^Y \times Y \to Z$ for $Y = \{0, 1\}$ and $Z = \{0, 1\}$. A row is a map $g \colon Y \to Z$, written as the pair $(g(0), g(1))$, and the entry in the column $y$ is $\operatorname{ev}(g, y) = g(y)$. (b) The linear map $\operatorname{ev} \colon \operatorname{Hom}(\mathbb{Q}^2, \mathbb{Q}^2) \otimes \mathbb{Q}^2 \to \mathbb{Q}^2$ as a $2 \times 8$ matrix. The basis vector $E_{ij} \otimes e_k$ goes to $e_i$ when $j = k$ and to $0$ otherwise, where $E_{ij}$ is the matrix unit. The program checks that $\operatorname{ev}(A \otimes v) = A v$ for all integer matrices $A$ and vectors $v$ with entries from $-2$ to $2$. It checks in $\mathsf{Set}$ that $f = \operatorname{ev} \circ (\hat{f} \times 1_Y)$ for all $16$ maps $f \colon Y \times Y \to Z$.
:::

Not every monoidal category is closed. In $(\mathsf{Set}, +, \varnothing)$ the functor $- + A$ would be a left adjoint, and a left adjoint preserves colimits (@thm:adj-preserves-limits), such as the initial object. But $\varnothing + A \cong A$ is not initial when $A$ is not empty.

A partially ordered set with a top element $1$ and the meets $a \wedge b$ is a monoidal category, since in a poset all diagrams commute. It is closed when for all $a$ and $b$ there is an element $a \Rightarrow b$ with
$$ c \wedge a \le b \iff c \le (a \Rightarrow b) . $$
If the poset also has finite joins, it is a Heyting algebra. In a Boolean algebra $a \Rightarrow b = \neg a \vee b$. The open sets of a space form a Heyting algebra, in which $U \Rightarrow V$ is the interior of $(X \setminus U) \cup V$.

## Cartesian closed categories

In $\mathsf{Set}$ and in a Heyting algebra the tensor product is the product. This case has its own name.

::: definition def:mcc-cartesian-closed (Cartesian closed category)
A category $\mathcal{C}$ with finite products is a **cartesian closed category** when for each object $A$ the functor $- \times A$ has a right adjoint. Its value $B^A$ at an object $B$ is the **exponential object**, and the counit is $\operatorname{ev} \colon B^A \times A \to B$. Explicitly, for each morphism $f \colon X \times A \to B$ there is exactly one morphism $\hat{f} \colon X \to B^A$ with
$$ \operatorname{ev} \circ (\hat{f} \times 1_A) = f . $$ {#eq:mcc-transpose}
:::

::: lean def:mcc-cartesian-closed
:::

The explicit form is the dual of the universal arrow form of the adjunction (@thm:adj-universal-arrows). So a cartesian closed category is a closed monoidal category whose tensor product is the product.

::: theorem thm:mcc-set-ccc (Sets are cartesian closed)
The category $\mathsf{Set}$ is cartesian closed, with $B^A$ the set of all maps $A \to B$ and $\operatorname{ev}(g, a) = g(a)$.
:::

::: proof
Part 1 of @prop:adj-exponential gives the adjunction $- \times A \dashv (-)^A$ by $f \mapsto \hat{f}$, where $\hat{f}(x)(a) = f(x, a)$. By @eq:adj-transpose its counit is the transpose of $1_{B^A}$, the map $(g, a) \mapsto g(a)$.
:::

::: lean thm:mcc-set-ccc
:::

@exr:mcc-prove-set-ccc checks @eq:mcc-transpose by elements. A computer stores a map of finite sets as the table of its values, and the algorithm passes between the two tables.

::: algorithm alg:mcc-curry (Currying and uncurrying)
1. let $f$ be the table of a map $X \times Y \to Z$, with $f(x, y)$ at the place $x |Y| + y$
2. for each $x$ in $X$
3. | let $\hat{f}(x)$ be the code $\sum_y f(x, y) |Z|^y$ of the map $y \mapsto f(x, y)$
4. return $\hat{f}$; for the inverse, list $\operatorname{ev}(g(x), y)$ for all $x$ and $y$
:::

::: lean alg:mcc-curry
:::

```go file=examples/F6/monoidal/monoidal.go region=curry
g := make([]int, nx)
for x := 0; x < nx; x++ {
    g[x] = Code(f[x*ny:(x+1)*ny], nz) // the map y ↦ f(x, y), as an element of Z^Y
}
```

The code is the number $g(0) + g(1) |Z| + g(2) |Z|^2 + \dots$, so $Z^Y$ is the set $\{0, \dots, |Z|^{|Y|} - 1\}$. The tests check that `Curry` is inverse to `Uncurry` on the $81$ maps of @fig:mcc-curry.

The category $\mathsf{Cat}$ of small categories is cartesian closed. The exponential $\mathcal{B}^{\mathcal{A}}$ is the functor category $[\mathcal{A}, \mathcal{B}]$ (@def:fnt-functor-category), with $\operatorname{ev}(F, a) = F(a)$ (@exr:mcc-cat-ccc).

## Presheaves

Presheaves on a small category $\mathcal{C}$ (@def:yon-presheaf) are the third instance. Their products are computed at each object (@thm:lim-pointwise). Suppose that an exponential $G^F$ exists. By the Yoneda lemma (@thm:yon-lemma) and the adjunction,
$$ G^F(c) \cong \operatorname{Nat}(y(c), G^F) \cong \operatorname{Nat}(y(c) \times F, G) . $$
So there is only one candidate.

::: theorem thm:mcc-presheaf-ccc (Presheaves are cartesian closed)
Let $\mathcal{C}$ be a small category. The category of presheaves on $\mathcal{C}$ is cartesian closed, with $G^F(c) = \operatorname{Nat}(y(c) \times F, G)$ and $\operatorname{ev}_c(\theta, s) = \theta_c(1_c, s)$. A morphism $u \colon c' \to c$ acts on $G^F$ by $\theta \mapsto \theta \circ (y(u) \times 1_F)$.
:::

::: proof
For $x \in X(c)$, let $\tilde{x} \colon y(c) \to X$ be the natural transformation with $\tilde{x}_c(1_c) = x$ (@thm:yon-lemma). For $h \colon X \times F \to G$, let $\hat{h}_c(x) = h \circ (\tilde{x} \times 1_F)$. For $g \colon X \to G^F$, let $\check{g}_c(x, s) = g_c(x)_c(1_c, s)$. The two maps are inverse to each other, by the Yoneda lemma, and $\check{g} = \operatorname{ev} \circ (g \times 1_F)$. @exr:mcc-prove-presheaf checks the details.
:::

::: lean thm:mcc-presheaf-ccc
:::

For $\mathcal{C}$ with one object and one morphism, this is $\mathsf{Set}$ again. For a group $H$ as a category, a presheaf is a right action $x \mapsto x h$ of $H$ on a set. The rule $h \cdot x = x h^{-1}$ turns it into a left action, so the presheaves are the $H$-sets. The exponential of two $H$-sets is the set of all maps between them, and $h$ acts on a map $f$ by $x \mapsto h f(h^{-1} x)$.

## Spaces

The category $\mathsf{Top}$ is not cartesian closed. The proof uses the quotient map $q \colon \mathbb{R} \to \mathbb{R}/\mathbb{Z}$ that collapses the integers to one point $\ast$. It is the coequalizer of the inclusion $\mathbb{Z} \to \mathbb{R}$ and the constant map $0$ (@ex:lim-coequalizers).

::: proposition prop:mcc-top-not-ccc (Spaces are not cartesian closed) {lean="none: the proof that the product of the quotient map with the identity of the rationals is not a quotient map builds an explicit open set that is a union of fibres, which is long"}
The functor $- \times \mathbb{Q} \colon \mathsf{Top} \to \mathsf{Top}$ has no right adjoint, since $q \times 1_{\mathbb{Q}}$ is not a quotient map.
:::

::: proof
A left adjoint preserves coequalizers (@thm:adj-preserves-limits). So if $- \times \mathbb{Q}$ had a right adjoint, $q \times 1$ would be a coequalizer in $\mathsf{Top}$, and so a quotient map by @ex:lim-coequalizers. It is enough to find an open set $U \subseteq \mathbb{R} \times \mathbb{Q}$ that is a union of fibres of $q \times 1$ and whose image is not open. Let $c_n = \sqrt{2} / (2 n)$ for $n \ge 1$, an irrational number, and let
$$ U_n = \{ (x, y) : |x - n| < 1/4 \text{ and } |x - n| < |y - c_n| \} , \qquad U = ((-\infty, 1/2) \times \mathbb{Q}) \cup \bigcup_{n \ge 1} U_n . $$
Each $(n, y)$ with $y$ rational is in $U_n$, since $y \ne c_n$. So $U$ contains $\mathbb{Z} \times \mathbb{Q}$, and $U$ is a union of fibres. It is open, since strict inequalities define it.

The image contains $(\ast, 0)$. If it were open, it would contain a set $V \times ((-\delta, \delta) \cap \mathbb{Q})$ with $V$ open and $\ast \in V$. Then $q^{-1}(V)$ is open and contains each integer $n$, so it contains an interval $(n - \varepsilon_n, n + \varepsilon_n)$. Choose $n$ with $c_n < \delta / 2$, and choose a rational $y$ with $|y - c_n|$ less than $\varepsilon_n$, $1/4$ and $\delta / 2$. Put $x = n + |y - c_n|$.

Then $x \in q^{-1}(V)$ and $|y| < \delta$, so $(q(x), y)$ is in the image. But $x$ is not an integer, so $(x, y)$ itself must be in $U$. It is not in $U_n$, since $|x - n| = |y - c_n|$. It is not in $U_m$ for $m \ne n$, or in $(-\infty, 1/2) \times \mathbb{Q}$, since $x \in (n, n + 1/4)$. This contradiction shows that the image is not open.
:::

@fig:mcc-not-ccc draws $U$ near four integers.

::: figure fig:mcc-not-ccc {fig=f6-mcc-not-ccc width=0.95}
The product of a quotient map with $\mathbb{Q}$ need not be a quotient map, in outline. (a) The quotient map $q \colon \mathbb{R} \to \mathbb{R}/\mathbb{Z}$ that collapses the integers to one point $\ast$. The space $\mathbb{R}/\mathbb{Z}$ is a bouquet of circles, one for each interval $[n, n + 1]$. (b) An open set $U$ of $\mathbb{R} \times \mathbb{Q}$ that contains $\mathbb{Z} \times \mathbb{Q}$, drawn for $n = 1, 2, 3, 4$. Near $\{n\} \times \mathbb{Q}$ the set $U$ is the region $|x - n| < |y - c_n|$ with $c_n = \sqrt{2}/(2n)$, pinched at the irrational height $c_n$. The set $U$ is a union of fibres of $q \times 1$, but its image is not open near $(\ast, 0)$: each band $|y| < \delta$ contains points $(x, y)$ with $|y - c_n| \le |x - n| < 1/4$, which are outside $U$. The program checks with exact rational arithmetic that $U$ contains $\{n\} \times \mathbb{Q}$ at sample heights, and finds such points outside $U$ for $\delta = 1/2^k$ with $k$ up to $6$.
:::

Some spaces still have an exponential, by the exponential law of G1.

::: proposition prop:mcc-exponential-law (Locally compact spaces are exponentiable)
Let $A$ be a locally compact Hausdorff space. Then $- \times A \colon \mathsf{Top} \to \mathsf{Top}$ has the right adjoint $C(A, -)$, with the compact-open topology, and its counit is the evaluation map.
:::

::: proof
This is part 2 of @prop:adj-exponential, which rests on G1, @thm:fsp-exponential-law. The counit sends $(g, a)$ to $g(a)$, and it is continuous by G1, @thm:fsp-evaluation.
:::

::: lean prop:mcc-exponential-law
:::

To get a cartesian closed category of spaces, topologists replace $\mathsf{Top}$ by the compactly generated spaces of @exr:lim-compactly-generated, with a modified product.

## Products distribute over sums

::: proposition prop:mcc-distributive (Distributivity)
Let $\mathcal{C}$ be a cartesian closed category with finite coproducts. Then the morphism $(A \times C) + (B \times C) \to (A + B) \times C$ given by $i_1 \times 1_C$ and $i_2 \times 1_C$ is an isomorphism, and $0 \times C$ is an initial object.
:::

::: proof
The functor $- \times C$ is a left adjoint, so it preserves coproducts and initial objects (@thm:adj-preserves-limits). So $(A + B) \times C$ with $i_1 \times 1_C$ and $i_2 \times 1_C$ is a coproduct of $A \times C$ and $B \times C$. The morphism of the statement compares two coproducts, so it is an isomorphism.
:::

::: lean prop:mcc-distributive
:::

In a category with a zero object $0$, the terminal object is $0$, so $C \cong 0 \times C$, and $0 \times C$ would be initial. So $\mathsf{Vect}_K$, $\mathsf{Ab}$ and $\mathsf{Grp}$ are not cartesian closed. The vector spaces are closed for $\otimes$, and not for the product $\oplus$.

::: check chk:mcc-closed
1. Let $h \colon K^2 \otimes K^2 \to K$ be the linear map with $h(u \otimes v) = u_1 v_1 + u_2 v_2$. Find its transpose $\varphi(h) \colon K^2 \to \operatorname{Hom}(K^2, K)$.
2. Let $f \colon \{0, 1, 2\} \times \{0, 1\} \to \{0, 1, 2\}$ be $f(x, a) = x + a \bmod 3$. Write $\hat{f}(x)$ as a pair for each $x$.
3. In the Heyting algebra of open sets of $\mathbb{R}$, find $U \Rightarrow \varnothing$ for $U = (0, \infty)$, and check that $U \cup (U \Rightarrow \varnothing) \ne \mathbb{R}$.
:::
