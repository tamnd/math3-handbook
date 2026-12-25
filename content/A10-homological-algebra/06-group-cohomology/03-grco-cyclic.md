---
title: Cyclic groups and free groups
---

## Two maps that alternate

Let $G = C_n$ be cyclic of order $n$ with generator $s$. In $\mathbb{Z}[G]$ take the elements
$$ s - 1 \qquad \text{and} \qquad N = 1 + s + s^2 + \cdots + s^{n-1} , $$
so $(s - 1)N = s^n - 1 = 0$. The element $N$ is the *norm element*. It acts on every $G$-module. @fig:grco-cyclic shows both maps for $n = 6$.

::: figure fig:grco-cyclic {fig=a10-grco-cyclic width=0.95}
The two maps on $\mathbb{Z}[C_6]$, with the powers of $s$ on a hexagon. Left: $s - 1$ sends a corner to the next corner minus itself, so the images have the sum $0$. Right: $N$ sends each corner to the sum of all corners. What one map sends to $0$ is the image of the other one.
:::

::: theorem thm:grco-cyclic (Cohomology of a cyclic group)
Let $G = C_n = \langle s \rangle$. The complex
$$ \cdots \xrightarrow{\ N\ } \mathbb{Z}[G] \xrightarrow{\ s-1\ } \mathbb{Z}[G] \xrightarrow{\ N\ } \mathbb{Z}[G] \xrightarrow{\ s-1\ } \mathbb{Z}[G] \xrightarrow{\ \varepsilon\ } \mathbb{Z} \to 0 $$ {#eq:grco-periodic}
is exact. For each $G$-module $A$ let ${}_NA = \{a \in A : Na = 0\}$. For $i \geq 1$
$$ H^{2i-1}(G, A) \cong {}_NA/(s-1)A , \qquad H^{2i}(G, A) \cong A^G/NA , $$
$$ H_{2i-1}(G, A) \cong A^G/NA , \qquad H_{2i}(G, A) \cong {}_NA/(s-1)A . $$
:::

::: proof
Let $x = \sum x_i s^i \in \mathbb{Z}[G]$. Then $sx = x$ exactly when all $x_i$ are equal, that is, when $x = x_0N$. So the kernel of $s - 1$ is the image of $N$. Next, $Nx = \varepsilon(x)N$. So the kernel of $N$ is $I_G$, the kernel of $\varepsilon$. It is spanned by the elements $s^i - 1$, and each of these is a multiple of $s - 1$. So $I_G$ is the image of $s - 1$, and the complex is exact.

Apply $\operatorname{Hom}_G(-, A)$. Since $\operatorname{Hom}_G(\mathbb{Z}[G], A) = A$, we get the complex $A \xrightarrow{s-1} A \xrightarrow{N} A \xrightarrow{s-1} \cdots$ that begins in degree $0$. The kernel of $s - 1$ on $A$ is $A^G$. This gives the cohomology. For the homology apply $- \otimes_G A$. The complex is $\cdots \xrightarrow{N} A \xrightarrow{s^{-1}-1} A$, since $s$ acts on the right as $s^{-1}$. The element $s^{-1} - 1 = -s^{-1}(s - 1)$ has the same kernel and image as $s - 1$.
:::

::: lean thm:grco-cyclic
:::

For $n = 2$ and $A$ written with $s$, this is the complex @eq:drvf-c2-complex. So the group $T^1(A)$ of Chapter 4 is $H^1(C_2, A)$, and the group $T^2(A)$ of @sec:grco-opening is $H^2(C_2, A)$.

::: example ex:grco-cyclic (Three modules for a cyclic group)
1. *The trivial module $\mathbb{Z}$.* Here $s - 1 = 0$ and $N = n$. So $H^0 = \mathbb{Z}$, $H^{2i-1}(C_n, \mathbb{Z}) = 0$ and $H^{2i}(C_n, \mathbb{Z}) = \mathbb{Z}/n$. In homology $H_{2i-1} = \mathbb{Z}/n$ and $H_{2i} = 0$ for $i \geq 1$.
2. *The sign.* Let $C_2$ act on $\mathbb{Z}^-$ by $s = -1$. Then $s - 1 = -2$ and $N = 0$. So $H^0 = 0$, $H^{2i-1}(C_2, \mathbb{Z}^-) = \mathbb{Z}/2$ and $H^{2i}(C_2, \mathbb{Z}^-) = 0$.
3. *The trivial module $\mathbb{F}_p$, when $p$ divides $n$.* Both maps are $0$, so $H^i(C_n, \mathbb{F}_p) \cong \mathbb{F}_p$ for all $i \geq 0$.
:::

The cohomology of $C_n$ never ends. So $\mathbb{Z}$ has no projective resolution of finite length over $\mathbb{Z}[C_n]$ for $n \geq 2$. The next groups are the opposite.

## Free groups

::: theorem thm:grco-free (Cohomology of a free group) {lean="none: the proof is long and is left to a later pass"}
Let $F$ be a free group on a set $S$. Then $I_F$ is a free $F$-module with the basis of all $s - 1$ with $s \in S$. So
$$ 0 \to \bigoplus_{s \in S} \mathbb{Z}[F] \, e_s \xrightarrow{\ d\ } \mathbb{Z}[F] \xrightarrow{\ \varepsilon\ } \mathbb{Z} \to 0 , \qquad d(e_s) = s - 1 , $$ {#eq:grco-free}
is a free resolution, $H^n(F, A) = 0$ and $H_n(F, A) = 0$ for all $n \geq 2$ and all $A$, and $H^1(F, A)$ is the cokernel of $A \to \prod_{s \in S} A$, $a \mapsto (sa - a)_s$.
:::

::: proof
*A crossed homomorphism has free values on $S$.* Let $A$ be an $F$-module, and choose $a_s \in A$ for each $s \in S$. In the semidirect product $A \rtimes F$ the product is $(a, g)(b, h) = (a + gb, gh)$. A map $g \mapsto (f(g), g)$ is a homomorphism exactly when $f$ is crossed. By the universal property of $F$ (@thm:pres-universal) there is exactly one homomorphism $F \to A \rtimes F$ with $s \mapsto (a_s, s)$. Its second coordinate is a homomorphism that fixes $S$, so it is $g \mapsto g$. So there is exactly one crossed homomorphism $f$ with $f(s) = a_s$ for all $s \in S$.

*The basis.* By @lem:grco-crossed, for each $A$ and each choice of the $a_s$ there is exactly one homomorphism $\varphi\colon I_F \to A$ of $F$-modules with $\varphi(s - 1) = a_s$. Take $A = \bigoplus \mathbb{Z}[F]e_s$ and $a_s = e_s$. We get $\varphi$ with $\varphi(s - 1) = e_s$. The composites of $\varphi$ and $d$ fix all $e_s$ and all $s - 1$. So $\varphi d = 1$, and $d\varphi = 1$ by the uniqueness for $A = I_F$. So $d$ is an isomorphism onto $I_F$, and @eq:grco-free is exact. Now @eq:grco-resolution gives the groups.
:::

The resolution is a picture of the Cayley graph of $F$ (@fig:grco-tree). The elements of $F$ are the vertices, and they are the basis of $\mathbb{Z}[F]$. The element $ge_s$ is the edge from $g$ to $gs$, and $d(ge_s) = gs - g$ is its end minus its start. A closed path without repeated edges would give an element of the kernel of $d$. So the exact sequence says that the graph is a tree.

::: figure fig:grco-tree {fig=a10-grco-tree width=0.95}
The Cayley graph of the free group on $a$ and $b$, up to words of length $3$. The vertices are a basis of $\mathbb{Z}[F]$, and the edges are a basis of $\mathbb{Z}[F]e_a \oplus \mathbb{Z}[F]e_b$. The graph has no closed path, so $d$ is injective. The colored path gives $aba^{-1} - 1$ as a combination of edges.
:::

For $F = \mathbb{Z}$ with generator $s$ the theorem gives $H^0(\mathbb{Z}, A) = A^{\mathbb{Z}}$ and $H^1(\mathbb{Z}, A) = A/(s-1)A$. The kernel and the cokernel of one map $s - 1$ are the whole cohomology.

The colored path in @fig:grco-tree uses the crossed homomorphism $\varphi$. The element $aba^{-1} - 1$ is $(a - 1) + a(b - 1) - aba^{-1}(a - 1)$, one term for each letter. The coefficients of the $s - 1$ in such a sum are known as the Fox derivatives of the word.

::: check chk:grco-cyclic
1. Find $H_n(C_2, \mathbb{Z}^-)$ for all $n$.
2. Let $C_3$ act on $A = \mathbb{Z}[\zeta_3]$ by multiplication with $\zeta_3$. Find $H^n(C_3, A)$ for all $n$.
3. Use @thm:grco-free to show that a free group has no element of finite order except $1$.
:::
