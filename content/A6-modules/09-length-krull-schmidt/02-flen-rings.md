---
title: Rings that are not commutative
---

## Left and right

A ring $R$ is a left module over itself, and its submodules are the left ideals. It is also a right module over itself, and its submodules are the right ideals.

::: definition def:flen-left-artinian (Left and right chain conditions)
A ring $R$ is *left Noetherian* (*left Artinian*) when $R$, as a left module over itself, is Noetherian (Artinian). It is *right Noetherian* (*right Artinian*) when $R$, as a right module over itself, is Noetherian (Artinian).
:::

::: lean def:flen-left-artinian
:::

A right $R$-module is a left module over the opposite ring $R^{\mathrm{op}}$ (@prop:lmod-right-is-left). So @sec:flen-chains applies to right modules too, and $R$ is right Artinian exactly when $R^{\mathrm{op}}$ is left Artinian. For a commutative ring, left and right ideals are the ideals, and both conditions are the conditions of A4. In general the two sides can differ.

## A ring that is Noetherian on one side only

Let $R$ be the ring of the matrices
$$ \begin{bmatrix} a & b \\ 0 & c \end{bmatrix} \qquad (a \in \mathbb{Z},\ b, c \in \mathbb{Q}) , $$
with the usual sum and product. The product of two such matrices has the entries $aa'$, $ab' + bc'$ and $cc'$, so it is again in $R$.

::: proposition prop:flen-left-not-right (Noetherian on the right only) {lean="none: the proof needs a description of the one-sided ideals of the triangular ring, a long argument that is not in Lean yet"}
The ring $R$ above is right Noetherian and not left Noetherian. It is neither left Artinian nor right Artinian.
:::

::: proof
For a subgroup $B$ of $\mathbb{Q}$, let $L_B$ be the set of the matrices with $a = c = 0$ and $b \in B$. Left multiplication gives
$$ \begin{bmatrix} a & b' \\ 0 & c \end{bmatrix} \begin{bmatrix} 0 & b \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} 0 & ab \\ 0 & 0 \end{bmatrix} , $$
and $ab \in B$ since $a \in \mathbb{Z}$. So $L_B$ is a left ideal. The chain $\mathbb{Z} \subset \frac{1}{2}\mathbb{Z} \subset \frac{1}{4}\mathbb{Z} \subset \cdots$ gives left ideals that go up for ever, and $\mathbb{Z} \supset 2\mathbb{Z} \supset 4\mathbb{Z} \supset \cdots$ gives left ideals that go down for ever. Next, the matrices with $a \in 2^k\mathbb{Z}$ form a right ideal $J_k$, since the corner of a product is $aa'$. The chain $J_0 \supset J_1 \supset \cdots$ does not stop.

Now we show that $R$ is right Noetherian. Let $P$ be the right ideal of the matrices with $c = 0$, and $Q$ the right ideal of those with $a = b = 0$. Then $R = P \oplus Q$. Right multiplication on $Q$ is multiplication of $c$ by the elements of $\mathbb{Q}$, so the submodules of $Q$ are $0$ and $Q$. In $P$, the matrices with $a = 0$ form a submodule $P_0$. The submodules of $P_0$ are again $0$ and $P_0$. In $P/P_0 \cong \mathbb{Z}$, right multiplication is multiplication of $a$ by integers, so the submodules are the ideals of $\mathbb{Z}$. All of $Q$, $P_0$ and $P/P_0$ are Noetherian, so $R$ is Noetherian by @prop:flen-extension, used twice.
:::

@fig:flen-left-right shows the two kinds of ideals. The left ideals see $b$ as an element of the $\mathbb{Z}$-module $\mathbb{Q}$, which has long chains. The right ideals see $b$ as an element of the $\mathbb{Q}$-module $\mathbb{Q}$, which is simple.

::: figure fig:flen-left-right {fig=a6-flen-left-right width=0.9}
The ring $R$ of upper triangular matrices with $a \in \mathbb{Z}$ and $b, c \in \mathbb{Q}$. Left: the left ideals $L_B$ for $B = \mathbb{Z}, \frac{1}{2}\mathbb{Z}, \frac{1}{4}\mathbb{Z}, \dots$ go up for ever, since the left factor multiplies $b$ by an integer. Right: the right ideal $P$ has the chain $P \supset P_0 \supset 0$, with $P/P_0 \cong \mathbb{Z}$ Noetherian and $P_0 \cong \mathbb{Q}$ simple, since the right factor multiplies $b$ by any rational number.
:::

## Algebras of finite dimension

Let $k$ be a field. A $k$-algebra $A$ of finite dimension over $k$ is left and right Noetherian and Artinian. Indeed, each left or right ideal is closed under the scalars $\lambda \cdot 1$, so it is a subspace, and a strict chain of subspaces has at most $\dim A + 1$ terms. This applies to the matrix ring $M_n(k)$, to the ring $T_n(k)$ of the upper triangular $n \times n$ matrices, and to the group algebra $k[G]$ of a finite group. By @cor:flen-finitely-generated, each finitely generated module over such an algebra is Noetherian and Artinian.

The same holds for $M_n(D)$ over a division ring $D$. A left ideal $L$ of $M_n(D)$ is closed under left multiplication by the scalar matrices $dI$, so it is a subspace of $M_n(D) \cong D^{n^2}$ over $D$. A strict chain of subspaces of $D^m$ has at most $m + 1$ terms, by @prop:flen-vector-space below. For the right ideals, use the right action of $D$.

::: check chk:flen-rings
1. Let $R'$ be the ring of the upper triangular matrices with $a, b \in \mathbb{Q}$ and $c \in \mathbb{Z}$. Find a right ideal of $R'$ like $L_B$, and decide on which side $R'$ is Noetherian.
2. Is the ring $M_2(\mathbb{Z})$ left Noetherian? Is it left Artinian?
3. Find the left ideals of $T_2(k)$ that contain the matrix $E_{12}$.
:::
