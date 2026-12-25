---
title: Invariants and their derived functors
---

## The definition

Let $G$ be a group. A *$G$-module* is an abelian group $A$ on which $G$ acts by automorphisms. This is the same as a left module over the group ring $\mathbb{Z}[G]$, whose elements are the finite sums $\sum n_g g$. We write $\operatorname{Hom}_G$ and $\otimes_G$ for $\operatorname{Hom}_{\mathbb{Z}[G]}$ and $\otimes_{\mathbb{Z}[G]}$. The group $\mathbb{Z}$ with $gn = n$ is the *trivial module*. The homomorphism $\varepsilon\colon \mathbb{Z}[G] \to \mathbb{Z}$ with $\varepsilon(g) = 1$ is the augmentation. Its kernel $I_G$ is the augmentation ideal, and the elements $g - 1$ with $g \neq 1$ are a basis of $I_G$ as an abelian group.

A $G$-module $A$ has a largest submodule and a largest quotient on which every $g \in G$ acts as the identity. They are the *invariants* and the **coinvariants**
$$ A^G = \{ a \in A : ga = a \text{ for all } g \in G \} , \qquad A_G = A/I_GA . $$
A homomorphism $\mathbb{Z} \to A$ of $G$-modules is the choice of an invariant, so $A^G = \operatorname{Hom}_G(\mathbb{Z}, A)$. In the same way $A_G = \mathbb{Z} \otimes_G A$. So $A \mapsto A^G$ is left exact, and $A \mapsto A_G$ is right exact.

::: definition def:grco-cohomology (Group cohomology)
The **group cohomology** $H^n(G, A)$ is the value at $A$ of the right derived functor of degree $n$ of $A \mapsto A^G$, on the category of $G$-modules.
:::

::: lean def:grco-cohomology
:::

::: definition def:grco-homology (Group homology)
The **group homology** $H_n(G, A)$ is the value at $A$ of the left derived functor of degree $n$ of $A \mapsto A_G$.
:::

::: lean def:grco-homology
:::

So $H^0(G, A) = A^G$ and $H_0(G, A) = A_G$, and a short exact sequence of $G$-modules gives long exact sequences for both. By @def:exto-ext and @def:exto-tor,
$$ H^n(G, A) = \operatorname{Ext}^n_{\mathbb{Z}[G]}(\mathbb{Z}, A) , \qquad H_n(G, A) = \operatorname{Tor}_n^{\mathbb{Z}[G]}(\mathbb{Z}, A) . $$ {#eq:grco-ext}
This is more than a new name. Ext and Tor can be computed with a resolution of the first variable (@thm:exto-ext-balance, @thm:exto-tor-balance). Let $P \to \mathbb{Z}$ be one resolution by projective $G$-modules. Then for every $A$
$$ H^n(G, A) = H^n(\operatorname{Hom}_G(P, A)) , \qquad H_n(G, A) = H_n(P \otimes_G A) , $$ {#eq:grco-resolution}
where $P$ becomes a complex of right modules by $pg = g^{-1}p$. The differential of $\operatorname{Hom}_G(P, A)$ is $f \mapsto fd$. The Hom complex of Chapter 1 has the sign $(-1)^{n+1}$ in degree $n$, but the kernels and the images are the same. Only the connecting maps change. In this chapter $\delta$ is the connecting map of the complexes with the differential $f \mapsto fd$. Multiplication by $(-1)^{n(n+1)/2}$ in degree $n$ is the isomorphism to the derived functors that respects $\delta$ (@eq:exto-epsilon).

## The bar resolution

One resolution exists for all groups. Let $F_n$ be the free abelian group on $G^{n+1}$, on which $G$ acts by $g(g_0, \dots, g_n) = (gg_0, \dots, gg_n)$. Put
$$ d(g_0, \dots, g_n) = \sum_{i=0}^{n} (-1)^i (g_0, \dots, \widehat{g_i}, \dots, g_n) , $$ {#eq:grco-bar-homogeneous}
where the hat means that the entry is left out. Let $\varepsilon\colon F_0 = \mathbb{Z}[G] \to \mathbb{Z}$ be the augmentation. We also write
$$ [g_1 | g_2 | \cdots | g_n] = (1, \ g_1, \ g_1g_2, \ \dots, \ g_1g_2 \cdots g_n) \in F_n . $$
This is the path from $1$ that follows the arrows $g_1, g_2, \dots, g_n$, as in @fig:grco-bar.

::: figure fig:grco-bar {fig=a10-grco-bar width=0.95}
The element $[g|h|k]$ is a path of three arrows with the corners $1$, $g$, $gh$, $ghk$. The differential leaves out one corner at a time. The first face starts at $g$, so it is $g$ times a path from $1$. The two middle faces join two arrows, and the last face drops an arrow.
:::

::: theorem thm:grco-bar (Bar resolution)
The complex $\cdots \to F_2 \to F_1 \to F_0 \to \mathbb{Z} \to 0$ is exact, and $F_n$ is a free $G$-module with the basis of all $[g_1 | \cdots | g_n]$. In this basis
$$ d[g_1 | \cdots | g_n] = g_1[g_2 | \cdots | g_n] + \sum_{i=1}^{n-1} (-1)^i [g_1 | \cdots | g_ig_{i+1} | \cdots | g_n] + (-1)^n [g_1 | \cdots | g_{n-1}] . $$ {#eq:grco-bar}
:::

::: proof
In $dd(g_0, \dots, g_n)$ the tuple without the entries $i < j$ appears twice. If $g_i$ goes first, its sign is $(-1)^i(-1)^{j-1}$. If $g_j$ goes first, it is $(-1)^j(-1)^i$. So $dd = 0$. Also $\varepsilon d(g_0, g_1) = 1 - 1 = 0$.

Define homomorphisms of abelian groups by $h(1) = (1)$ on $\mathbb{Z}$ and $h(g_0, \dots, g_n) = (1, g_0, \dots, g_n)$ on $F_n$. In $dh(g_0, \dots, g_n)$ the term $i = 0$ is $(g_0, \dots, g_n)$, and the others are $-hd(g_0, \dots, g_n)$, where $\varepsilon$ takes the place of $d$ for $n = 0$. So $dh + hd = 1$, and the complex is contractible as a complex of abelian groups. So it is exact.

The group $G$ permutes the basis $G^{n+1}$ of $F_n$, and each orbit has exactly one tuple with first entry $1$. Each such tuple is $[g_1 | \cdots | g_n]$ for exactly one $(g_1, \dots, g_n)$. So these elements are a basis over $\mathbb{Z}[G]$. If we leave out the entry $1$ of $[g_1 | \cdots | g_n]$, we get $(g_1, g_1g_2, \dots) = g_1(1, g_2, g_2g_3, \dots)$. If we leave out the entry $g_1 \cdots g_i$ with $0 < i < n$, the step from its left to its right neighbor is $g_ig_{i+1}$. The last entry takes $g_n$ with it.
:::

::: lean thm:grco-bar
:::

This is the **bar resolution**, from the bars in the notation. A homomorphism $F_n \to A$ of $G$-modules is given by its values on the basis. So $\operatorname{Hom}_G(F_n, A)$ is the group $C^n(G, A)$ of all functions $f\colon G^n \to A$, the *cochains*, and $H^n(G, A)$ is the cohomology of the complex with
$$ (df)(g_1, \dots, g_{n+1}) = g_1f(g_2, \dots, g_{n+1}) + \sum_{i=1}^{n} (-1)^i f(\dots, g_ig_{i+1}, \dots) + (-1)^{n+1} f(g_1, \dots, g_n) . $$ {#eq:grco-cochain}
A cochain is *normalized* when it is $0$ as soon as one argument is $1$. The normalized cochains form a subcomplex, and it has the same cohomology (@exr:grco-normalized).

::: algorithm alg:grco-cochains (Cohomology of a small group)
Input: the multiplication table of a finite group $G$, matrices for its action on $A = \mathbb{Z}^r$ or $A = \mathbb{F}_p^r$, and a degree $n$. Output: $H^i(G, A)$ for $i \leq n$.

1. List the tuples of $i$ elements of $G$ different from $1$, for $i \leq n + 1$. They index the normalized cochains of degree $i$.
2. Write down the matrix of $d$ in each degree by @eq:grco-cochain. Leave out each term with an argument $1$.
3. Take the cohomology of the complex, over $\mathbb{Z}$ by the Smith normal form as in @alg:chcx-cohomology, and over $\mathbb{F}_p$ by the ranks.
:::

Step 2 is this part of the program, for one tuple `x` with $n + 1$ entries. The function `add` adds a multiple of a block to the row of `x`, in the columns of a shorter tuple, and it does nothing if an entry is $1$. The table `g` has the products, and `m.Act` has the matrices of the action.

```go file=examples/A10/grco/grco.go region=differential
add(row, x[1:], 1, m.Act[x[0]])
sign := int64(1)
for i := range n {
    sign = -sign
    y := append([]int(nil), x[:i]...)
    y = append(y, g[x[i]][x[i+1]])
    add(row, append(y, x[i+2:]...), sign, id)
}
add(row, x[:n], -sign, id)
```

The matrices have $(\lvert G \rvert - 1)^i r$ rows, so this is a tool for small groups and small degrees. The next section has better resolutions.

## Low degrees

The first three differentials are
$$ (da)(g) = ga - a , \qquad (df)(g, h) = gf(h) - f(gh) + f(g) , $$
$$ (df)(g, h, k) = gf(h, k) - f(gh, k) + f(g, hk) - f(g, h) . $$ {#eq:grco-low}
A cocycle of degree $1$ is a function $f\colon G \to A$ with
$$ f(gh) = f(g) + gf(h) . $$ {#eq:grco-crossed}
It is called a **crossed homomorphism**. The coboundaries $g \mapsto ga - a$ are the *principal* crossed homomorphisms. If the action of $G$ on $A$ is trivial, then a crossed homomorphism is a homomorphism, the principal ones are $0$, and $H^1(G, A) = \operatorname{Hom}(G, A)$.

::: lemma lem:grco-crossed (Crossed homomorphisms and the augmentation ideal) {lean="none: the proof is long and is left to a later pass"}
The formula $f(g) = \varphi(g - 1)$ gives a bijection between the homomorphisms $\varphi\colon I_G \to A$ of $G$-modules and the crossed homomorphisms $f\colon G \to A$.
:::

::: proof
The elements $g - 1$ with $g \neq 1$ are a basis of the abelian group $I_G$, and a crossed homomorphism has $f(1) = f(1) + f(1)$, so $f(1) = 0$. So the functions $f$ with $f(1) = 0$ correspond to the additive maps $\varphi$. We have $h(g - 1) = (hg - 1) - (h - 1)$. So $\varphi(h(g-1)) = h\varphi(g-1)$ says that $f(hg) - f(h) = hf(g)$.
:::

The first homology group is known from A3. Let $[G, G]$ be the commutator subgroup, and let $G^{\mathrm{ab}} = G/[G, G]$ be the largest abelian quotient.

::: proposition prop:grco-h1-homology (The first homology group)
$H_1(G, \mathbb{Z}) \cong I_G/I_G^2 \cong G^{\mathrm{ab}}$, where $g - 1$ corresponds to the class of $g$.
:::

::: proof
The sequence $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ gives the exact sequence
$$ H_1(G, \mathbb{Z}[G]) \to H_1(G, \mathbb{Z}) \to (I_G)_G \to \mathbb{Z}[G]_G \to \mathbb{Z} \to 0 . $$
The first group is $0$, since $\mathbb{Z}[G]$ is projective. The module $\mathbb{Z}[G]_G = \mathbb{Z}[G]/I_G$ is $\mathbb{Z}$, so the last map is an isomorphism. So $H_1(G, \mathbb{Z}) \cong (I_G)_G = I_G/I_G^2$.

In $I_G/I_G^2$ we have $gh - 1 = (g-1)(h-1) + (g-1) + (h-1) \equiv (g - 1) + (h - 1)$. So $g \mapsto g - 1$ is a homomorphism from $G$ to an abelian group, and it factors through $G^{\mathrm{ab}}$. Conversely, let $\psi\colon I_G \to G^{\mathrm{ab}}$ be the additive map that sends $g - 1$ to the class of $g$. The group $I_G^2$ is generated by the products $(g-1)(h-1) = (gh - 1) - (g-1) - (h-1)$, and $\psi$ sends them to $0$. The two maps are inverse to each other.
:::

::: lean prop:grco-h1-homology
:::

::: check chk:grco-definition
1. Let $G$ be finite. Find $\mathbb{Z}[G]^G$ and $\mathbb{Z}[G]_G$. What changes when $G$ is infinite?
2. Let $f$ be a crossed homomorphism. Express $f(g^{-1})$ and $f(g^2)$ by $f(g)$.
3. Which cochain of degree $2$ is $d$ of the constant cochain $c$ of degree $1$?
:::
