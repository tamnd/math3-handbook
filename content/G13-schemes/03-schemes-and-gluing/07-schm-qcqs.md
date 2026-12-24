---
title: Functions with a denominator
---

## Two finiteness conditions

On an affine scheme $\operatorname{Spec} A$ the functions on $D(f)$ are the fractions $a/f^n$. On a general scheme a function on $X_f$ has a denominator on each affine piece. To find one denominator for all pieces we need finitely many pieces, and finitely many pieces in the overlaps.

::: definition def:schm-qcqs (Quasi-compact and quasi-separated)
A scheme $X$ is *quasi-compact* if every open cover of $X$ has a finite subcover. It is a **quasi-separated scheme** if the intersection of any two quasi-compact open subsets of $X$ is quasi-compact.
:::

::: lean def:schm-qcqs
:::

A scheme is quasi-compact exactly when it is a finite union of affine open sets (@exr:schm-quasi-compact). An affine scheme is quasi-separated: a quasi-compact open set of $\operatorname{Spec} A$ is a finite union of basic open sets $D(f)$, and $D(f) \cap D(g) = D(fg)$. For other schemes one finite cover is enough for a test.

::: lemma lem:schm-qs-test (A test on one cover) {lean="none: the proof is long and is left to a later pass"}
Let $X = U_1 \cup \dots \cup U_r$ be a finite cover by affine open sets such that $U_i \cap U_j$ is quasi-compact for all $i, j$. Then $X$ is quasi-compact and quasi-separated.
:::

::: proof
$X$ is a finite union of quasi-compact sets, so it is quasi-compact. Let $V$ be a quasi-compact open set. It is a finite union of sets $W$, each of them basic in some $U_i$. The set $U_i \cap U_j$ is quasi-compact and open in the affine scheme $U_i$. So $W \cap U_j = W \cap (U_i \cap U_j)$ is an intersection of two quasi-compact open sets of $U_i$, and it is quasi-compact. Hence $V \cap U_j$ is quasi-compact for each $j$.

Let $V'$ be a second quasi-compact open set. Then $V \cap V'$ is the union of the $r$ sets $(V \cap U_j) \cap (V' \cap U_j)$. Each is an intersection of two quasi-compact open sets of the affine scheme $U_j$, so it is quasi-compact.
:::

Every locally Noetherian scheme is quasi-separated (@exr:schm-noetherian-qs). The spaces $\mathbb{P}^n_A$ are quasi-compact and quasi-separated for all rings $A$, since their pieces meet in affine open sets. A scheme that is not quasi-separated must have an affine piece whose ring is not Noetherian, as in @exr:schm-two-origins-plane.

## One denominator for all pieces

::: lemma lem:schm-qcqs (Functions on the open set where f is invertible)
Let $X$ be a scheme and $f \in \Gamma(X, \mathcal{O}_X)$.

1. Let $X$ be quasi-compact, and let $a \in \Gamma(X, \mathcal{O}_X)$ with $a|_{X_f} = 0$. Then $f^na = 0$ for some $n \ge 0$.
2. Let $X$ be quasi-compact and quasi-separated, and let $b \in \mathcal{O}_X(X_f)$. Then there are $n \ge 0$ and $c \in \Gamma(X, \mathcal{O}_X)$ with $c|_{X_f} = f^nb$.

So for a quasi-compact and quasi-separated scheme $X$ the homomorphism
$$ \Gamma(X, \mathcal{O}_X)_f \to \mathcal{O}_X(X_f) , \qquad a/f^n \mapsto a|_{X_f} \, f^{-n} $$ {#eq:schm-qcqs}
is an isomorphism.
:::

::: proof
Let $X = U_1 \cup \dots \cup U_r$ with affine open sets $U_i$. The set $U_i \cap X_f$ is the basic open set of $f|_{U_i}$ in $U_i$, so $\mathcal{O}_X(U_i \cap X_f) = \mathcal{O}_X(U_i)_f$.

1. The restriction of $a$ to $U_i$ is $0$ in $\mathcal{O}_X(U_i)_f$. So $f^{n_i}a = 0$ on $U_i$ for some $n_i$. Take $n$ as the largest of the $n_i$. Then $f^na = 0$ on all $U_i$, so $f^na = 0$.
2. On $U_i \cap X_f$ we have $b = c_i/f^m$ with $c_i \in \mathcal{O}_X(U_i)$. We take the same $m$ for all $i$. On $U_i \cap U_j \cap X_f$ both $c_i$ and $c_j$ are equal to $f^mb$, so $c_i - c_j$ is $0$ there. The scheme $U_i \cap U_j$ is quasi-compact, since $X$ is quasi-separated. By part 1 for this scheme, $f^s(c_i - c_j) = 0$ on $U_i \cap U_j$ for some $s$, and we take the same $s$ for all pairs. So the functions $f^sc_i$ agree on the overlaps and glue to a function $c \in \Gamma(X, \mathcal{O}_X)$. On $X_f$ it is $f^{s+m}b$.

In @eq:schm-qcqs the injectivity is part 1: if $a|_{X_f}f^{-n} = 0$, then $f^ra = 0$ for some $r$, and $a/f^n = 0$. The surjectivity is part 2.
:::

::: lean lem:schm-qcqs
:::

Quasi-compactness cannot be dropped (@exr:schm-no-qc).

## When is a scheme affine?

The canonical map $u_X : X \to \operatorname{Spec}\Gamma(X, \mathcal{O}_X)$ decides whether $X$ is affine (@cor:aff-canonical-map), but it can be hard to compute. The next criterion asks only for a few functions.

::: theorem thm:schm-affine-criterion (A criterion for affine schemes)
Let $X$ be a scheme and $A = \Gamma(X, \mathcal{O}_X)$. Then $X$ is affine exactly when there are finitely many $f_1, \dots, f_n \in A$ that generate the ideal $A$ and for which all open sets $X_{f_i}$ are affine.
:::

::: proof
If $X$ is affine, take $n = 1$ and $f_1 = 1$.

Conversely, let such $f_i$ be given. *They give a cover.* Write $1 = \sum_i c_if_i$ in $A$. If a point $x$ lies in no $X_{f_i}$, then $1 = \sum_i c_i(x)f_i(x) = 0$ in the field $\kappa(x)$. This is impossible. So $X = X_{f_1} \cup \dots \cup X_{f_n}$.

*The scheme $X$ is quasi-compact and quasi-separated.* The set $X_{f_i} \cap X_{f_j}$ is the basic open set of $f_j|_{X_{f_i}}$ in the affine scheme $X_{f_i}$. So it is affine, and it is quasi-compact. Now use @lem:schm-qs-test.

*The canonical map is an isomorphism.* By @eq:aff-preimage we have $u_X^{-1}(D(f_i)) = X_{f_i}$. The restriction $X_{f_i} \to D(f_i) = \operatorname{Spec} A_{f_i}$ is a morphism of affine schemes, and it belongs to the homomorphism $A_{f_i} \to \mathcal{O}_X(X_{f_i})$. By @lem:schm-qcqs this is an isomorphism of rings, so $X_{f_i} \to D(f_i)$ is an isomorphism (@cor:aff-duality). The sets $D(f_i)$ cover $\operatorname{Spec} A$, since the $f_i$ generate $A$. So $u_X$ is an isomorphism.
:::

::: lean thm:schm-affine-criterion
:::

The condition that the $f_i$ generate $A$ is needed. In the punctured plane $U$ the functions $x$ and $y$ have affine sets $U_x$ and $U_y$ that cover $U$. But $x$ and $y$ do not generate $k[x, y]$, and $U$ is not affine.

::: example ex:schm-product-of-fields (Infinitely many points against one ring)
Let $X = \bigsqcup_p \operatorname{Spec}\mathbb{F}_p$ over all prime numbers $p$. Its points are the prime numbers, with the discrete topology. A function on $X$ is a family of values, so $B = \Gamma(X, \mathcal{O}_X) = \prod_p \mathbb{F}_p$. The space $X$ is not quasi-compact, so $X$ is not affine, and $\operatorname{Spec} B$ is another scheme.

Let $e_p \in B$ be the element with the entry $1$ at $p$ and $0$ at all other places. The image of the point $p$ in $\operatorname{Spec} B$ is the kernel of the projection $B \to \mathbb{F}_p$, and $e_p$ is not in it. The families with only finitely many nonzero entries form an ideal $I \ne B$. Let $\mathfrak{m}$ be a maximal ideal with $I \subseteq \mathfrak{m}$. It contains all $e_p$, so it is not in the image of $X$. So $\operatorname{Spec} B$ has more points than $X$.

What is the characteristic of $B/\mathfrak{m}$? For a prime number $p$ the element $p + e_p$ has no entry $0$: at $p$ it is $1$, and at $q \ne p$ it is $p \ne 0$ in $\mathbb{F}_q$. So it is a unit. Since $e_p \in \mathfrak{m}$, the number $p$ is not in $\mathfrak{m}$. This holds for all $p$, so $B/\mathfrak{m}$ is a field of characteristic $0$, made from finite fields.
:::

::: check chk:schm-qcqs
1. Let $X = \mathbb{P}^1_A$. Which open sets are $X_f$ for $f \in \Gamma(X, \mathcal{O}_X)$?
2. Let $X$ be the line with two origins over $k$ and $f = t$. Compute both sides of @eq:schm-qcqs.
3. Where does the proof of part 2 of @lem:schm-qcqs use that $X$ is quasi-separated?
4. Is the union of the two affine open sets $D(x)$ and $D(y - 1)$ in $\operatorname{Spec} k[x, y]$ affine?
:::
