---
title: Representations and modules
---

A Lie algebra acts on vector spaces by linear maps, with its bracket turned into the commutator $xy - yx$ of operators. This section defines these actions and builds new ones from old.

## Representations

::: definition def:lalg-representation (Representation)
A **representation of a Lie algebra** $L$ on a vector space $V$ is a homomorphism of Lie algebras $\rho : L \to \mathfrak{gl}(V)$.
:::

So $\rho([x, y]) = \rho(x)\rho(y) - \rho(y)\rho(x)$ for all $x, y \in L$. The inclusion of $\mathfrak{sl}_n$, $\mathfrak{so}_n$ or $\mathfrak{sp}_{2n}$ in $\mathfrak{gl}_n$ or $\mathfrak{gl}_{2n}$ is a representation, the natural representation. The zero map is the trivial representation.

::: proposition prop:lalg-adjoint (The adjoint representation)
For every Lie algebra $L$, the map $\operatorname{ad} : L \to \mathfrak{gl}(L)$, $x \mapsto \operatorname{ad} x$, is a representation, the **adjoint representation**. Its kernel is the center $Z(L)$.
:::

::: proof
The map is linear. The form @eq:lalg-jacobi-leibniz of the Jacobi identity gives $[x, [y, z]] = [[x, y], z] + [y, [x, z]]$, which rearranged reads
$$ (\operatorname{ad}[x, y])(z) = [x, [y, z]] - [y, [x, z]] = (\operatorname{ad} x \operatorname{ad} y - \operatorname{ad} y \operatorname{ad} x)(z) . $$
So $\operatorname{ad}[x, y] = [\operatorname{ad} x, \operatorname{ad} y]$. The kernel is the set of $x$ with $[x, z] = 0$ for all $z$, which is $Z(L)$.
:::

So the Jacobi identity has two readings: each $\operatorname{ad} x$ is a derivation, and $\operatorname{ad}$ keeps brackets.

::: example ex:lalg-adjoint-sl2 (The adjoint representation of sl_2)
In the basis $e, h, f$, column $j$ of $\operatorname{ad} x$ holds the coordinates of the bracket of $x$ with basis vector $j$. From @eq:lalg-sl2-table, $\operatorname{ad} e$ sends $e, h, f$ to $0, -2e, h$, and $\operatorname{ad} f$ sends them to $-h, 2f, 0$. So
$$ \operatorname{ad} e = \begin{bmatrix} 0 & -2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}, \qquad \operatorname{ad} h = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & -2 \end{bmatrix}, \qquad \operatorname{ad} f = \begin{bmatrix} 0 & 0 & 0 \\ -1 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix} . $$ {#eq:lalg-ad-sl2}
Then $\operatorname{ad} e \operatorname{ad} f - \operatorname{ad} f \operatorname{ad} e = \operatorname{diag}(2, 2, 0) - \operatorname{diag}(0, 2, 2) = \operatorname{ad} h$, as @prop:lalg-adjoint promises for $[e, f] = h$ (@fig:lalg-adjoint).
:::

::: figure fig:lalg-adjoint {fig=a9-lalg-adjoint width=0.95}
The matrices of $\operatorname{ad} e$, $\operatorname{ad} h$ and $\operatorname{ad} f$ in the basis $e$, $h$, $f$, above the arrows they define. On the line of weights $-2$, $0$, $2$ of $f$, $h$, $e$, the map $\operatorname{ad} e$ moves each basis vector one step right, $\operatorname{ad} f$ moves it one step left, and $\operatorname{ad} h$ scales it by its weight.
:::

When $Z(L) = 0$, the adjoint representation is injective, so $L$ is a Lie algebra of matrices. Ado's theorem, stated in Chapter 5, says this holds for every Lie algebra of finite dimension.

## Modules

::: definition def:lalg-module (Lie module)
A **Lie module** over a Lie algebra $L$ is a vector space $V$ with a bilinear map $L \times V \to V$, $(x, v) \mapsto x \cdot v$, such that
$$ [x, y] \cdot v = x \cdot (y \cdot v) - y \cdot (x \cdot v) \qquad \text{for all } x, y \in L, \ v \in V . $$
:::

We also say $L$-module, and we write $xv$ for $x \cdot v$. A representation $\rho$ on $V$ gives a module with $xv = \rho(x)v$. Conversely a module gives the representation $\rho(x)(v) = xv$. So the two words name the same thing. A submodule of $V$ is a subspace $W$ with $xW \subseteq W$ for all $x \in L$. A homomorphism of modules is a linear map $\varphi : V \to W$ with $\varphi(xv) = x\varphi(v)$.

::: definition def:lalg-irreducible (Irreducible Lie module)
An **irreducible Lie module** over $L$ is a nonzero Lie module $V$ whose only submodules are $0$ and $V$.
:::

The submodules of the adjoint module are the subspaces $I$ with $[L, I] \subseteq I$, which are the ideals. So the adjoint module of a simple Lie algebra, such as $\mathfrak{sl}_2$ by @thm:lalg-sl2-simple, is irreducible. The natural module $k^2$ of $\mathfrak{sl}_2$ is irreducible over every field. Take $v = (a, b) \ne 0$ in a submodule $W$. Then $ev = (b, 0)$ and $fv = (0, a)$ lie in $W$. If $b \ne 0$, then $\mathbf{e}_1 \in W$, and $f\mathbf{e}_1 = \mathbf{e}_2 \in W$. If $a \ne 0$, then $\mathbf{e}_2 \in W$, and $e\mathbf{e}_2 = \mathbf{e}_1 \in W$. Either way $W = k^2$. Chapter 2 finds all irreducible modules of $\mathfrak{sl}_2$ over $\mathbb{C}$, one for each dimension.

## New modules from old

::: proposition prop:lalg-new-modules (Constructions of modules)
Let $V$ and $W$ be modules over a Lie algebra $L$. Each of the following is a module over $L$.

1. A submodule $U$ of $V$, and the quotient space $V/U$ with $x(v + U) = xv + U$.
2. The direct sum $V \oplus W$ with $x(v, w) = (xv, xw)$.
3. The dual space $V^*$ with $(x\varphi)(v) = -\varphi(xv)$.
4. The tensor product $V \otimes W$ with $x(v \otimes w) = xv \otimes w + v \otimes xw$.
:::

::: proof
In part 1, the action on $V/U$ is well defined since $xU \subseteq U$. The module rule holds in parts 1 and 2 because it holds in $V$ and in $W$.

For part 3, the action is bilinear. For $x, y \in L$ and $v \in V$, $(x(y\varphi))(v) = -(y\varphi)(xv) = \varphi(yxv)$. So
$$ (x(y\varphi) - y(x\varphi))(v) = \varphi(yxv - xyv) = -\varphi([x, y]v) = ([x, y]\varphi)(v) . $$

For part 4, the map $(v, w) \mapsto xv \otimes w + v \otimes xw$ is bilinear, so @thm:tp-universal gives the action of $x$ on $V \otimes W$. Apply $x$ after $y$:
$$ x(y(v \otimes w)) = xyv \otimes w + yv \otimes xw + xv \otimes yw + v \otimes xyw . $$
In $x(y(v \otimes w)) - y(x(v \otimes w))$ the two middle terms cancel, and what is left is $[x, y]v \otimes w + v \otimes [x, y]w = [x, y](v \otimes w)$. The pure tensors span $V \otimes W$, so the rule holds on all of it.
:::

The rules come from groups, which act by $g(v \otimes w) = gv \otimes gw$ and $(g\varphi)(v) = \varphi(g^{-1}v)$. Put $g = e^{tx}$ and take the derivative at $t = 0$. In the dual basis, $x$ acts on $(k^n)^*$ by the matrix $-x^{\mathsf T}$ (@exr:lalg-dual-module).

Chapter 10 builds an associative algebra $U(L)$ whose left modules, in the sense of @def:lmod-left-module, are the Lie modules over $L$.

::: check chk:lalg-representations
1. Write down the matrix of $\operatorname{ad} x$ and $\operatorname{ad} y$ for the algebra with $[x, y] = y$, in the basis $x, y$.
2. Is the trivial module of dimension $2$ irreducible?
3. Let $L$ act on $V \otimes W$ by $x(v \otimes w) = xv \otimes xw$. Which part of the module rule fails?
:::
