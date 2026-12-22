---
title: Consequences
---

We apply Weyl's theorem to $\mathfrak{gl}(V)$ and to a module built from a derivation.

## The parts of a matrix lie in $L$

::: proposition prop:ssla-parts-in-l (The parts of a matrix lie in $L$) {lean="none: needs the abstract Jordan decomposition, which Mathlib does not have"}
Let $V$ be a space of finite dimension over $\mathbb{C}$, and let $L \subseteq \mathfrak{gl}(V)$ be a semisimple subalgebra. Let $x \in L$ have the Jordan-Chevalley decomposition $x = s + n$ as an operator on $V$. Then $s, n \in L$. So $x_s = s$ and $x_n = n$.
:::

::: proof
Let $M$ be the space of all $y \in \mathfrak{gl}(V)$ with two properties:

1. $[y, L] \subseteq L$;
2. for each $L$-submodule $W$ of $V$, $yW \subseteq W$ and $\operatorname{tr}(y|_W) = 0$.

First, $L \subseteq M$. For $y \in L$ only the trace needs a proof. It is $0$ because $L = [L, L]$ (@cor:kill-ideals), and the trace of a commutator on $W$ is $0$.

Second, $s, n \in M$. By @eq:ssla-ad-parts, $\operatorname{ad} s$ and $\operatorname{ad} n$ are the parts of $\operatorname{ad} x$ on $\mathfrak{gl}(V)$. So they are polynomials in $\operatorname{ad} x$, and they map $L$ into $L$. Also $s$ and $n$ are polynomials in $x$, so they map each $W$ into $W$. The operator $n|_W$ is nilpotent and has trace $0$. So $\operatorname{tr}(s|_W) = \operatorname{tr}(x|_W) - \operatorname{tr}(n|_W) = 0$.

Third, $M = L$. Property 1 gives $[L, M] \subseteq L \subseteq M$, so $M$ is an $L$-module under the bracket, and $L$ is a submodule. By @thm:ssla-weyl, $M = L \oplus N$ with a submodule $N$. Then $[L, N] \subseteq L \cap N = 0$. Let $y \in N$, and let $W$ be an irreducible submodule of $V$. The operator $y|_W$ commutes with $L$. An eigenspace of $y|_W$ is a submodule, so $y|_W$ is a number. Its trace is $0$, so $y|_W = 0$. By @thm:ssla-weyl, $V$ is a sum of irreducible submodules. So $y = 0$, $N = 0$ and $M = L$.

So $s$ and $n$ lie in $L$. By the remark after @eq:ssla-ad-parts, they are $x_s$ and $x_n$.
:::

The proposition can fail for other algebras. In @ex:ssla-line-types, the line spanned by $I + E_{12}$ does not contain the parts $I$ and $E_{12}$.

## Representations keep the decomposition

::: theorem thm:ssla-preserve-jordan (Representations keep the parts) {lean="none: needs the abstract Jordan decomposition and Weyl's theorem, which Mathlib does not have"}
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$, and let $\varphi : L \to \mathfrak{gl}(V)$ be a representation of finite dimension. For each $x \in L$, the diagonalizable part of the operator $\varphi(x)$ is $\varphi(x_s)$, and its nilpotent part is $\varphi(x_n)$.
:::

::: proof
Let $L' = \varphi(L)$. If $L' = 0$, all operators are $0$. Let $L' \neq 0$. Then $L' \cong L/\ker \varphi$ is semisimple (@cor:kill-ideals).

We show first that $\varphi(x) = \varphi(x_s) + \varphi(x_n)$ is the abstract Jordan decomposition in $L'$. For $y, z \in L$ we have $\operatorname{ad} \varphi(y)(\varphi(z)) = \varphi([y, z])$. So $\varphi$ carries an eigenvector of $\operatorname{ad} x_s$ to $0$ or to an eigenvector of $\operatorname{ad} \varphi(x_s)$ on $L'$. The eigenvectors of $\operatorname{ad} x_s$ span $L$, so their images span $L'$, and $\operatorname{ad} \varphi(x_s)$ is diagonalizable on $L'$. In the same way $(\operatorname{ad} x_n)^k = 0$ gives $(\operatorname{ad} \varphi(x_n))^k = 0$ on $L'$. Also $[\varphi(x_s), \varphi(x_n)] = \varphi([x_s, x_n]) = 0$. The uniqueness in @thm:ssla-abstract-jordan proves the claim.

By @prop:ssla-parts-in-l for $L' \subseteq \mathfrak{gl}(V)$, the abstract parts of $\varphi(x)$ are its parts as an operator on $V$.
:::

So the answer to the first question of the chapter is yes. A [[semisimple-element-lie|semisimple element]] acts by a diagonalizable operator on every module of finite dimension, and an ad-nilpotent element acts by a nilpotent one. We can test the type of $x$ on any faithful module, such as $\mathbb{C}^n$ for $\mathfrak{sl}_n$.

::: corollary cor:ssla-integer-eigenvalues (Integer eigenvalues) {lean="none: needs Weyl's theorem and the modules of sl2, which Mathlib does not have"}
Let $L$ be a Lie algebra over $\mathbb{C}$ with elements $e, h, f$ such that $[h, e] = 2e$, $[h, f] = -2f$ and $[e, f] = h$. On every $L$-module $V$ of finite dimension, $h$ is diagonalizable with integer eigenvalues. The eigenvalues $a$ and $-a$ have eigenspaces of the same dimension.
:::

::: proof
The three elements define a homomorphism $\mathfrak{sl}_2(\mathbb{C}) \to L$, so $V$ is an $\mathfrak{sl}_2$-module. By @thm:ssla-weyl it is a direct sum of irreducible modules, and by @thm:sltw-classification each of these is a $V(m)$. On $V(m)$ the element $h$ is diagonal with the eigenvalues $m, m - 2, \dots, -m$, each once.
:::

## Whitehead's lemma

A derivation of $L$ is a linear map $\delta : L \to L$ with $\delta([x, y]) = [x, \delta(y)] - [y, \delta(x)]$. In this form we can replace the second $L$ by any module.

::: proposition prop:ssla-whitehead (Whitehead's first lemma) {lean="none: Mathlib has no Lie algebra cohomology in degree one with the Casimir element"}
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$, and let $V$ be an $L$-module of finite dimension. Let $\delta : L \to V$ be a linear map with
$$ \delta([x, y]) = x\delta(y) - y\delta(x) \quad \text{for all } x, y \in L . $$ {#eq:ssla-cocycle}
Then there is a vector $v \in V$ with $\delta(x) = xv$ for all $x \in L$.
:::

::: proof
On the space $E = V \oplus \mathbb{C}$ let $x \in L$ act by
$$ x(u, t) = (xu + t\delta(x), 0) . $$
This is a module: $x(y(u, t)) - y(x(u, t))$ is $([x, y]u + t(x\delta(y) - y\delta(x)), 0)$, and by @eq:ssla-cocycle this is $[x, y](u, t)$. The space $V \oplus 0$ is a submodule of codimension $1$. By @lem:ssla-codim-one it has a trivial complement. This is a line with a basis vector $(u, 1)$. For every $x$ we get $0 = x(u, 1) = (xu + \delta(x), 0)$. So $\delta(x) = -xu$, and $v = -u$ is the vector that we need.
:::

A linear map with @eq:ssla-cocycle is called a derivation from $L$ to $V$, and $x \mapsto xv$ is called inner (@fig:ssla-whitehead). For $V = L$, the proposition is @thm:kill-derivations-inner.

::: figure fig:ssla-whitehead {fig=a9-ssla-whitehead width=0.8}
A derivation $\delta$ from $\mathfrak{sl}_2$ to $V(1)$ with $\delta(e) = v_0$, $\delta(h) = -v_1$ and $\delta(f) = 0$. One vector gives all three values: $\delta(x) = xv_1$. The proposition says that every derivation has this form.
:::

::: example ex:ssla-whitehead (A derivation that is not inner)
Let $L = \mathbb{C}x$ have dimension $1$, let $V = \mathbb{C}$ be the trivial module, and let $\delta(x) = 1$. Then @eq:ssla-cocycle holds, since both sides are $0$. But $xv = 0$ for every $v \in V$, so $\delta$ is not inner. The module $E$ of the proof is $\mathbb{C}^2$ with $x$ acting by $E_{12}$, the second module of @ex:ssla-line-types.
:::

## Isotypic components

By @thm:ssla-weyl, a module $V$ of $\mathfrak{sl}_2$ over $\mathbb{C}$ is a direct sum of modules $V(m)$. Let $n_m$ be the number of summands isomorphic to $V(m)$. For $a \in \mathbb{Z}$ let $V_a$ be the eigenspace of $h$ for $a$. When $m \ge 0$, the summand $V(l)$ has the eigenvalue $m$ exactly when $l \ge m$ and $l - m$ is even. So the summands that have $m$ but not $m + 2$ are the $V(m)$, and
$$ n_m = \dim V_m - \dim V_{m+2} \quad \text{for } m \ge 0 . $$ {#eq:ssla-multiplicity}
So the numbers $n_m$ do not depend on the choice of the summands. The sum of all submodules isomorphic to $V(m)$ is the [[isotypic-component|isotypic component]] of A6 (@def:ssm-isotypic). By @ex:ssla-casimir-sl2 it is the eigenspace of $ef + \tfrac12h^2 + fe$ for the value $\tfrac12m(m + 2)$.

::: example ex:ssla-isotypic (The algebra $\mathfrak{sl}_3$ as a module of $\mathfrak{sl}_2$)
Put $\mathfrak{sl}_2$ in the top left corner of $\mathfrak{sl}_3$, with $h = E_{11} - E_{22}$. It acts on $\mathfrak{sl}_3$ by the bracket. The eigenvalue of $h$ on $E_{12}$ is $2$, on $E_{13}$ and $E_{32}$ it is $1$, on the diagonal matrices it is $0$, on $E_{23}$ and $E_{31}$ it is $-1$, and on $E_{21}$ it is $-2$. So the dimensions of $V_2$, $V_1$, $V_0$ are $1$, $2$, $2$. By @eq:ssla-multiplicity, $n_2 = 1$, $n_1 = 2$ and $n_0 = 2 - 1 = 1$, and
$$ \mathfrak{sl}_3 \cong V(2) \oplus V(1) \oplus V(1) \oplus V(0) . $$
The summand $V(2)$ is the corner itself, and $V(0)$ is spanned by $\operatorname{diag}(1, 1, -2)$. The two modules $V(1)$ are the span of $E_{13}, E_{23}$ and the span of $E_{31}, E_{32}$. They form one isotypic component of dimension $4$ (@fig:ssla-isotypic).
:::

::: figure fig:ssla-isotypic {fig=a9-ssla-isotypic width=0.9}
The module $\mathfrak{sl}_3$ of the corner $\mathfrak{sl}_2$. The columns are the eigenvalues of $h$, and each dot is one basis vector, with $z = \operatorname{diag}(1, 1, -2)$. The three shaded bands are the isotypic components for $V(2)$, $V(1)$ and $V(0)$, with the dimensions $3$, $4$ and $1$.
:::

::: example ex:ssla-isotypic-sl3 (Two modules of $\mathfrak{sl}_3$)
Let $V = \mathbb{C}^3$ for $L = \mathfrak{sl}_3(\mathbb{C})$. By @ex:ssla-casimir-tensor, the Casimir element cuts $V \otimes V$ into the symmetric tensors, of dimension $6$, and the skew tensors, of dimension $3$. The skew tensors are irreducible. Indeed, let $W$ be a submodule. The diagonal matrices have three different systems of eigenvalues on $e_i \otimes e_j - e_j \otimes e_i$, so $W \neq 0$ contains one of these vectors, and the $E_{kl}$ carry it to the others.

The symmetric tensors are irreducible too. On $e_i \otimes e_j + e_j \otimes e_i$ with $i \le j$ the six systems of eigenvalues are different, so a submodule $W \neq 0$ contains one of these vectors. From $e_i \otimes e_j + e_j \otimes e_i$ with $i \neq j$ the matrix $E_{ij}$ gives $2e_i \otimes e_i$. From $e_i \otimes e_i$ the matrices $E_{ki}$ give all the others, one after the other. So $V \otimes V$ is the sum of two irreducible modules that are not isomorphic, and each is an isotypic component. In the same way $V \otimes V^* \cong \mathfrak{sl}_3 \oplus \mathbb{C}$.
:::

::: check chk:ssla-consequences
1. Let $x \in \mathfrak{sl}_n(\mathbb{C})$ be a nilpotent matrix. Is $x \otimes 1 + 1 \otimes x$ nilpotent on $\mathbb{C}^n \otimes \mathbb{C}^n$? Give two reasons.
2. On a module $V$ of $\mathfrak{sl}_2$ the element $h$ has the eigenvalues $3, 1, 1, 1, -1, -1, -1, -3$. Find the summands.
3. Let $\delta(x) = xv$ and also $\delta(x) = xv'$ for all $x \in L$. What do you know about $v - v'$?
:::
