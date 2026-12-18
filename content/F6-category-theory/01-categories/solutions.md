---
title: Solutions
---

## Check yourself

::: answer chk:cat-opening
1. $\varphi(ab) = \varphi(a)\varphi(b) = (1\,2)(1\,2\,3)$. Multiplying from right to left, as in A3, gives $1 \mapsto 2 \mapsto 1$, $2 \mapsto 3 \mapsto 3$ and $3 \mapsto 1 \mapsto 2$, so $\varphi(ab) = (2\,3)$.
2. $\Phi(x^3 + 2x) = 27 + 6 = 33 = 5$ in $\mathbb{Z}/7$.
3. $2 \vee 3 = 6$, and the $c$ with $2 \le c$ and $3 \le c$ are $6$ and $12$. Both satisfy $6 \le c$.
:::

::: answer chk:cat-definition
1. The identity map of $\mathbb{Z}/3$. It is a homomorphism, since it sends $a + b$ to $a + b$.
2. Exactly when $g \circ f = 1_X$.
3. No. They have the same values, but their targets $\{0\}$ and $\{0, 1\}$ differ, so they are different morphisms.
:::

::: answer chk:cat-small
1. The divisors $1, 2, 4, 8$ form a chain, so there is one morphism $d \to e$ for each pair $d \le e$: $4 + 3 + 2 + 1 = 10$ morphisms.
2. There is one morphism from $2$ to $0$, the empty $0 \times 2$ matrix. A $3 \times 2$ matrix goes from $2$ to $3$.
3. No. It has two identities and the two morphisms $x \to y$ and $y \to x$, so $4$ morphisms, while $\mathsf{2}$ has $3$. Its two objects are isomorphic, and those of $\mathsf{2}$ are not.
4. $1 \circ 1 = 1$, and $1 \circ 0 = 0 \circ 1 = 0 \circ 0 = 0$.
:::

::: answer chk:cat-isomorphisms
1. The invertible elements of $(\mathbb{Z}/6, \cdot)$: $1$ and $5$, since $5 \cdot 5 = 25 = 1$.
2. In $\mathsf{Set}$, yes: it is a bijection with inverse $x \mapsto \sqrt[3]{x}$. In $\mathsf{Top}$, yes: the cube root is continuous, so the map is a homeomorphism. In $\mathsf{Vect}_{\mathbb{R}}$ the question does not arise: the map is not linear, so it is not a morphism.
3. Let $f(n) = n + 1$ and $g(n) = \max(n - 1, 0)$. Then $g \circ f = 1_{\mathbb{N}}$, but $(f \circ g)(0) = 1$.
:::

::: answer chk:cat-mono-epi
1. In a thin category every morphism is mono and epi, so $2 \to 4$ is both. It is not split: a retraction or a section would be a morphism $4 \to 2$, and $4$ does not divide $2$.
2. Yes. The proof of @thm:cat-epi-ring works: a ring homomorphism $f$ from $\mathbb{Z}[\tfrac12]$ has $f(1/2^k) = f(2)^{-k}$, so it is fixed by its values on $\mathbb{Z}$.
3. The inclusion $\varnothing \to \{0\}$.
:::

::: answer chk:cat-constructions
1. "$f \circ g$ is an epimorphism, so $f$ is an epimorphism." It is true: from $a \circ f = b \circ f$ we get $a \circ f \circ g = b \circ f \circ g$, so $a = b$.
2. $3 \cdot 6 = 18$, one for each pair of a morphism of $\mathsf{2}$ and a morphism of $\mathsf{3}$.
3. The divisors of $6$: the objects $1$, $2$, $3$ and $6$, each with its one morphism to $6$.
:::

::: answer chk:cat-size
1. Yes. The open sets of $\mathbb{R}$ are elements of the power set of $\mathbb{R}$, so they form a set.
2. Yes. $\mathsf{B}M$ has one object, for every monoid $M$.
3. The linear maps $V \to W$ form a subset of the set of functions $V \to W$.
:::

## Exercises

::: solution exr:cat-divisors-of-6
There are $9$ morphisms: the identities of $1, 2, 3, 6$, and $1 \to 2$, $1 \to 3$, $1 \to 6$, $2 \to 6$, $3 \to 6$. The composites that do not involve an identity are
$$ (2 \to 6) \circ (1 \to 2) = (1 \to 6), \qquad (3 \to 6) \circ (1 \to 3) = (1 \to 6) . $$
All other composites contain an identity and are given by the identity laws. The square with corners $1, 2, 3, 6$ commutes. It has to, since the category is thin and both paths are morphisms $1 \to 6$.
:::

::: solution exr:cat-n-plus-isos
An isomorphism of $\mathsf{B}M$ is an invertible element of $M$. In $(\mathbb{N}, +)$ only $0$ has an inverse, since $m + n = 0$ forces $m = n = 0$. In $(\mathbb{Z}, +)$ every element is invertible. In $(\mathbb{Z}, \cdot)$ only $1$ and $-1$ are. So only $\mathsf{B}(\mathbb{Z}, +)$ is a groupoid.
:::

::: solution exr:cat-two-objects
The only composites are within $\mathcal{C}(a, a)$ and within $\mathcal{C}(b, b)$, and each is a monoid under composition. Conversely, two monoids $M$ and $N$ give such a category with $\mathcal{C}(a, a) = M$ and $\mathcal{C}(b, b) = N$. So the categories are the pairs of monoids, each drawn as $\mathsf{B}M$ and $\mathsf{B}N$ side by side. One is a groupoid exactly when $M$ and $N$ are groups. It has exactly two morphisms exactly when $M$ and $N$ are trivial, and then it is the discrete category on $\{a, b\}$.
:::

::: solution exr:cat-opposite-poset
The opposite has the same objects, and a morphism $x \to y$ of the opposite is a morphism $y \to x$ of $P$. There is one exactly when $y \le x$, that is $x \ge y$. Both categories are thin, so composites and identities agree. The opposite of $\mathsf{2}$ is the category of $1 < 0$, which has the same shape as $\mathsf{2}$, with the names of the objects swapped.
:::

::: solution exr:cat-one-sided-identity
Take $f = 1_X$. The hypothesis gives $e \circ 1_X = 1_X$. The identity law for $1_X$ gives $e \circ 1_X = e$. So $e = 1_X$.
:::

::: solution exr:cat-left-right-inverse
$g = g \circ 1_Y = g \circ (f \circ h) = (g \circ f) \circ h = 1_X \circ h = h$. So $g$ satisfies both $g \circ f = 1_X$ and $f \circ g = 1_Y$, and it is an inverse of $f$.
:::

::: solution exr:cat-mono-ring
If $m \colon A \to B$ is injective and $m \circ g = m \circ h$, then $g(w) = h(w)$ for each $w$, so $g = h$. Conversely, let $m$ be a monomorphism and $a \neq a'$ in $A$. By the universal property of the polynomial ring (A4, @prop:pring-universal) there are ring homomorphisms $g, h \colon \mathbb{Z}[t] \to A$ with $g(t) = a$ and $h(t) = a'$, and $g \neq h$. If $m(a) = m(a')$, then $m \circ g$ and $m \circ h$ are ring homomorphisms $\mathbb{Z}[t] \to B$ that send $t$ to the same element. By the uniqueness in the same property they are equal, and since $m$ is a monomorphism, $g = h$, which is false. So $m(a) \neq m(a')$. The proof uses that a ring homomorphism from $\mathbb{Z}[t]$ is fixed by the image of $t$, and that any image can occur. This holds also when $A$ is not commutative, since integers commute with every element.
:::

::: solution exr:cat-epi-set
If $e \colon X \to Y$ is surjective and $g \circ e = h \circ e$, then each $y$ is $e(x)$ for some $x$, so $g(y) = g(e(x)) = h(e(x)) = h(y)$. If $e$ misses $y_0$, let $g \colon Y \to \{0, 1\}$ be $1$ at $y_0$ and $0$ elsewhere, and let $h$ be the constant map $0$. Then $g \circ e = h \circ e = 0$, but $g \neq h$. In $\mathsf{FinSet}$ the same proof works when $X$ and $Y$ are finite, because the test object $\{0, 1\}$ is finite, so $g$ and $h$ are morphisms of $\mathsf{FinSet}$.
:::

::: solution exr:cat-gaussian
A surjective ring homomorphism cancels on the right, as a surjective function does. For the inclusion $\iota \colon \mathbb{Z} \to \mathbb{Z}[i]$, let $g$ be the identity of $\mathbb{Z}[i]$ and let $h$ be complex conjugation, $h(a + bi) = a - bi$. Both are ring homomorphisms, they agree on $\mathbb{Z}$, and $g(i) \neq h(i)$. So $\iota$ is not an epimorphism. The difference from $\mathbb{Z} \to \mathbb{Q}$ is that $1/n$ is fixed by $n$ as its inverse, while $i$ is fixed by $\mathbb{Z}$ only up to the choice of a square root of $-1$.
:::

::: solution exr:cat-split-ab
1. Let $e \colon V \to W$ be surjective and linear. Choose a basis $(w_j)$ of $W$ and vectors $v_j$ with $e(v_j) = w_j$. The linear map $s$ with $s(w_j) = v_j$ satisfies $e \circ s = 1_W$, since both sides agree on a basis.
2. The inclusion is injective, so it is a monomorphism. A retraction would be a homomorphism $r \colon \mathbb{Q} \to \mathbb{Z}$ with $r(1) = 1$. But $r(1) = 2^k r(1/2^k)$ is divisible by $2^k$ for every $k$, so $r(1) = 0$.
3. The quotient $\mathbb{Z} \to \mathbb{Z}/2$. A section would be a homomorphism $s \colon \mathbb{Z}/2 \to \mathbb{Z}$ with $s(1) \neq 0$, but $2s(1) = s(0) = 0$ forces $s(1) = 0$.
:::

::: solution exr:cat-fields-initial
A ring homomorphism $\mathbb{Z} \to R$ must send $1$ to $1$, so it sends $n$ to $n \cdot 1$, and this map is a ring homomorphism. So there is exactly one, and $\mathbb{Z}$ is initial in $\mathsf{Ring}$. Suppose a field $F$ were initial in the category of fields. Then there are homomorphisms $F \to \mathbb{Q}$ and $F \to \mathbb{F}_2$. A homomorphism of fields is injective, and $p \cdot 1 = 0$ holds in the source exactly when it holds in the target. So $F$ would have characteristic $0$ and characteristic $2$, which is impossible. In the fields of characteristic $p$, the prime field $\mathbb{F}_p$ is initial: each such field contains one copy of it, and a homomorphism from $\mathbb{F}_p$ is fixed by $1 \mapsto 1$.
:::

::: solution exr:cat-monoids-three
Write $G$ for the group of invertible elements.

1. $G$ has $3$ elements: the group $\mathbb{Z}/3$.
2. $G = \{1, a\}$ with $a^2 = 1$, and $b$ is not invertible. Then $ab$ and $ba$ are not invertible, so they equal $b$, and $b^2 = b$. This is $\mathbb{Z}/2$ with a zero $b$ added.
3. $G = \{1\}$, and $\{a, b\}$ is closed under the product. Then $\{a, b\}$ is a semigroup of order $2$. There are five of these up to isomorphism, and each gives a monoid by adding $1$. They are the group $\mathbb{Z}/2$ (with its own unit, not $1$); the chain with $a^2 = a$, $b^2 = b$ and $ab = ba = b$; the products $xy = x$; the products $xy = y$; and the null semigroup with $a^2 = ab = ba = b^2 = b$.

Cases 2 and 3 cannot have $ab = 1$, since then $a$ would be invertible: in a finite monoid an element with a one-sided inverse is invertible. In case 2 with $G = \{1, a\}$, the product $b^2$ cannot be $1$ or $a$. This gives $1 + 1 + 5 = 7$ monoids, the number that `Monoids(3)` finds. The semigroups $xy = x$ and $xy = y$ are not isomorphic, though each is the opposite of the other. `Monoids(4)` finds $35$ monoids of order $4$.
:::

::: solution exr:cat-lean-iso-mono
Compose both sides of `w` with `inv f` on the right, and simplify with `IsIso.hom_inv_id` and the associativity law:

```lean
import Mathlib.CategoryTheory.Iso
open CategoryTheory

example {C : Type*} [Category C] {X Y Z : C} (f : X ⟶ Y) [IsIso f] (g h : Z ⟶ X)
    (w : g ≫ f = h ≫ f) : g = h := by
  simpa using congrArg (· ≫ inv f) w
```

The term `congrArg (· ≫ inv f) w` has the type `(g ≫ f) ≫ inv f = (h ≫ f) ≫ inv f`, and `simp` rewrites each side to `g` and to `h`. In the notation of the book, `w` says $f \circ g = f \circ h$. So the statement is the first law of @def:cat-mono-epi: an isomorphism is a monomorphism.
:::

::: solution exr:cat-mono-divisible
1. In $\mathsf{Grp}$: if $m$ is injective it cancels, as in $\mathsf{Set}$. If $m(x) = m(x')$, let $g, h \colon \mathbb{Z} \to X$ be $g(n) = x^n$ and $h(n) = x'^n$, which are homomorphisms. Then $m \circ g$ and $m \circ h$ both send $n$ to $m(x)^n$, so they are equal, and $g = h$, so $x = g(1) = h(1) = x'$. In $\mathsf{Top}$: use the one-point space $T$ and the constant maps $g$, $h$ with values $x$ and $x'$, which are continuous; $m \circ g = m \circ h$ gives $g = h$ and $x = x'$.
2. For $q \in \mathbb{Q}$ and $n \ge 1$, $x = q/n$ has $nx = q$. The class of $q/n$ does the same in $\mathbb{Q}/\mathbb{Z}$. If $\varphi \colon D \to E$ and $d = \varphi(y)$, choose $x$ with $nx = y$; then $n\varphi(x) = d$.
3. Let $D$ be divisible and $g, h \colon D \to \mathbb{Q}$ with $\pi \circ g = \pi \circ h$. Then $g - h$ is a homomorphism $D \to \mathbb{Q}$ with values in $\mathbb{Z}$. Its image is a divisible subgroup of $\mathbb{Z}$. A nonzero $k \in \mathbb{Z}$ is not $2|k| \cdot x$ for any integer $x$, so the only divisible subgroup of $\mathbb{Z}$ is $0$. Hence $g = h$. The map $\pi$ is not injective, since $\pi(1) = \pi(0)$. Part 1 fails because the test object $\mathbb{Z}$ is not divisible, so it is not in the category.
:::

::: solution exr:cat-epi-dense
Let $C$ be the closure of $e(X)$. Let $Z$ be the quotient of two copies $Y_1 \sqcup Y_2$ of $Y$ in which the two copies of each point of $C$ are identified, and let $i_1, i_2 \colon Y \to Z$ be the two inclusions, which are continuous.

$Z$ is Hausdorff. Two points of $Z$ that come from different points $y \neq y'$ of $Y$ have disjoint open neighbourhoods $U \ni y$ and $V \ni y'$ in $Y$. The images of $U_1 \sqcup U_2$ and $V_1 \sqcup V_2$ are open in $Z$, since their preimages are open, and they are disjoint. The two copies $y_1$ and $y_2$ of a point $y \notin C$ lie in the images of $(Y \setminus C)_1$ and $(Y \setminus C)_2$. These are open, since $C$ is closed, and they are disjoint.

Now $i_1 \circ e = i_2 \circ e$, since $e(X) \subseteq C$. As $e$ is an epimorphism of $\mathsf{Haus}$, $i_1 = i_2$. But $i_1(y) \neq i_2(y)$ for $y \notin C$. So $C = Y$, and $e(X)$ is dense.
:::

::: solution exr:cat-localization
The map is injective, since $a/1 = 0$ in the field of fractions only when $a = 0$. So it is a monomorphism by the method of @exr:cat-mono-ring, which works in $\mathsf{CRing}$ with the test ring $\mathbb{Z}[t]$. Let $f, g \colon S^{-1}R \to T$ agree on the image of $R$. For $s \in S$, $f(s/1) f(1/s) = 1$, so $f(s/1)$ is invertible with inverse $f(1/s)$, and in the same way for $g$. Since $f(s/1) = g(s/1)$ and inverses are unique, $f(1/s) = g(1/s)$. Then $f(a/s) = f(a/1) f(1/s) = g(a/1) g(1/s) = g(a/s)$. So the map is an epimorphism. It is an isomorphism exactly when it is surjective, that is when each $1/s$ lies in $R$, so when every element of $S$ is a unit of $R$.
:::

::: solution exr:cat-slice-iso
1. If $f$ has an inverse $g$ in $\mathsf{Set}/X$, then $g$ is an inverse function, so $f$ is a bijection. Conversely let $f$ be a bijection with $q \circ f = p$, and let $g = f^{-1}$. Then $p \circ g = q \circ f \circ g = q$, so $g$ is a morphism of $\mathsf{Set}/X$ from $q$ to $p$, and it is inverse to $f$.
2. A morphism from $p$ to $q$ sends $p^{-1}(x)$ into $q^{-1}(x)$ for each $x$. A bijection with $q \circ f = p$ therefore restricts to a bijection of each fibre. Conversely, bijections $p^{-1}(x) \to q^{-1}(x)$ for each $x$ combine to a bijection $f \colon A \to B$ with $q \circ f = p$.
3. By part 2 a class is fixed by the sizes $(n_0, n_1)$ of the two fibres, with $n_0 + n_1 \le 3$. There are $1 + 2 + 3 + 4 = 10$ such pairs.
:::

::: solution exr:cat-linderholm
1. $K = A_3$ has the two cosets $K$ and $(1\,2)K$, so $X = \{K, (1\,2)K, \infty\}$. For $h = (1\,2)$, $g_1(h)$ swaps $K$ and $(1\,2)K$ and fixes $\infty$. With $\sigma$ the swap of $K$ and $\infty$, $g_2(h) = \sigma g_1(h) \sigma^{-1}$ swaps $\infty$ and $(1\,2)K$ and fixes $K$. For $k \in A_3$, $g_1(k)$ fixes all three points, since $A_3$ is normal, and so does $g_2(k)$.
2. In $\mathsf{Ab}$ every subgroup $K$ is normal, so $H/K$ is a group, and the quotient map $q$ and the zero map $0 \colon H \to H/K$ both vanish on $K = f(G)$. So $q \circ f = 0 \circ f$. If $f$ is an epimorphism, then $q = 0$, so $H/K = 0$ and $K = H$. In $\mathsf{Grp}$ the image of $f$ need not be normal, and then $H/K$ is not a group. The permutation group of $X$ replaces it.
3. If $H$ is finite, then $X$ is finite, so $\operatorname{Sym}(X)$ is a finite group. The two morphisms $g_1$ and $g_2$ therefore lie in the subcategory of finite groups, and the proof goes through there.
:::

::: solution exr:cat-freyd-outline
1. Send each set with structure to its underlying set and each morphism to its underlying map. Different morphisms with the same ends are different maps.
2. Let $\mathcal{C}$ be small. Send $X$ to the set $U(X)$ of all morphisms with target $X$, and $f \colon X \to Y$ to the function $U(X) \to U(Y)$, $a \mapsto f \circ a$. This respects composites and identities by the axioms. If $f \neq f'$, then $f \circ 1_X \neq f' \circ 1_X$, so the two functions differ at $1_X$.
3. For a morphism $f \colon X \to Y$, call the class of pairs $a, b \colon W \to X$ with $f \circ a = f \circ b$ the *generalized kernel* of $f$. In a concrete category this class is fixed by the equivalence relation "same image under $f$" on the set that $X$ is sent to. So the generalized kernels of the morphisms out of $X$ form a set. Freyd builds an object $X$ of $\mathsf{hTop}_*$ such that the morphisms out of $X$ have a proper class of different generalized kernels. So no faithful functor to $\mathsf{Set}$ exists. Part 2 shows why size is the point: the argument must use that $\mathsf{hTop}_*$ is large.
:::
