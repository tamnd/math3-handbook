---
title: The representation ring
---

In this section and the next one $G$ is a finite group, and $\operatorname{Rep}_{\mathbb{C}}(G)$ is the category of its representations on complex vector spaces of finite dimension. By @thm:msk-maschke each representation is a direct sum of [[irreducible-representation|irreducible representations]]. So one question about the tensor product remains: how does the product of two irreducible representations split?

## A ring from the tensor product

Let $V_1, \dots, V_k$ be the irreducible representations up to isomorphism, with $V_1$ trivial, and let $\chi_1, \dots, \chi_k$ be their characters. There are as many of them as classes of $G$ (@thm:chor-basis). The product $V_i \otimes V_j$ has the character $\chi_i \chi_j$ (@prop:chor-constructions). By @cor:chor-multiplicity it contains $V_l$ with the multiplicity
$$ N_{ij}^l = \langle \chi_i \chi_j , \chi_l \rangle = \frac{1}{|G|} \sum_{g \in G} \chi_i(g) \chi_j(g) \overline{\chi_l(g)} . $$ {#eq:rphf-fusion}

::: definition def:rphf-representation-ring (Representation ring)
The **representation ring** $R(G)$ is the free abelian group on $V_1, \dots, V_k$ with the product $V_i V_j = \sum_l N_{ij}^l V_l$.
:::

A representation $W$ gives the element $[W] = \sum_l m_l V_l$ of $R(G)$, where $m_l$ is the multiplicity of $V_l$ in $W$. Then $[W \oplus W'] = [W] + [W']$ and $[W \otimes W'] = [W] [W']$, since $\otimes$ distributes over $\oplus$. So the ring is associative with the unit $V_1$, and it is commutative because of the flip. The equations for the products $V_i V_j$ are also called the *fusion rules*. The numbers $N_{ij}^l$ are not negative, but elements of $R(G)$ can have negative coefficients.

::: example ex:rphf-fusion-s3 (The group of three letters)
The group $S_3$ has the trivial representation $1$, the sign $s$ and the plane $V$. The characters on the classes of $1$, $(12)$ and $(123)$, with 1, 3 and 2 elements, are
$$ 1 = (1, 1, 1) , \qquad s = (1, -1, 1) , \qquad V = (2, 0, -1) . $$
So $s^2 = 1$ and $sV = V$. The character of $V^2$ is $(4, 0, 1)$, and this is the sum of the three rows. Hence
$$ s^2 = 1 , \qquad s V = V , \qquad V^2 = 1 + s + V . $$ {#eq:rphf-s3}
Now we can compute with the ring only. For instance $V^3 = V + sV + V^2 = 1 + s + 3V$. In general let $V^n = a + b s + c V$. Then $V^{n + 1} = c + c s + (a + b + c) V$. If $c_n$ is the multiplicity of $V$ in $V^n$, this gives $c_{n + 1} = c_n + 2 c_{n - 1}$ for $n \ge 2$. Hence the multiplicities for $n = 1, 2, \dots$ are
$$ 1, 1, 3, 5, 11, 21, \dots , \qquad c_n = \frac{2^n - (-1)^n}{3} . $$
:::

::: figure fig:rphf-fusion-s3 {fig=f14-rphf-fusion-s3 width=0.95}
Products with $V$ for the group $S_3$. Left: an edge from $X$ to $Y$ says that $Y$ occurs in $X \otimes V$. The loop says that $V \otimes V$ contains $V$. Right: the multiplicities in $V^n$, one column for each $n$. Each number is the number of walks with $n$ steps from $1$ to that point.
:::

The Go program in `examples/F14/fusion` finds the multiplicities from the character table. The three tables that we need have integer entries, so no complex conjugate is necessary.

```go file=examples/F14/fusion/fusion.go region=fusion
// Multiplicities returns the multiplicity of each irreducible
// representation in a representation with the character chi.
func (t Table) Multiplicities(chi []int) []int {
    m := make([]int, len(t.Chi))
    for k, irreducible := range t.Chi {
        sum := 0
        for c, size := range t.Size {
            sum += size * chi[c] * irreducible[c]
        }
        m[k] = sum / t.Order()
    }
    return m
}

// Power returns the multiplicities in the n-th tensor power of V_k.
func (t Table) Power(k, n int) []int {
    chi := make([]int, len(t.Size))
    for c := range chi {
        chi[c] = 1
        for range n {
            chi[c] *= t.Chi[k][c]
        }
    }
    return t.Multiplicities(chi)
}
```

## The ring and the character table

The numbers $2$, $0$ and $-1$ in the last formula for $V$ are its character values. For the powers they appear as $c_n = \frac{1}{6} (2 \cdot 2^n + 3 \cdot 0 + 2 \cdot (-1) (-1)^n)$. This is a general fact.

::: proposition prop:rphf-character-ring (Characters of the representation ring)
Let $G$ be a finite group.

1. The map $R(G) \to \mathbb{C}^G$ that sends $V_i$ to $\chi_i$ is an injective homomorphism of rings. It extends to an isomorphism from $\mathbb{C} \otimes_{\mathbb{Z}} R(G)$ to the algebra of [[class-function|class functions]] on $G$.
2. For each class $c$ the column $(\chi_1(c), \dots, \chi_k(c))$ of the character table is an eigenvector of the matrix $N_i = (N_{ij}^l)_{j, l}$, with the eigenvalue $\chi_i(c)$.
3. The ring $R(G)$ with its basis $V_1, \dots, V_k$ determines the character table, up to the order of the columns.
:::

::: proof
*Part 1.* The map respects products by @prop:chor-constructions. The irreducible characters are a basis of the class functions by @thm:chor-basis, and this gives both claims.

*Part 2.* The equation $\chi_i(c) \chi_j(c) = \sum_l N_{ij}^l \chi_l(c)$ is row $j$ of $N_i v = \chi_i(c) v$ for the column $v$.

*Part 3.* The columns are ring homomorphisms $R(G) \to \mathbb{C}$, evaluated on the basis. We show that there are no others. Each one extends to a homomorphism of algebras $\varphi$ from $\mathbb{C} \otimes R(G)$ to $\mathbb{C}$. By part 1 this algebra is the product of copies of $\mathbb{C}$, one for each class. Let $e_c$ be the function that is 1 on the class $c$ and 0 elsewhere. Then $\varphi(e_c) \varphi(e_d) = 0$ for $c \ne d$, and $\sum_c \varphi(e_c) = 1$. So $\varphi(e_c) = 1$ for exactly one $c$, and $\varphi$ is the evaluation at $c$.
:::

So the ring with its basis knows no more than the character table. For two groups with the same table, such as $D_4$ and $Q_8$, it is of no help. We need the category itself.

::: check chk:rphf-fusion
1. Why does $s V \cong V$ hold for the sign $s$ of $S_3$, without a computation of the character?
2. Find the eigenvectors of the matrix $N_V$ for $S_3$.
3. What is $R(G)$ for $G = \mathbb{Z}/2$?
:::
