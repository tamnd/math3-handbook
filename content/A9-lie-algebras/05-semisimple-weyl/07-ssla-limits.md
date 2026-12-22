---
title: Where the theorem fails
---

Weyl's theorem has three hypotheses: $L$ is semisimple, the characteristic is $0$, and the dimension is finite. Without any one of them it is false. At the end we state two theorems about all Lie algebras of finite dimension.

## An algebra that is not semisimple

::: example ex:ssla-no-complement (The line spanned by $e$)
Let $L = \mathbb{C}e \subseteq \mathfrak{b}_2$ act on $\mathbb{C}^2$ with $e = E_{12}$. The line $W = \mathbb{C}e_1$ is a submodule. Let $u = ae_1 + be_2$ with $b \neq 0$ span another line. Then $eu = be_1$ is not in $\mathbb{C}u$. So $W$ is the only invariant line (@fig:ssla-no-complement), and it has no complement. The same holds for all of $\mathfrak{b}_2$ and for $\mathfrak{n}_2$.
:::

::: figure fig:ssla-no-complement {fig=a9-ssla-no-complement width=0.75}
The action of $e$ on $\mathbb{C}^2$, drawn in the real plane. The operator $e$ sends each $u = ae_1 + be_2$ to $be_1$. The horizontal line is invariant. Three other lines are drawn, and on each one the arrow $eu$ leaves the line.
:::

In fact the converse of Weyl's theorem holds. If $L \neq 0$ and every module of finite dimension over $\mathbb{C}$ is a sum of irreducible modules, then $L$ is semisimple (@exr:ssla-converse).

What goes wrong in the proof? For $\mathbb{C}e$ on $\mathbb{C}^2$ the trace form is $0$, since $e^2 = 0$. So there is no dual basis and no Casimir element.

## Characteristic $p$

::: example ex:ssla-char-p (Polynomials of degree $p$)
Let $k$ have the characteristic $p > 0$, and let $V$ be the space of the homogeneous polynomials of degree $p$ in $k[X, Y]$. The algebra $\mathfrak{sl}_2(k)$ acts by the derivations
$$ e = X\partial_Y, \qquad f = Y\partial_X, \qquad h = X\partial_X - Y\partial_Y . $$
Since $\partial_X X^p = pX^{p-1} = 0$ and $\partial_Y Y^p = 0$, the span $W$ of $X^p$ and $Y^p$ is a trivial submodule. Now
$$ e(X^{p-1}Y) = X^p, \qquad f(XY^{p-1}) = Y^p . $$
Suppose that $V = W \oplus U$ with a submodule $U$, and write $X^{p-1}Y = w + u$. Then $X^p = ew + eu = eu \in U$. But $X^p \in W$ and $X^p \neq 0$, a contradiction. So $W$ has no complement.
:::

This works for each prime $p$. For $p > 2$ the algebra $\mathfrak{sl}_2(k)$ is simple (@thm:lalg-sl2-simple), so the characteristic is the reason. Chapter 2 finds such a module for $p = 3$. For $p = 3$ we can see one step of our proof that breaks. The trace of $c_V$ is $\dim L = 3 = 0$ in $k$, so $\lambda \dim W = \dim L$ no longer gives $\lambda \neq 0$. Cartan's criterion fails in characteristic $p$ as well.

## Infinite dimension

::: example ex:ssla-infinite (A module of infinite dimension)
Let $V$ have the basis $w_0, w_1, w_2, \dots$ over $\mathbb{C}$, and put
$$ hw_i = -2iw_i, \qquad fw_i = (i + 1)w_{i+1}, \qquad ew_i = (1 - i)w_{i-1}, $$
with $w_{-1} = 0$. These are the rules @eq:ssla-vm for $m = 0$, without an end. Let us check $[e, f] = h$. We have $efw_i = -(i + 1)iw_i$ and $few_i = (1 - i)iw_i$, and the difference is $-2iw_i$. The two other relations hold because $e$ and $f$ move the eigenvalue $-2i$ of $h$ by $2$ and $-2$. So $V$ is a module of $\mathfrak{sl}_2$.

Since $ew_1 = 0$, the span $W$ of $w_1, w_2, \dots$ is a submodule. A complement would have dimension $1$, so it would be a trivial module. But $f$ is injective on $V$, and it acts as $0$ on no line. So $W$ has no complement.
:::

This is a module of the kind that Chapter 11 studies for every semisimple algebra. The two values of the Casimir element are the same here: $ef + \tfrac12h^2 + fe$ is $0$ on $w_0$ and on $w_1$, so on all of $V$. The trace of $c$ is not defined, and the proof has no other way to separate $W$ from the quotient.

## Levi's theorem and Ado's theorem

A general Lie algebra $L$ of finite dimension has the solvable ideal $\operatorname{Rad} L$, and the quotient $L/\operatorname{Rad} L$ is $0$ or semisimple.

Levi's theorem says that over a field of characteristic $0$ there is a subalgebra $S$ with
$$ L = S \oplus \operatorname{Rad} L \quad \text{as vector spaces} . $$ {#eq:ssla-levi}
So $S$ is isomorphic to $L/\operatorname{Rad} L$. In general $S$ is not an ideal (@ex:nsol-levi-affine). We do not prove this theorem, but we can show how it is connected to this chapter.

Let $L$ be over $\mathbb{C}$, and suppose that $R = \operatorname{Rad} L$ is abelian. Let $S_0 = L/R$. Choose a linear map $\sigma : S_0 \to L$ that gives a representative of each class. The space $R$ is an $S_0$-module by $xr = [\sigma(x), r]$. This does not depend on $\sigma$, because $R$ is abelian. The map
$$ \omega(x, y) = [\sigma(x), \sigma(y)] - \sigma([x, y]) $$
has values in $R$. We want to change $\sigma$ so that $\omega$ becomes $0$, for then $\sigma(S_0)$ is a subalgebra. The Jacobi identity gives a condition on $\omega$, and the next lemma says that this condition is enough.

Whitehead's second lemma says the following. Let $S_0$ be a semisimple Lie algebra over a field of characteristic $0$, and $R$ a module of finite dimension. Let $\omega : S_0 \times S_0 \to R$ be bilinear with $\omega(x, x) = 0$ and
$$ x\omega(y, z) + y\omega(z, x) + z\omega(x, y) = \omega([x, y], z) + \omega([y, z], x) + \omega([z, x], y) . $$
Then there is a linear map $g : S_0 \to R$ with
$$ \omega(x, y) = xg(y) - yg(x) - g([x, y]) . $$ {#eq:ssla-whitehead-two}

With this $g$, put $\sigma' = \sigma - g$. Then $[\sigma'(x), \sigma'(y)] = [\sigma(x), \sigma(y)] - xg(y) + yg(x)$, and by @eq:ssla-whitehead-two this is $\sigma'([x, y])$. So $\sigma'(S_0)$ is a subalgebra, and @eq:ssla-levi holds. An induction on $\dim L$ then gives the case where $R$ is not abelian. The proof of the second lemma also uses a Casimir element. [@jacobson1962, Chapter III] proves both lemmas of Whitehead and Levi's theorem.

Ado's theorem says that every Lie algebra $L$ of finite dimension over a field of characteristic $0$ has a faithful module of finite dimension. So $L$ is isomorphic to a subalgebra of some $\mathfrak{gl}_n$. When the center of $L$ is $0$, the adjoint module is faithful, and there is nothing more to prove. So the theorem holds for every semisimple algebra. The difficulty is an algebra with a center. The Heisenberg algebra needs the module of the $3 \times 3$ matrices, since its adjoint module is not faithful. A proof is in [@jacobson1962, Chapter VI].

::: check chk:ssla-limits
1. Let $L = \mathbb{C}h$ act on a module by a diagonalizable operator. Does every submodule have a complement?
2. In @ex:ssla-char-p with $p = 2$, write the matrices of $e$ and $f$ in the basis $X^2, XY, Y^2$.
3. Find a subalgebra $S$ as in @eq:ssla-levi for $\mathfrak{gl}_n(\mathbb{C})$.
:::
