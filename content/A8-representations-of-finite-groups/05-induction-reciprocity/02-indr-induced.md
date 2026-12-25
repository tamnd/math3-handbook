---
title: Induced representations
---

Let $\sigma: H \to \mathrm{GL}(W)$ be a representation of $H$. A6, @def:hadj-induced-module, built the induced module $\operatorname{Ind}_H^G W = \mathbb{C}[G] \otimes_{\mathbb{C}[H]} W$. This section writes its matrices, and then finds its character with no matrices at all.

## Block matrices

Choose representatives $g_1, \dots, g_t$ of the left cosets of $H$, so that $G = g_1H \cup \dots \cup g_tH$ and $t = [G : H]$. A6 showed that
$$ \operatorname{Ind}_H^G W = \bigoplus_{i=1}^t g_i \otimes W, \qquad \dim \operatorname{Ind}_H^G W = [G : H]\dim W. $$
For $g \in G$ and each $i$, write $gg_i = g_jh$ with $h \in H$. Then $g(g_i \otimes w) = g_j \otimes \sigma(h)w$. So $g$ sends the copy $g_i \otimes W$ to the copy $g_j \otimes W$, and it acts there by $\sigma(h)$.

Choose a basis of $W$, and use the copies of it in the $t$ summands. The matrix $\rho(g)$ of $g$ on $\operatorname{Ind}W$ is then a $t \times t$ array of blocks, each block of the size $\dim W$. Let $\sigma^{\circ}$ be the function on $G$ that is $\sigma$ on $H$ and the zero matrix outside $H$. The element $g_j^{-1}gg_i$ lies in $H$ exactly when $gg_iH = g_jH$. So the block in row $j$ and column $i$ is
$$ \rho(g)_{ji} = \sigma^{\circ}(g_j^{-1}gg_i). $$
Each column of blocks has exactly one block that is not zero, and so does each row. If $\dim W = 1$, then $\rho(g)$ is a permutation matrix with its entries $1$ replaced by values of $\sigma$.

## From $C_3$ to $S_3$

Let $H = C_3 = \langle r \rangle$ in $S_3$, with $r = (1\ 2\ 3)$, and let $W$ be the line with $\sigma(r) = \omega$, the character $\lambda$ of Section 5.1. Take $g_1 = 1$ and $g_2 = s = (1\ 2)$. Since $s^{-1}rs = r^2$, the element $r$ sends $g_1$ to $g_1 \cdot r$ and $s$ to $s \cdot r^2$. The element $s$ exchanges the two cosets. So
$$ \rho(r) = \begin{pmatrix} \omega & 0 \\ 0 & \omega^2 \end{pmatrix}, \qquad \rho(s) = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}. $$
@fig:indr-blocks shows the six matrices. Their traces are $2$ at $1$, $-1$ at $r$ and $r^2$, and $0$ at the three reflections. This is the character $\chi = 2, 0, -1$ of the plane. So the induced representation $\operatorname{Ind}_{C_3}^{S_3}\lambda$ is the plane of the triangle, and it is irreducible.

::: figure fig:indr-blocks {fig=a8-indr-blocks width=0.95}
The six matrices of $\operatorname{Ind}_{C_3}^{S_3}\lambda$, with $\lambda(r) = \omega$, in the basis $1 \otimes 1$, $s \otimes 1$. The rotations give diagonal matrices and the reflections give matrices with a zero diagonal. The tinted entries are the diagonal blocks that are not zero, and the number below each matrix is its trace.
:::

## The character of an induced representation

In the trace of $\rho(g)$, only the diagonal blocks count. The block in row $i$ and column $i$ is $\sigma^{\circ}(g_i^{-1}gg_i)$. Let $\psi$ be the character of $W$, and let $\psi^{\circ}$ be $\psi$ on $H$ and $0$ outside $H$. Then
$$ \chi_{\operatorname{Ind}W}(g) = \sum_{i=1}^t \psi^{\circ}(g_i^{-1}gg_i). $$
If we replace $g_i$ by $g_ih$ with $h \in H$, the term does not change, since $\psi^{\circ}(h^{-1}yh) = \psi^{\circ}(y)$ for all $y \in G$. So we can sum over all of $G$ and divide by $|H|$. The result makes sense for each class function on $H$.

::: definition def:indr-induced-character (Induced class function)
Let $\psi$ be a class function on $H$, and let $\psi^{\circ}$ be the function on $G$ equal to $\psi$ on $H$ and to $0$ outside $H$. The induced class function is
$$ \operatorname{Ind}_H^G \psi(g) = \frac{1}{|H|}\sum_{x \in G}\psi^{\circ}(x^{-1}gx). $$
If $\psi$ is a character of $H$, then $\operatorname{Ind}_H^G\psi$ is called the **induced character**.
:::

::: lean def:indr-induced-character
:::

::: theorem thm:indr-induced-character (The character of an induced representation) {lean="none: Mathlib has induced representations but not the formula for their characters, and the proof is left to a later pass"}
Let $W$ be a representation of $H$ with the character $\psi$.

1. The representation $\operatorname{Ind}_H^G W$ has the character $\operatorname{Ind}_H^G \psi$.
2. For each class function $\psi$ on $H$, $\operatorname{Ind}_H^G \psi$ is a class function on $G$, and $\operatorname{Ind}_H^G$ is linear.
3. Let $C$ be the class of $g$ in $G$. Then
$$ \operatorname{Ind}_H^G \psi(g) = \frac{|G|}{|H|\,|C|}\sum_{h \in C \cap H}\psi(h). $$
In particular, $\operatorname{Ind}\psi(1) = [G : H]\psi(1)$, and $\operatorname{Ind}\psi(g) = 0$ when no conjugate of $g$ lies in $H$.
:::

::: proof
Part 1 is the computation above. For part 2, let $y \in G$. The substitution $x \mapsto yx$ is a bijection of $G$, so
$$ \operatorname{Ind}\psi(ygy^{-1}) = \frac{1}{|H|}\sum_{x \in G}\psi^{\circ}(x^{-1}ygy^{-1}x) = \frac{1}{|H|}\sum_{x \in G}\psi^{\circ}((y^{-1}x)^{-1}g(y^{-1}x)) = \operatorname{Ind}\psi(g). $$
Linearity follows from the formula, since $\psi \mapsto \psi^{\circ}$ is linear.

For part 3, $G$ acts on $C$ by conjugation, and the stabilizer of $g$ is its centralizer $C_G(g)$. By the orbit-stabilizer theorem (A3, @thm:act-orbit-stabilizer), $|C_G(g)| = |G|/|C|$. The map $x \mapsto x^{-1}gx$ sends $G$ onto $C$, and it takes each value $|C_G(g)|$ times. So
$$ \sum_{x \in G}\psi^{\circ}(x^{-1}gx) = \frac{|G|}{|C|}\sum_{c \in C}\psi^{\circ}(c) = \frac{|G|}{|C|}\sum_{h \in C \cap H}\psi(h). $$
Divide by $|H|$. At $g = 1$, $C = \{1\}$ and the formula gives $|G|\psi(1)/|H|$.
:::

The class formula gives the example again with no matrices. At $r$, the class is $C = \{r, r^2\}$, and $C \cap H = C$. So $\operatorname{Ind}\lambda(r) = \frac{6}{3 \cdot 2}(\omega + \omega^2) = -1$. No reflection lies in $H$, so $\operatorname{Ind}\lambda$ is $0$ at the reflections.

For a second example, let $H = C_2 = \{1, s\}$ and let $\varepsilon$ be its nontrivial character. The class of $s$ has three elements, and only $s$ lies in $H$. So
$$ \operatorname{Ind}_{C_2}^{S_3}\varepsilon = 3, \ \tfrac{6}{2 \cdot 3}(-1), \ 0 = 3, -1, 0 = \operatorname{sgn} + \chi. $$
The induced character is reducible here. Section 5.3 shows how to predict this.

## Computing an induced character

The class formula needs one pass over the elements of $G$, to find those in $H$. The package `examples/A8/induce` uses it, with the classes and the exact values of the package `examples/A8/characters` of Chapter 3.

::: algorithm alg:indr-induce (Induced character)
Input: the classes of $G$ with their sizes, a subgroup $H$ with its classes, and a class function $\psi$ on $H$. Output: $\operatorname{Ind}_H^G\psi$ on the classes of $G$.

1. Start with the value $0$ at each class of $G$.
2. For each $x \in G$ that lies in $H$, add $\psi(x)$ to the value at the class of $x$ in $G$.
3. Multiply the value at each class $C$ by $|G|/(|H|\,|C|)$, and return the values.
:::

```go file=examples/A8/induce/induce.go region=induce
ind := make([]characters.Cyc, len(cl.Rep))
for c := range ind {
    ind[c] = characters.Int(psi[0].M, 0)
}
for x, j := range in {
    if j >= 0 {
        ind[cl.Of[x]] = ind[cl.Of[x]].Add(psi[clH.Of[j]])
    }
}
g, h := len(cl.G.Elems), len(clH.G.Elems)
for c := range ind {
    ind[c] = ind[c].Scale(big.NewRat(int64(g), int64(h*cl.Size[c])))
}
return ind
```

Here `in[x]` is the index in $H$ of $x \in G$, or $-1$ when $x \notin H$. The cost is one pass over $G$. The tests compute the characters induced from $C_3$ to $S_3$ and those of Section 5.5.

## Induction in steps

::: proposition prop:indr-transitivity (Induction in steps) {lean="none: Mathlib has induced representations but not the formula for their characters, and the proof is left to a later pass"}
Let $K \le H \le G$, and let $\varphi$ be a class function on $K$. Then $\operatorname{Ind}_H^G\operatorname{Ind}_K^H\varphi = \operatorname{Ind}_K^G\varphi$.
:::

::: proof
Let $\varphi' = \operatorname{Ind}_K^H\varphi$. For $y \in G$,
$$ (\varphi')^{\circ}(y) = \frac{1}{|K|}\sum_{z \in H}\varphi^{\circ}(z^{-1}yz). $$
For $y \in H$ this is the definition. For $y \notin H$ both sides are $0$, since then $z^{-1}yz \notin H$, and so $z^{-1}yz \notin K$. Hence
$$ \operatorname{Ind}_H^G\varphi'(g) = \frac{1}{|H|\,|K|}\sum_{z \in H}\sum_{x \in G}\varphi^{\circ}((xz)^{-1}g(xz)). $$
For each fixed $z$, $x \mapsto xz$ is a bijection of $G$. So the inner sum is $\sum_{y \in G}\varphi^{\circ}(y^{-1}gy)$ for each of the $|H|$ values of $z$, and the result is $\frac{1}{|K|}\sum_y \varphi^{\circ}(y^{-1}gy) = \operatorname{Ind}_K^G\varphi(g)$.
:::

The modules agree too: $\mathbb{C}[G] \otimes_{\mathbb{C}[H]}(\mathbb{C}[H] \otimes_{\mathbb{C}[K]} W) \cong \mathbb{C}[G] \otimes_{\mathbb{C}[K]} W$ (@exr:indr-transitivity-modules). For characters of representations, this also follows from the proposition and @cor:chor-determines.

## The trivial character

::: proposition prop:indr-induced-perm (Inducing the trivial character) {lean="none: Mathlib has induced representations but not the formula for their characters, and the proof is left to a later pass"}
The representation $\operatorname{Ind}_H^G 1$ is the permutation representation of $G$ on the set $G/H$ of the left cosets. Its character takes at $g$ the value $|\{xH : gxH = xH\}|$, the number of cosets that $g$ fixes.
:::

::: proof
For $W = \mathbb{C}$ with the trivial action, $\sigma^{\circ}(g_j^{-1}gg_i)$ is $1$ when $gg_iH = g_jH$ and $0$ otherwise. So $\rho(g)$ is the matrix of the permutation $g_iH \mapsto gg_iH$ of the cosets. Its trace is the number of fixed cosets.
:::

This is the example of the opening. The cosets of $\{1, (1\ 2)\}$ are the vertices of the triangle, and $\operatorname{Ind}_{C_2}^{S_3}1$ is the character $3, 1, 0$ of $S_3$ on $\{1, 2, 3\}$. With $H = \{1\}$, the cosets are the elements of $G$, and $\operatorname{Ind}_1^G 1$ is the regular representation (@exr:indr-regular).

::: check chk:indr-induced
1. Let $V_4 = \{1, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ in $S_4$. Use the class formula to compute $\operatorname{Ind}_{V_4}^{S_4}1$ on the five classes of $S_4$.
2. Let $H$ be normal in $G$. Show that $\operatorname{Ind}_H^G\psi$ is $0$ outside $H$ for each class function $\psi$ on $H$.
3. Can an irreducible character of degree $5$ be induced from a subgroup of index $2$?
:::
