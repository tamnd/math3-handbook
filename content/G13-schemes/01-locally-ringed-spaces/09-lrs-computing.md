---
title: Sheaves on a finite space by machine
---

## A sheaf as a list of matrices

Let $X$ be a finite topological space. Each point $x$ has a smallest open neighbourhood $U_x$, the intersection of the open sets that contain $x$. If $y \in U_x$, then $U_y \subseteq U_x$. We draw an arrow from $x$ to $y$ when $y \in U_x$, as in @fig:lrs-finite. A set is open when no arrow leaves it.

A sheaf on $X$ is given by its values on the sets $U_x$ (@prop:shv-finite). Fix a prime number $p$. For a sheaf $\mathcal{F}$ of vector spaces over $\mathbb{F}_p$ with values of finite dimension, the data are

- a dimension $d_x$ for each point $x$, where $V_x = \mathbb{F}_p^{d_x}$ is the space $\mathcal{F}(U_x)$,
- a matrix $r_{xy} : V_x \to V_y$ with $d_y$ rows and $d_x$ columns for each $y \in U_x$ with $y \ne x$,

such that $r_{xz} = r_{yz} \, r_{xy}$ for all $y \in U_x$ and $z \in U_y$, where $r_{xx}$ is the identity. Each open set around $x$ contains $U_x$, so $V_x$ is also the stalk at $x$.

::: figure fig:lrs-finite {fig=g13-lrs-finite width=0.95}
Two finite spaces. Next to each point $x$ stands the value of the sheaf on $U_x$. Left: the glued space of @ex:lrs-two-gluings with its rings $R_1$, $R_2$ and $K$. Right: a circle with four points and the twisted sheaf. Each matrix has one entry, and only the one from $b$ to $d$ is $-1$. A hollow circle is an open point.
:::

By @prop:shv-finite a section over an open set $W$ is a family $(s_x)_{x \in W}$ with $s_x \in V_x$ and $r_{xy} s_x = s_y$ for all $x \in W$ and $y \in U_x$. So
$$ \mathcal{F}(W) = \ker \Bigl( \prod_{x \in W} V_x \longrightarrow \prod_{x \in W} \ \prod_{y \in U_x, \, y \ne x} V_y \Bigr) , \qquad (s_x) \longmapsto (r_{xy} s_x - s_y) . $$ {#eq:lrs-kernel}

## The algorithm

::: algorithm alg:lrs-sections (Sections over an open set)
1. give each point $x \in W$ a block of $d_x$ columns, one for each entry of $s_x$
2. for each $x \in W$ and each $y \in U_x$ with $y \ne x$:
3. | for $i = 1, \dots, d_y$: add a row with row $i$ of $r_{xy}$ in the block of $x$ and $-1$ in column $i$ of the block of $y$
4. return a basis of the kernel of the matrix over $\mathbb{F}_p$, by row reduction
:::

```go file=examples/G13/sheaves/sheaves.go region=sections
at, n := s.offsets(w)
var rows [][]int
for _, x := range w {
    for _, y := range s.Opens[x] {
        if y == x {
            continue
        }
        for i, r := range s.Res[[2]int{x, y}] {
            row := make([]int, n) // the entry i of r s_x - s_y
            copy(row[at[x]:], r)
            row[at[y]+i] = s.P - 1
            rows = append(rows, row)
        }
    }
}
return kernel(rows, n, s.P)
```

The function `kernel` is [[row-reduction|row reduction]] modulo $p$. The algorithm is correct, because the rows are the equations in @eq:lrs-kernel. If $X$ has $n$ points and all $d_x \le d$, the matrix has at most $nd$ columns and $n^2 d$ rows. Row reduction then takes at most $n^2 d \cdot (nd)^2 = n^4 d^3$ multiplications, up to a constant factor.

::: algorithm alg:lrs-support (Support of a section)
1. start with the empty list
2. for each $x \in W$: if the block of $x$ in the vector of $s$ has an entry that is not $0$ in $\mathbb{F}_p$, add $x$ to the list
3. return the list
:::

```go file=examples/G13/sheaves/sheaves.go region=support
at, _ := s.offsets(w)
var out []int
for _, x := range w {
    germ := v[at[x] : at[x]+s.Dim[x]]
    if slices.ContainsFunc(germ, func(a int) bool { return a%s.P != 0 }) {
        out = append(out, x)
    }
}
return out
```

The block of $x$ is the germ $s_x$, so the list is the support (@def:lrs-support).

## Counting components

::: example ex:lrs-finite-constant (The constant sheaf on a finite space)
Let $\mathcal{F} = \underline{\mathbb{F}_p}$. All $V_x$ are $\mathbb{F}_p$, and all matrices are $(1)$. So a section over $W$ has $s_x = s_y$ when there is an arrow from $x$ to $y$. Let $C_1, \dots, C_c$ be the classes of points of $W$ that are joined by chains of arrows in any direction. A section is one number for each class, so $\mathcal{F}(W)$ has the dimension $c$.

The classes are the connected components of $W$. Indeed no arrow leaves a class, so each class is open, and as the complement of the other classes it is closed. If a class is the union of disjoint open sets $A$ and $B$, no arrow joins $A$ and $B$, and so one of them is empty.

The program finds the dimension of the kernel instead. Its tests compare this with $c$ for all open sets of $60$ random spaces, and the two counts agree.
:::

## A circle with four points

Let $X = \{a, b, c, d\}$ with $U_a = \{a, c, d\}$, $U_b = \{b, c, d\}$, $U_c = \{c\}$ and $U_d = \{d\}$, as on the right in @fig:lrs-finite. This space imitates the circle of @fig:lrs-twisted. Send two points of the circle to $a$ and $b$, and send the two open arcs between them to $c$ and $d$. This map is continuous: the preimages of $U_a$ and $U_b$ are the circle without one point, and that of $\{c, d\}$ is the union of the two arcs, like $P$ and $Q$ in @ex:lrs-twisted.

::: example ex:lrs-finite-circle (The two sheaves by hand and by machine)
All stalks are $\mathbb{F}_p$. The matrix from $b$ to $d$ is $(q)$, and the other three are $(1)$. No two arrows follow each other, so there is no condition on the matrices. For $q = 1$ we have the constant sheaf and for $q = -1$ the twisted one.

*By hand.* A global section is a family with $s_c = s_a$, $s_d = s_a$, $s_c = s_b$ and $s_d = q s_b$. So $s_a = s_b$ and $(q - 1) s_b = 0$. If $q \ne 1$ in $\mathbb{F}_p$, the only section is $0$.

*By machine.* In the order $a, b, c, d$ the rows of the matrix for $W = X$ are
$$ \begin{pmatrix} 1 & 0 & -1 & 0 \\ 1 & 0 & 0 & -1 \\ 0 & 1 & -1 & 0 \\ 0 & q & 0 & -1 \end{pmatrix} . $$
Its determinant is $1 - q$, up to a sign. For the seven open sets the program finds the dimensions

| $W$ | $\varnothing$ | $\{c\}$ | $\{d\}$ | $\{c, d\}$ | $U_a$ | $U_b$ | $X$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $q = 1$, each $p$ | $0$ | $1$ | $1$ | $2$ | $1$ | $1$ | $1$ |
| $q = -1$, $p = 3$ | $0$ | $1$ | $1$ | $2$ | $1$ | $1$ | $0$ |
| $q = -1$, $p = 2$ | $0$ | $1$ | $1$ | $2$ | $1$ | $1$ | $1$ |

In $\mathbb{F}_2$ we have $-1 = 1$, so for $p = 2$ the twisted sheaf is the constant one. For odd $p$ the dimensions differ only over $X$.
:::

::: check chk:lrs-computing
1. What are the sizes of the matrices for $W = U_a$ and for $W = \{c, d\}$ in @ex:lrs-finite-circle?
2. The algorithm never uses the condition $r_{xz} = r_{yz} \, r_{xy}$. Give matrices on a space with three points that violate it, and say what goes wrong.
3. Let $X = \{s, \eta\}$ be the space of @ex:lrs-two-point. Give a sheaf of vector spaces over $\mathbb{F}_3$ and a global section with the support $\{s\}$. Is there a global section of a sheaf with the support $\{\eta\}$?
:::
