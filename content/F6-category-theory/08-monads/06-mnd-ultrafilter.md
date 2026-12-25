---
title: The ultrafilter monad
---

A list is a formal product and a subset is a formal join. An ultrafilter is a formal limit. This section builds the ultrafilter monad on $\mathsf{Set}$, and states the theorem of Manes: its algebras are the compact Hausdorff spaces.

## The functor and the unit

Recall that an ultrafilter on a set $X$ is a [[set-filter|filter]] $\mathcal{U}$ on $X$ that contains $A$ or $X \setminus A$ for each $A \subseteq X$ (F3, @def:club-ultrafilter). Let $\beta X$ be the set of the ultrafilters on $X$. For a map $f \colon X \to Y$, let $\beta f(\mathcal{U}) = f(\mathcal{U}) = \{B \subseteq Y : f^{-1}(B) \in \mathcal{U}\}$, which is an ultrafilter by @prop:fil-image-ultrafilter. The unit $\eta_X(x) = \{A \subseteq X : x \in A\}$ sends $x$ to its principal ultrafilter.

On a finite set each ultrafilter is principal (@prop:club-finite-principal). So $\eta_X \colon X \to \beta X$ is a bijection when $X$ is finite. @fig:mnd-ultrafilter shows the $3$ ultrafilters on $3$ points.

::: figure fig:mnd-ultrafilter {fig=f6-mnd-ultrafilter width=0.95}
The ultrafilters of a $3$-point set $X$ are its principal ultrafilters, so $\beta X = X$. Each panel shows the $8$ subsets of $X = \{a, b, c\}$ by their Hasse diagram, with the $4$ members of one ultrafilter in colour. Left: the ultrafilter of the sets that contain $a$. Middle: of $b$. Right: of $c$. Of the $256$ families of subsets of $X$, exactly $3$ are ultrafilters, and they are the principal ultrafilters of $a$, $b$ and $c$. The program lists the families that are closed under finite intersections and supersets, do not contain $\varnothing$, and contain $A$ or its complement for each $A$.
:::

On an infinite set, the sets with a finite complement form a filter. By the ultrafilter lemma (@thm:club-ultrafilter-exists) it lies in an ultrafilter, and this ultrafilter contains no finite set, so it is not principal. So $\beta \mathbb{N}$ is larger than $\mathbb{N}$. The package `monad` lists the ultrafilters on $\{0, \dots, n - 1\}$ by @alg:mnd-ultrafilter.

::: algorithm alg:mnd-ultrafilter (Ultrafilters on a finite set)
1. for each family $\mathcal{F}$ of subsets of $X$
2. | reject $\mathcal{F}$ if $\varnothing \in \mathcal{F}$ or $X \notin \mathcal{F}$
3. | for each $A \subseteq X$: reject $\mathcal{F}$ unless exactly one of $A$ and $X \setminus A$ is in $\mathcal{F}$
4. | for each $A, B \subseteq X$: reject $\mathcal{F}$ if $A \in \mathcal{F}$, $A \subseteq B$ and $B \notin \mathcal{F}$, or if $A, B \in \mathcal{F}$ and $A \cap B \notin \mathcal{F}$
5. | record $\mathcal{F}$
:::

::: lean alg:mnd-ultrafilter
:::

There are $2^{2^n}$ families and each test costs $O(4^n)$ steps, so the program stops at $n = 4$. It finds exactly $n$ ultrafilters, all principal. Here is the test of one family, with the subsets as bit masks.

```go file=examples/F6/monad/monad.go region=ultrafilter
ok := !in(0) && in(full)
for a := 0; a <= full && ok; a++ {
    if in(a) == in(full&^a) { // exactly one of A and X \ A
        ok = false
    }
    for b := 0; b <= full && ok; b++ {
        if in(a) && a&b == a && !in(b) { // upward closed
            ok = false
        }
        if in(a) && in(b) && !in(a&b) { // closed under ∩
            ok = false
        }
    }
}
```

## The multiplication

For $A \subseteq X$, let $\widehat{A} = \{\mathcal{U} \in \beta X : A \in \mathcal{U}\}$. Then $\widehat{A \cap B} = \widehat{A} \cap \widehat{B}$, $\widehat{X \setminus A} = \beta X \setminus \widehat{A}$ and $\widehat{\varnothing} = \varnothing$. For an ultrafilter $\mathfrak{U}$ on $\beta X$, put
$$ \mu_X(\mathfrak{U}) = \{A \subseteq X : \widehat{A} \in \mathfrak{U}\} . $$
The three rules for $\widehat{A}$ show that $\mu_X(\mathfrak{U})$ is an ultrafilter on $X$. The laws of a monad are computations with these sets.

1. $\mu_X(\eta_{\beta X}(\mathcal{U})) = \{A : \mathcal{U} \in \widehat{A}\} = \mathcal{U}$.
2. $\eta_X^{-1}(\widehat{A}) = A$, so $\mu_X(\beta \eta_X(\mathcal{U})) = \{A : \eta_X^{-1}(\widehat{A}) \in \mathcal{U}\} = \mathcal{U}$.
3. $\mu_X^{-1}(\widehat{A})$ is the set of the $\mathfrak{U}$ with $\widehat{A} \in \mathfrak{U}$, which is the set $\widehat{\widehat{A}}$ of $\beta \beta X$. So both $\mu_X(\beta \mu_X(\mathfrak{W}))$ and $\mu_X(\mu_{\beta X}(\mathfrak{W}))$ are $\{A : \widehat{\widehat{A}} \in \mathfrak{W}\}$.

Naturality follows from $(\beta f)^{-1}(\widehat{B}) = \widehat{f^{-1}(B)}$ in the same way. This is the ultrafilter monad.

## Manes's theorem

In a [[top-compact-space|compact]] [[hausdorff-space|Hausdorff space]] $X$, each ultrafilter $\mathcal{U}$ converges (@thm:fil-compact-ultrafilters), and it has at most one limit (@thm:fil-closure-filters). Write $\lim \mathcal{U}$ for the limit.

::: theorem thm:mnd-manes (Manes)
Let $X$ be a compact Hausdorff space. Then $(X, \lim)$ is an algebra for the ultrafilter monad, and each continuous map between compact Hausdorff spaces is a morphism of algebras. Conversely, each algebra $(X, a)$ comes in this way from exactly one compact Hausdorff topology on $X$, and each morphism of algebras is continuous. So the Eilenberg-Moore category of the ultrafilter monad is isomorphic to $\mathsf{CHaus}$.
:::

::: proof
We prove the first two statements, and @exr:mnd-manes proves the converse. Let $a = \lim$. The principal ultrafilter of $x$ contains each neighbourhood of $x$, so it converges to $x$, and $a \circ \eta_X = 1$.

Let $\mathfrak{U}$ be an ultrafilter on $\beta X$, and let $y = a(\beta a(\mathfrak{U}))$. Let $V$ be an open set with $y \in V$. Since $\beta a(\mathfrak{U})$ converges to $y$, the set $a^{-1}(V) = \{\mathcal{F} : \lim \mathcal{F} \in V\}$ is in $\mathfrak{U}$. If $\lim \mathcal{F} \in V$, then $V \in \mathcal{F}$, since $V$ is open. So $a^{-1}(V) \subseteq \widehat{V}$, and $\widehat{V} \in \mathfrak{U}$. This says $V \in \mu_X(\mathfrak{U})$. So $\mu_X(\mathfrak{U})$ converges to $y$, and $a(\mu_X(\mathfrak{U})) = y$ by the uniqueness of limits. This is the associative law.

Let $f \colon X \to Y$ be continuous. If $\mathcal{U}$ converges to $x$, then $f(\mathcal{U})$ converges to $f(x)$ (@thm:fil-closure-filters). So $f(\lim \mathcal{U}) = \lim \beta f(\mathcal{U})$, which says that $f$ is a morphism of algebras.
:::

::: lean thm:mnd-manes
:::

Three instances follow.

1. A finite discrete space is compact Hausdorff. Here $\beta X = X$ and the structure map is the inverse of $\eta_X$.
2. In $[0, 1]$, an ultrafilter that contains the sets $[0, 1/n)$ for each $n$ goes to $0$. The structure map picks out the limit, as a sequence picks out its limit.
3. The free algebra $(\beta X, \mu_X)$ is the Stone-Čech compactification of the discrete space $X$, with the sets $\widehat{A}$ as a basis of open sets. For finite $X$ it is $X$.

The forgetful functor $\mathsf{CHaus} \to \mathsf{Set}$ is the inclusion into $\mathsf{Top}$ followed by $U$. Both have left adjoints (@prop:aft-stone-cech, @prop:adj-discrete-indiscrete), so it has a left adjoint (@prop:adj-compose). Its monad is the ultrafilter monad (@exr:mnd-chaus), so by Manes's theorem the functor is monadic. So a compact Hausdorff space is a set with one operation of infinite arity, the limit of an ultrafilter, subject to two laws.

::: check chk:mnd-ultrafilter
1. For $X = \{a, b\}$ and $A = \{a\}$, what is $\widehat{A} \subseteq \beta X$?
2. Why is no ultrafilter on $\mathbb{N}$ that contains all sets with a finite complement in the image of $\eta_{\mathbb{N}}$?
3. The space $(0, 1]$ is Hausdorff. Find an ultrafilter on it with no limit.
:::
