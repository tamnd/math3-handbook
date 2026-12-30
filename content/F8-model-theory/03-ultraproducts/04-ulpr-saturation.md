---
title: It is full
---

An equation, an inequality, a third condition: in an ultraproduct we can solve infinitely many conditions at the same time, if each finite part of them has a solution. Compactness gives such a solution in an elementary extension (@thm:lsk-compactness). Here the solution lies in the structure itself.

## A first solution

::: example ex:ulpr-transcendental (A transcendental element of $\mathbb{K}$)
Is there an element of $\mathbb{K}$ that is a root of no polynomial $f \neq 0$ with integer coefficients? There are countably many such polynomials $f_0, f_1, f_2, \dots$, so the conditions are $f_n(x) \neq 0$ for $n \in \mathbb{N}$. In $\mathbb{F}_p$ we cannot satisfy all of them, because each element is a root of $x^p - x$. But we can satisfy many of them if $p$ is large. For a prime $p$ let $n(p)$ be the largest $n \leq p$ such that some $b \in \mathbb{F}_p$ has $f_j(b) \neq 0$ for each $j < n$, and let $b(p)$ be such an element. For a fixed $n$, the polynomials $f_0, \dots, f_{n - 1}$ have together at most $d$ roots in $\mathbb{F}_p$, where $d$ is the sum of their degrees, if $p$ divides none of their leading coefficients. So $n(p) \geq n$ for all large $p$. Hence $f_n([b]) \neq 0$ in $\mathbb{K}$ for each $n$, and $[b]$ is transcendental over $\mathbb{Q}$.
:::

The general proof does the same: at each index, satisfy as many conditions as possible, up to a bound that grows. The bound was $n \leq p$. In general it comes from the ultrafilter.

::: definition def:ulpr-countably-incomplete (Countably incomplete ultrafilter)
A **countably incomplete ultrafilter** on $I$ is an ultrafilter $U$ on $I$ for which there are sets $X_0, X_1, X_2, \dots$ in $U$ with $\bigcap_{n \in \mathbb{N}} X_n = \emptyset$.
:::

::: lean def:ulpr-countably-incomplete
:::

If we replace $X_n$ by $X_0 \cap \dots \cap X_n$, the sets are still in $U$, and they form a decreasing sequence $X_0 \supseteq X_1 \supseteq \cdots$ with empty intersection. Then each $i \in X_0$ lies in a last $X_n$. A nonprincipal ultrafilter on $\mathbb{N}$ is countably incomplete, with $X_n = \{n, n + 1, \dots\}$. Each regular ultrafilter is countably incomplete: no index lies in infinitely many members of $E$, so take infinitely many different members. A principal ultrafilter is not countably incomplete. Other ultrafilters that are not countably incomplete need large sets, and the axioms of ZFC do not prove that there are any [@keisler2010, Section 5].

## Countably many conditions

::: theorem thm:ulpr-countable-saturation (Countably many conditions have a common solution)
Let $\mathcal{L}$ be countable, let $U$ be a countably incomplete ultrafilter on $I$, and let $\mathfrak{M} = \prod_{i \in I} \mathfrak{M}_i / U$. Let $A \subseteq M$ be countable, and let $\Sigma(x)$ be a set of $\mathcal{L}(A)$-formulas in the variables $x = (x_1, \dots, x_k)$. If for each finite $\Sigma_0 \subseteq \Sigma$ there is a tuple in $M^k$ that satisfies all formulas of $\Sigma_0$, then there is a tuple in $M^k$ that satisfies all formulas of $\Sigma$.
:::

::: lean thm:ulpr-countable-saturation
:::

The proof chooses one solution in each factor, as in @fig:ulpr-saturation.

::: figure fig:ulpr-saturation {fig=f8-ulpr-saturation width=0.9}
The choice of the solution. The bar over an index $i$ shows the numbers $n$ with $i \in Y_n$, so the first $n(i) + 1$ conditions have a common solution in $\mathfrak{M}_i$, and $b(i)$ is such a solution. The indices whose bar reaches a given height form a set in $U$. The picture shows ten indices, and one of them has no bar.
:::

::: proof
Since $\mathcal{L}(A)$ is countable, $\Sigma$ is countable. We may suppose that $\Sigma$ is not empty, and write $\Sigma = \{\varphi_0, \varphi_1, \dots\}$, possibly with repetitions. For each parameter in $A$ choose a function that represents it. So $\varphi_n$ is $\varphi_n(x, [a_n])$ with an $\mathcal{L}$-formula $\varphi_n(x, y_n)$ and a tuple $a_n$ of functions. Let $X_0 \supseteq X_1 \supseteq \cdots$ be sets in $U$ with empty intersection. For $n \in \mathbb{N}$ let
$$ Y_n = X_n \cap \lVert \exists x \, (\varphi_0(x, a_0) \wedge \dots \wedge \varphi_n(x, a_n)) \rVert . $$
By the hypothesis the sentence $\exists x \, (\varphi_0(x, [a_0]) \wedge \dots \wedge \varphi_n(x, [a_n]))$ is true in $\mathfrak{M}$, so $Y_n \in U$ by the theorem of Łoś. Also $Y_0 \supseteq Y_1 \supseteq \cdots$, and the intersection of all $Y_n$ is empty.

So for each $i \in Y_0$ there is a largest $n$ with $i \in Y_n$. Call it $n(i)$. Choose $b(i) \in M_i^k$ with
$$ \mathfrak{M}_i \models \varphi_0(b(i), a_0(i)) \wedge \dots \wedge \varphi_{n(i)}(b(i), a_{n(i)}(i)) . $$
For $i \notin Y_0$ let $b(i)$ be any tuple in $M_i^k$. Now fix $j$. If $i \in Y_j$, then $n(i) \geq j$, so $\mathfrak{M}_i \models \varphi_j(b(i), a_j(i))$. The set of these $i$ contains $Y_j$, so it lies in $U$, and $\mathfrak{M} \models \varphi_j([b], [a_j])$. This holds for each $j$, so the tuple $[b]$ satisfies $\Sigma$.
:::

Chapter 7 gives this property a name and studies it.

::: example ex:ulpr-cofinal (No countable set reaches the top)
Let $\mathfrak{M}$ be the ultrapower of $(\mathbb{N}, <)$ over a nonprincipal ultrafilter on $\mathbb{N}$. For a countable $A \subseteq M$ take the formulas $x > c_m$ with $m \in A$. Finitely many of them have a solution, since $\mathfrak{M}$ has no largest element. So some $b \in M$ lies above all of $A$. In $(\mathbb{R}, <)$ the countable set $\mathbb{N}$ has no upper bound. So $(\mathbb{R}, <)$ is not isomorphic to an ultraproduct of linear orders over a countably incomplete ultrafilter.
:::

## What can go wrong

The theorem has a condition on the ultrafilter, on the parameters and on the language. Without any single one of them the theorem can fail.

- *The ultrafilter.* Let $U$ be principal. The ultrapower of $(\mathbb{N}, <)$ is isomorphic to $(\mathbb{N}, <)$, and the conditions $x > 0$, $x > 1$, $x > 2$ and so on have no common solution there.
- *The parameters.* Let $\mathfrak{M}$ be infinite, and let $\Sigma$ contain the formula $x \neq c_m$ for each $m \in M$. Each finite part has a solution, and $\Sigma$ has none.
- *The language.* Let $\mathcal{L}$ have a constant $c_f$ for each function $f \colon \mathbb{N} \to \mathbb{N}$. For $i \in \mathbb{N}$ let $\mathfrak{M}_i$ be the structure with universe $\mathbb{N}$ in which $c_f$ means $f(i)$. In an ultraproduct of the $\mathfrak{M}_i$ over a nonprincipal $U$ each element is the value $[f]$ of a constant. It has infinitely many elements. So the conditions $x \neq c_f$ are finitely satisfiable and have no common solution, although they have no parameters.

In the last case the proof stops at the first step: the conditions cannot be put in a list $\varphi_0, \varphi_1, \dots$, so "the largest $n$" has no meaning.

::: check chk:ulpr-saturation
1. Let $\mathfrak{M}$ be as in @ex:ulpr-cofinal, and let $d_0 > d_1 > d_2 > \cdots$ be elements of $M$ that lie above all elements of $\mathbb{N}$. Is there an element of $M$ that lies above $\mathbb{N}$ and below each $d_n$?
2. In the proof, which property of the sets $X_n$ makes sure that $n(i)$ exists?
3. Let $\Sigma$ be finite. Does the theorem need a condition on $U$ then?
:::
