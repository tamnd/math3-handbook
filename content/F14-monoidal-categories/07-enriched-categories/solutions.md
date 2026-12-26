---
title: Solutions
---

## Check yourself

::: answer chk:enrc-opening
1. $t(b, a) = 3 + 1 + 5 = 9$ by $c$ and $d$, and $t(d, c) = 5 + 2 + 3 = 10$ by $a$ and $b$.
2. The number $0$: there is an arrow $u \to 0$ for each $u \ge 0$, and never more than one.
:::

::: answer chk:enrc-categories
1. A functor is a homomorphism of algebras $\varphi \colon A \to B$. A transformation $\varphi \Rightarrow \psi$ is an element $b \in B$ with $b \varphi(a) = \psi(a) b$ for all $a \in A$.
2. The first is the opposite algebra with the product $a \star b = b a$. The second is the tensor product $A \otimes B$ with $(a \otimes b)(a' \otimes b') = a a' \otimes b b'$.
:::

::: answer chk:enrc-lawvere
1. The square is not: $d(0, 1) + d(1, 2) = 2$, but $d(0, 2) = 4$. The square root is one, since $|x - y|$ is a metric and $\sqrt{u} + \sqrt{v} \ge \sqrt{u + v}$.
2. All three are $0$. For the first, $0 + 5 \ge 3$. For the others, $0 + \infty \ge 5$ and $0 + \infty \ge \infty$.
3. The product is the supremum $1$, and the coproduct is the infimum $0$.
:::

::: answer chk:enrc-base
1. Yes. The function is monotone, $\min(0, 1) = 0$, and $\min(u, 1) + \min(v, 1) \ge \min(u + v, 1)$. It makes the distance $\min(d, 1)$.
2. It is the map $V \otimes_{\mathbb{Z}} W \to V \otimes_K W$, $v \otimes w \mapsto v \otimes w$. It is surjective, but in general not invertible. For $K = V = W = \mathbb{C}$ the elements $i \otimes 1$ and $1 \otimes i$ have the same image, and they are different in $\mathbb{C} \otimes_{\mathbb{Z}} \mathbb{C}$.
:::

::: answer chk:enrc-self
1. A map from a point is a point of $Y$, and by @eq:enrc-sup the distance is that of $Y$. So $[X, Y]$ is $Y$.
2. By part 2 of @ex:enrc-cotensors the cotensor is $[u, v]$, the truth value of "$u$ implies $v$". The tensor is $\min(u, v)$, the truth value of "$u$ and $v$".
:::

::: answer chk:enrc-yoneda
1. Let $P$ be a preorder and $g$ a monotone function from $P$ to the truth values. Then $g(a) = 1$ exactly if $g(b) = 1$ for all $b$ with $a \le b$.
2. For $z = a, b, c, d$ the differences $t(z, b) - t(z, c)$ are $2 - 5$, $0 - 3$, $8 - 0$ and $7 - 10$. The terms are $0$, $0$, $8$, $0$, and the supremum is $t(c, b) = 8$.
3. Already @def:enrc-family needs the braiding: on one side $X$ stands before $\mathcal{A}(b, c)$ and on the other side after it.
:::

::: answer chk:enrc-weighted
1. It is $\max(2 - 0, 5 - 2, 3 - 4) = 3$.
2. Take $b = L$ in $d(b, L) = \max(d(b, x), d(b, y))$. The left side is $0$, so $d(L, x) = d(L, y) = 0$ and $x = L = y$.
:::

::: answer chk:enrc-cauchy
1. No. We have $f \ge 1$ and $g \ge 0$, so the infimum of $g + f$ is at least $1$.
2. The infimum over a finite set is attained, so there is a point $p$ with $f(p) = g(p) = 0$. By @eq:enrc-modules $f(x) \le d(x, p) + f(p) = d(x, p)$, and by @eq:enrc-pair $d(x, p) \le f(x) + g(p) = f(x)$. In the same way $g(x) = d(p, x)$.
:::

## Exercises

::: solution exr:enrc-truth
An enriched functor is a map $h$ with $P(a, b) \le Q(h(a), h(b))$, so $a \le b$ gives $h(a) \le h(b)$. These are the monotone maps. A transformation $h \Rightarrow k$ is a family of arrows $1 \to Q(h(a), k(a))$. So there is one exactly if $h(a) \le k(a)$ for all $a$, and then only one. The equations hold because there is at most one morphism between two truth values.
:::

::: solution exr:enrc-graph-distance
The chain $x, x$ has the sum $w(x, x) = 0$, so $t(x, x) = 0$. The chain $x, y$ gives $t(x, y) \le w(x, y)$. A chain from $x$ to $y$ and a chain from $y$ to $z$ form a chain from $x$ to $z$ with the sum of both sums. The infimum over both gives $t(x, z) \le t(x, y) + t(y, z)$. Now let $s$ be a Lawvere metric with $s \le w$. By the triangle inequality $s(x, y) \le \sum_i s(x_i, x_{i + 1}) \le \sum_i w(x_i, x_{i + 1})$ for each chain, so $s \le t$.
:::

::: solution exr:enrc-table
No. From the first point to the third the table has $8$, but over the second point the sum is $3 + 4 = 7$. From the third to the second it has $5$, but over the first the sum is $1 + 3 = 4$. The other entries are not larger than their detours. With the two new entries
$$ \begin{pmatrix} 0 & 3 & 7 \\ 2 & 0 & 4 \\ 1 & 4 & 0 \end{pmatrix} $$
the six detours are $7 + 4 \ge 3$, $3 + 4 \ge 7$, $4 + 1 \ge 2$, $2 + 7 \ge 4$, $4 + 2 \ge 1$ and $1 + 3 \ge 4$. So this is a Lawvere metric. By @exr:enrc-graph-distance it is the largest one, since both new entries are sums of chains.
:::

::: solution exr:enrc-underlying-metric
A morphism $x \to y$ is an arrow $0 \to d(x, y)$, that is $0 \ge d(x, y)$. So the underlying category is the preorder with $x \le y$ if $d(x, y) = 0$. For a metric space this is the equality, and the only morphisms are identities. For the one-way line $(y - x)^+ = 0$ says $y \le x$. So there is an arrow from $x$ to $y$ exactly if $x \ge y$.
:::

::: solution exr:enrc-line-functors
1. Each point $u$ of $[0, \infty]$ gives one, because $d(u, u) = 0$.
2. The condition is $(h(v) - h(u))^+ \le (v - u)^+$ for all $u$ and $v$. For $v \le u$ the right side is $0$, also for $u = \infty$, so it says $h(v) \le h(u)$. For $u < v < \infty$ it says $h(v) \le h(u) + (v - u)$. For $u < v = \infty$ the right side is $\infty$, and there is no condition.
:::

::: solution exr:enrc-graded
The unit is $K_1$. So the category is a graded space $A = \bigoplus_g A_g$ with a product $A_g \otimes A_h \to A_{g h}$ and a unit element in $A_1$, with the laws of an algebra. This is a $G$-graded algebra. Enriched functors are the homomorphisms of algebras $\varphi$ with $\varphi(A_g) \subseteq B_g$. A transformation $\varphi \Rightarrow \psi$ is a morphism $K_1 \to B$, so an element $b$ of $B_1$, with $b \varphi(a) = \psi(a) b$ for all $a$. An element of another degree is not allowed.
:::

::: solution exr:enrc-free-linear
The isomorphisms $K[S] \otimes K[T] \to K[S \times T]$, $s \otimes t \mapsto (s, t)$, and $K \to K[1]$ are natural, and the axioms hold on the basis elements. So $K[\mathcal{C}]$ has the objects of $\mathcal{C}$, and a morphism is a formal linear combination of morphisms $a \to b$ of $\mathcal{C}$. The composition is the bilinear extension of the composition of $\mathcal{C}$. A linear map $K[\operatorname{Hom}(a, b)] \to \mathcal{D}(H(a), H(b))$ is the same as a map of sets $\operatorname{Hom}(a, b) \to \mathcal{D}_0(H(a), H(b))$. The two sides of the rule for composites are bilinear, so it is enough to check it on basis elements, and there it is the rule for $\mathcal{C} \to \mathcal{D}_0$. The rule for units is the same on both sides. For a group $G$ with one object, $K[\mathsf{B}G]$ is the category of the group algebra.
:::

::: solution exr:enrc-isometry
Isomorphic objects of $[0, \infty]$ are equal, so these are the maps with $d(h(x), h(y)) = d(x, y)$ for all $x$ and $y$. They need not be injective: a space with two points and all distances $0$ goes to one point. If $X$ is a metric space and $h(x) = h(y)$, then $d(x, y) = 0$ and $x = y$. So for metric spaces they are the isometric embeddings.
:::

::: solution exr:enrc-zero-distance
By part 3 of @prop:enrc-metric there is a transformation exactly if all numbers $d(h(x), k(x))$ are $0$, and then their supremum is $0$. In the words of @eq:enrc-sup, it is the inequality $0 \ge [X, Y](h, k)$. On the one-way line take $h(x) = x$ and $k(x) = x - 1$. Both keep all distances, and $d(x, x - 1) = (-1)^+ = 0$. In a metric space $d(h(x), k(x)) = 0$ gives $h(x) = k(x)$, so $h = k$.
:::

::: solution exr:enrc-free-module
Let $X$ be a space and $N$ a left $A$-module. Let $A$ act on $X \otimes N$ by $a (x \otimes n) = x \otimes a n$, and let $\eta(x) \colon N \to X \otimes N$ be $n \mapsto x \otimes n$. This is $A$-linear. For an $A$-module $P$ the map $h \mapsto (x \mapsto h \circ \eta(x))$ from $\operatorname{Hom}_A(X \otimes N, P)$ to $\operatorname{Hom}(X, \operatorname{Hom}_A(N, P))$ is linear. Its inverse sends $u$ to $x \otimes n \mapsto u(x)(n)$, which is well defined because $u(x)(n)$ is bilinear. So $X \odot N = X \otimes N$, and for $N = A$ this is $X \otimes A$, a free module with a basis of $X$ as its basis. The cotensor is the space $\operatorname{Hom}(X, N)$ with $(a \varphi)(x) = a \varphi(x)$. An $A$-linear map $M \to \operatorname{Hom}(X, N)$ is a linear map $X \to \operatorname{Hom}_A(M, N)$.
:::

::: solution exr:enrc-lean
```lean
import Mathlib.CategoryTheory.Enriched.Basic
import Mathlib.Basic.ENNReal.Basic
open CategoryTheory MonoidalCategory ENNReal OrderDual

example [MonoidalCategory ℝ≥0∞ᵒᵈ]
    (hI : 𝟙_ ℝ≥0∞ᵒᵈ = toDual 0)
    (hT : ∀ u v : ℝ≥0∞ᵒᵈ, u ⊗ v = toDual (ofDual u + ofDual v))
    {X : Type*} [EnrichedCategory ℝ≥0∞ᵒᵈ X] (d : X → X → ℝ≥0∞)
    (hd : ∀ x y : X, (x ⟶[ℝ≥0∞ᵒᵈ] y) = toDual (d x y)) (x y z : X) :
    d x x = 0 ∧ d x z ≤ d x y + d y z := by
  have h := leOfHom (eId ℝ≥0∞ᵒᵈ x)
  have k := leOfHom (eComp ℝ≥0∞ᵒᵈ x y z)
  rw [hI, hd] at h
  rw [hT, hd, hd, hd] at k
  exact ⟨le_antisymm h zero_le, k⟩
```

The unit `eId` and the composition `eComp` are morphisms of a preorder, and `leOfHom` reads them as inequalities. Mathlib composes in the order $\mathcal{A}(a, b) \otimes \mathcal{A}(b, c) \to \mathcal{A}(a, c)$.
:::

::: solution exr:enrc-degrees
By part 1 of @prop:enrc-functor-category the elements of degree $g$ are the morphisms from $K_g$ to the object, so the transformations of shape $K_g$. Such a transformation is an element $z \in A_g$. The left side of @eq:enrc-family sends $1 \otimes a$ to $z a$, and the right side to $a z$. So the part of degree $g$ is
$$ \{ z \in A_g : z a = a z \text{ for all } a \in A \} . $$
Together these parts are the center of $A$. In fact, let $z = \sum_g z_g$ be in the center and $a \in A_h$. Then $\sum_g (z_g a - a z_g) = 0$, and the terms have the different degrees $g h = h g$. So each $z_g$ commutes with $a$, and is in the center. The $\mathcal{V}$-natural transformations are the elements of the center in the degree of the unit. For $A = K[x]$ the object is all of $K[x]$, and the $\mathcal{V}$-natural transformations are the constants $K$, in degree $0$.
:::

::: solution exr:enrc-completion
By @thm:enrc-cauchy we have $f = g = d(-, p)$ and $f' = g' = d(-, p')$. The triangle inequality in $\widehat X$ gives $d(p, p') \le d(x, p) + d(x, p') = g(x) + f'(x)$ and $f'(x) - f(x) = d(x, p') - d(x, p) \le d(p, p')$ for all $x \in X$. So the infimum is at least $d(p, p')$, and the supremum is at most $d(p, p')$. Now take $x_n$ in $X$ with $x_n \to p$. Then $f(x_n) = g(x_n) \to 0$ and $f'(x_n) \to d(p, p')$. So $g(x_n) + f'(x_n)$ and $f'(x_n) - f(x_n)$ both tend to $d(p, p')$, and equality holds in both cases.
:::

::: solution exr:enrc-hausdorff
1. For all $a \in A$ we have $f_A(x) \le d(x, a) \le d(x, y) + d(y, a)$. The infimum over $a$ gives $f_A(x) \le d(x, y) + f_A(y)$.
2. Let $s = \sup_{a \in A} f_B(a)$. For $a \in A$ we have $f_A(a) = 0$, so the term at $x = a$ is $f_B(a)$, and the distance is at least $s$. By part 1 for $B$, $f_B(x) \le d(x, a) + f_B(a) \le d(x, a) + s$ for all $a \in A$. The infimum over $a$ gives $f_B(x) \le f_A(x) + s$, so $(f_B(x) - f_A(x))^+ \le s$, also for $f_A(x) = \infty$.
3. From $A$ to $B$ the distance is $f_B(0) = 0$, because $0 \in B$. From $B$ to $A$ it is $\sup_{b \in [0, 1]} |b| = 1$. The larger one of the two directions is symmetric. For nonempty compact subsets of a metric space it is the [[hausdorff-distance|Hausdorff distance]]. For other subsets it can be $\infty$, or $0$ although the subsets are different.
:::

::: hint exr:enrc-ultrametric
The rules are $f(x) \le \max(d(x, y), f(y))$, $g(y) \le \max(g(x), d(x, y))$, $d(x, y) \le \max(f(x), g(y))$ and $\inf_x \max(g(x), f(x)) = 0$. First show that the completion of an ultrametric space is ultrametric, by a limit in the strong inequality. Then follow the proof of @thm:enrc-cauchy with $\max$ in place of the sum. From $f(x) \le \max(d(x, x_n), f(x_n))$ and $d(x, x_n) \le \max(f(x), g(x_n))$ you get $f(x) = d(x, p)$ for $n \to \infty$.
:::
