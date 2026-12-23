---
title: Monomorphisms and epimorphisms
---

A function is injective when it sends different points to different points. That definition uses points, and an object of a category need not have points. This section replaces "injective" and "surjective" by cancellation laws, which use arrows only. In $\mathsf{Set}$ the new notions agree with the old ones. In other categories they can differ, and the differences show what each category sees.

## Cancellation

::: definition def:cat-mono-epi (Monomorphism and epimorphism)
Let $\mathcal{C}$ be a category.

1. A morphism $m \colon X \to Y$ is a **monomorphism** when $m \circ g = m \circ h$ implies $g = h$, for every object $W$ and all $g, h \colon W \to X$.
2. A morphism $e \colon X \to Y$ is an **epimorphism** when $g \circ e = h \circ e$ implies $g = h$, for every object $Z$ and all $g, h \colon Y \to Z$.
:::

::: lean def:cat-mono-epi
:::

We also say that $m$ is *mono* or *monic*, and that $e$ is *epi* or *epic*. A monomorphism cancels on the left, and an epimorphism cancels on the right (@fig:cat-mono-epi).

::: figure fig:cat-mono-epi {fig=f6-cat-mono-epi width=0.9}
The two cancellation laws. Left: $m$ is a monomorphism when $m \circ g = m \circ h$ forces $g = h$. Right: $e$ is an epimorphism when $g \circ e = h \circ e$ forces $g = h$. The program checks both laws among all maps between sets of two and three elements, and shows that a map that is not injective fails to cancel.
:::

Every isomorphism is both: if $m \circ g = m \circ h$, compose with $m^{-1}$ on the left. The exercise in Lean at the end of the chapter proves this in Mathlib. Composites of monomorphisms are monomorphisms, since $(m' \circ m) \circ g = (m' \circ m) \circ h$ gives $m \circ g = m \circ h$ and then $g = h$. If $m' \circ m$ is a monomorphism, then $m$ is one.

In a finite category the definition is a finite test, and `fincat` runs it.

::: algorithm alg:cat-mono-epi (Is a morphism a monomorphism?)
1. for each pair $g \neq h$ of morphisms with the same source and with target the source of $m$
2. | if $m \circ g = m \circ h$, return "not a monomorphism"
3. return "a monomorphism"
:::

::: lean alg:cat-mono-epi
:::

```go file=examples/F6/fincat/fincat.go region=mono
for g := range c.Src {
    for h := range c.Src {
        if g != h && c.Tgt[g] == c.Src[m] && c.Tgt[h] == c.Src[m] && c.Src[g] == c.Src[h] &&
            c.Comp[m][g] == c.Comp[m][h] {
            return false
        }
    }
}
```

The test for an epimorphism is the same with the composites on the other side. In a thin category every morphism is both mono and epi, since there is at most one $g$ with given ends. In the parallel pair of @ex:cat-finite, the morphism $u$ is mono and epi and has no inverse. In the monoid $\{1, a, 0\}$ with $a^2 = 0$, the element $a$ is neither, since $a \circ a = a \circ 0$ and $a \circ a = 0 \circ a$. The test `TestMonoEpiInAMonoid` confirms this.

## In categories of sets with structure

A point of a set $X$ is a map from a one-point set to $X$. In other categories some object plays the same part, and then monomorphisms are injective.

::: theorem thm:cat-mono-concrete (Monomorphisms are injective maps)
In $\mathsf{Set}$, $\mathsf{Grp}$, $\mathsf{Ab}$, $\mathsf{Ring}$, $\mathsf{Vect}_K$, $\mathsf{Mod}_R$ and $\mathsf{Top}$, a morphism is a monomorphism exactly when it is injective.
:::

::: proof
Let $m \colon X \to Y$ be injective, and let $m \circ g = m \circ h$. Then $m(g(w)) = m(h(w))$ for each $w$, so $g(w) = h(w)$, and $g = h$ as maps. In each of these categories a morphism is fixed by its map, so $g = h$ as morphisms.

For the converse, let $m$ be a monomorphism, and let $x \neq x'$ in $X$. Choose a test object $T$ and morphisms $g, h \colon T \to X$ that pick out $x$ and $x'$:

1. in $\mathsf{Set}$ and $\mathsf{Top}$, $T$ is a one-point set or space and $g$, $h$ are the constant maps with values $x$, $x'$;
2. in $\mathsf{Grp}$ and $\mathsf{Ab}$, $T = \mathbb{Z}$, with $g(n) = x^n$ and $h(n) = x'^n$, written $nx$ and $nx'$ in additive notation;
3. in $\mathsf{Ring}$, $T = \mathbb{Z}[t]$, with $g$ and $h$ the evaluations at $x$ and at $x'$ (A4, @prop:pring-universal; the proof works when the target is not commutative, since the image of $\mathbb{Z}$ commutes with every element);
4. in $\mathsf{Vect}_K$ and $\mathsf{Mod}_R$, $T$ is $K$ or $R$, with $g(\lambda) = \lambda x$ and $h(\lambda) = \lambda x'$.

Then $g \neq h$, so $m \circ g \neq m \circ h$. These two maps send the generator of $T$ to $m(x)$ and $m(x')$, and they are determined by that value. So $m(x) \neq m(x')$.
:::

::: lean thm:cat-mono-concrete
:::

For epimorphisms there is no such uniform proof, and the answers differ. In $\mathsf{Set}$ an epimorphism is surjective: if $e \colon X \to Y$ misses $y$, then the map $g \colon Y \to \{0, 1\}$ that is $1$ at $y$ and $0$ elsewhere, and the constant map $h = 0$, satisfy $g \circ e = h \circ e$ but $g \neq h$. The same idea works in $\mathsf{Vect}_K$, with the quotient map $Y \to Y / e(X)$ and the zero map, and in $\mathsf{Ab}$, with $Y \to Y/e(X)$. In $\mathsf{Top}$ it works with the target $\{0, 1\}$ given the indiscrete topology, since every map into an indiscrete space is continuous. In $\mathsf{Ring}$ it fails.

::: theorem thm:cat-epi-ring (The inclusion of Z in Q is an epimorphism)
In $\mathsf{Ring}$ the inclusion $i \colon \mathbb{Z} \to \mathbb{Q}$ is a monomorphism and an epimorphism, and it is not an isomorphism.
:::

::: proof
It is injective, so it is a monomorphism by @thm:cat-mono-concrete. It is not surjective, so it has no inverse function and is not an isomorphism.

Let $f, g \colon \mathbb{Q} \to R$ be ring homomorphisms with $f \circ i = g \circ i$, so $f$ and $g$ agree on $\mathbb{Z}$. Let $n \neq 0$ be an integer. Then $f(n) f(1/n) = f(n \cdot 1/n) = f(1) = 1$, and $f(1/n) f(n) = 1$ in the same way, since $n$ and $1/n$ commute in $\mathbb{Q}$. So $f(n)$ is invertible in $R$ with inverse $f(1/n)$, also when $R$ is not commutative. The same holds for $g$, and $f(n) = g(n)$. An element has one inverse, so $f(1/n) = g(1/n)$. Then
$$ f(m/n) = f(m) f(n)^{-1} = g(m) g(n)^{-1} = g(m/n) $$
for all $m$ and $n \neq 0$. So $f = g$. @fig:cat-z-to-q draws the two halves of this argument.
:::

::: lean thm:cat-epi-ring
:::

::: figure fig:cat-z-to-q {fig=f6-cat-z-to-q width=0.9}
Why $\mathbb{Z} \to \mathbb{Q}$ is an epimorphism of rings. Left: $f$ and $g$ from $\mathbb{Q}$ agree after the inclusion $i$. Right: the value at $3/4$ is fixed by the values at $3$ and $4$, as $f(3/4) = f(3) f(4)^{-1}$. The program checks this formula for the homomorphism $q \mapsto (q, q)$ into $\mathbb{Q} \times \mathbb{Q}$ on small fractions.
:::

The same proof shows that each ring of fractions $S^{-1}R$ of a domain $R$ receives an epimorphism from $R$ (A4, @def:idom-ring-of-fractions). In topology, a dense subset plays the part of $\mathbb{Z}$ in $\mathbb{Q}$. Write $\mathsf{Haus}$ for the category of Hausdorff spaces and continuous maps.

::: proposition prop:cat-epi-hausdorff (Dense image gives an epimorphism)
In $\mathsf{Haus}$, a continuous map $e \colon X \to Y$ whose image is dense in $Y$ is an epimorphism. So the inclusion $\mathbb{Q} \to \mathbb{R}$ is an epimorphism of $\mathsf{Haus}$, and it is not surjective.
:::

::: proof
Let $g, h \colon Y \to Z$ with $Z$ Hausdorff and $g \circ e = h \circ e$. Let $E = \{y : g(y) = h(y)\}$. If $y \notin E$, then $g(y) \neq h(y)$ have disjoint open neighbourhoods $U$ and $V$. The set $W = g^{-1}(U) \cap h^{-1}(V)$ is open, contains $y$, and misses $E$. So $E$ is closed. It contains $e(X)$, which is dense, so $E = Y$ and $g = h$.
:::

::: lean prop:cat-epi-hausdorff
:::

In $\mathsf{Top}$ the same inclusion $\mathbb{Q} \to \mathbb{R}$ is not an epimorphism, by the indiscrete space $\{0, 1\}$ above. Whether a morphism is epi depends on the category. A smaller category has fewer test arrows $g$, $h$, so cancellation is easier.

For groups the answer is again "surjective", but the proof needs a new idea, since a subgroup need not be normal and $H/K$ need not be a group.

::: theorem thm:cat-epi-grp (Epimorphisms of groups are surjective)
In $\mathsf{Grp}$ a morphism is an epimorphism exactly when it is surjective.
:::

::: proof
A surjective homomorphism cancels on the right, as in $\mathsf{Set}$. For the converse, let $f \colon G \to H$ be a homomorphism whose image $K = f(G)$ is not all of $H$. We build two homomorphisms $g_1, g_2$ from $H$ that agree on $K$ and are different [@linderholm1970].

Let $X$ be the set of left cosets $yK$ of $K$ in $H$, together with one new point $\infty$. Let $\operatorname{Sym}(X)$ be the group of bijections of $X$. Define $g_1 \colon H \to \operatorname{Sym}(X)$ by $g_1(h)(yK) = hyK$ and $g_1(h)(\infty) = \infty$. This is the action of $H$ on its cosets, so $g_1$ is a homomorphism. Let $\sigma \in \operatorname{Sym}(X)$ swap the coset $K$ and the point $\infty$ and fix the other points. Let $g_2(h) = \sigma \, g_1(h) \, \sigma^{-1}$. A conjugate of a homomorphism is a homomorphism.

For $k \in K$, the bijection $g_1(k)$ fixes $K$ and $\infty$, and it maps the other cosets among themselves. So it commutes with $\sigma$, and $g_2(k) = g_1(k)$. Hence $g_1 \circ f = g_2 \circ f$.

Take $h \in H$ with $h \notin K$. Then $hK \neq K$, so $\sigma$ fixes $hK$, and
$$ g_2(h)(\infty) = \sigma(g_1(h)(K)) = \sigma(hK) = hK \neq \infty = g_1(h)(\infty) . $$
So $g_1 \neq g_2$, and $f$ is not an epimorphism.
:::

::: lean thm:cat-epi-grp
:::

## Split monomorphisms and split epimorphisms

A function with a left inverse is injective, and a function with a right inverse is surjective. The arrow forms of these facts are stronger than mono and epi.

::: definition def:cat-split (Split monomorphism and split epimorphism)
A morphism $m \colon X \to Y$ is a **split monomorphism** when there is $r \colon Y \to X$ with $r \circ m = 1_X$. Then $r$ is a *retraction* of $m$. A morphism $e \colon X \to Y$ is a **split epimorphism** when there is $s \colon Y \to X$ with $e \circ s = 1_Y$. Then $s$ is a *section* of $e$.
:::

::: lean def:cat-split
:::

A split monomorphism is a monomorphism: from $m \circ g = m \circ h$, compose with $r$ to get $g = h$. In the same way a split epimorphism is an epimorphism. In the definition, $r$ is a split epimorphism with section $m$. The functions `Retraction` and `Section` of `fincat` search the hom-set back for $r$ or $s$.

::: example ex:cat-split (Splitting and failing to split)
1. In $\mathsf{Vect}_K$ every monomorphism and every epimorphism splits. An injective linear map $m \colon V \to W$ has a retraction: extend a basis of $m(V)$ to a basis of $W$, and send the new basis vectors to $0$.
2. In $\mathsf{Ab}$ the map $\mathbb{Z} \to \mathbb{Z}$, $n \mapsto 2n$, is a monomorphism that does not split. A retraction $r$ would give $1 = r(2) = 2r(1)$, and $1$ is not even.
3. In $\mathsf{Ab}$ the quotient $\mathbb{Z} \to \mathbb{Z}/2$ is an epimorphism that does not split. A section would be a homomorphism $\mathbb{Z}/2 \to \mathbb{Z}$, and the only one is $0$.
4. In $\mathsf{Top}$ the inclusion of the circle $S^1$ in the closed disc $D^2$ is a monomorphism. It does not split: a retraction $D^2 \to S^1$ does not exist. This is the theorem behind the Brouwer fixed point theorem, and its proof needs algebraic topology.
:::

In $\mathsf{Set}$, splitting is a statement about choice.

::: proposition prop:cat-split-choice (Splitting in Set)
In $\mathsf{Set}$, every injective function with a nonempty source is a split monomorphism. The statement "every surjective function is a split epimorphism" is equivalent to the axiom of choice.
:::

::: proof
Let $m \colon X \to Y$ be injective, and fix $x_0 \in X$. Define $r(y)$ as the unique $x$ with $m(x) = y$ when $y$ is in the image, and as $x_0$ otherwise. Then $r \circ m = 1_X$.

Assume the axiom of choice (F3, @def:zfc-choice), and let $e \colon X \to Y$ be surjective. The fibres $e^{-1}(y)$ form a set of nonempty sets. A choice function picks $s(y) \in e^{-1}(y)$, and then $e \circ s = 1_Y$. Conversely, let $\mathcal{F}$ be a set of nonempty sets. Let $X = \{(A, a) : A \in \mathcal{F}, a \in A\}$ and let $e(A, a) = A$. Then $e \colon X \to \mathcal{F}$ is surjective. A section $s$ has $s(A) = (A, a)$ with $a \in A$, and $A \mapsto a$ is a choice function.
:::

::: lean prop:cat-split-choice
:::

The empty set is the exception for monomorphisms: the map $\varnothing \to \{0\}$ is injective, but there is no map $\{0\} \to \varnothing$.

## Mono and split epi together

@thm:cat-epi-ring shows that mono and epi do not give an isomorphism. One split is enough.

::: theorem thm:cat-split-iso (A split epimorphism that is mono is an isomorphism)
Let $f \colon X \to Y$ be a monomorphism and a split epimorphism. Then $f$ is an isomorphism. In the same way, an epimorphism that is a split monomorphism is an isomorphism.
:::

::: proof
Let $s$ be a section, so $f \circ s = 1_Y$. Then
$$ f \circ (s \circ f) = (f \circ s) \circ f = f = f \circ 1_X . $$
Since $f$ is a monomorphism, $s \circ f = 1_X$. So $s$ is an inverse of $f$. The second statement has the same proof with every composite reversed.
:::

::: lean thm:cat-split-iso
:::

The last sentence of the proof is a first case of duality, the subject of @sec:cat-constructions.

::: pitfall pit:cat-epi-not-surjective (Epi does not mean onto)
"Epimorphism" and "surjective" agree in $\mathsf{Set}$, $\mathsf{Grp}$, $\mathsf{Ab}$, $\mathsf{Vect}_K$ and $\mathsf{Top}$, and they differ in $\mathsf{Ring}$ and $\mathsf{Haus}$. Do not assume that an epimorphism is onto, and do not assume that a morphism that is mono and epi has an inverse. Check the category.
:::

::: check chk:cat-mono-epi
1. In the category of the divisors of $12$, is the morphism $2 \to 4$ a monomorphism? An epimorphism? Split?
2. Is the inclusion $\mathbb{Z} \to \mathbb{Z}[\tfrac12]$ an epimorphism of $\mathsf{Ring}$?
3. In $\mathsf{Set}$, give a monomorphism that is not split.
:::
