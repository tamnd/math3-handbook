---
title: The characters of GL2 over a finite field
---

A4, Section 10.8, counted the conjugacy classes of $\mathrm{GL}_2$ over a finite field. This section finds all the irreducible characters and their degrees. Induction from the triangular matrices gives most of them, Mackey's formula decides which are irreducible, and a count with the affine group finds the rest.

Throughout, $F$ is a finite field with $q$ elements, and $G = \mathrm{GL}_2(F)$, of order $(q^2 - 1)(q^2 - q) = q(q - 1)^2(q + 1)$.

## The classes

By A4, @prop:canf-classes-gl2, $G$ has $q^2 - 1$ classes in four families. @fig:mck-gl2-classes draws them for $q = 5$.

| Family | Representative | Classes | Elements in a class | Lines fixed |
| --- | --- | --- | --- | --- |
| scalar | $aI$ | $q - 1$ | $1$ | $q + 1$ |
| one block | $J(a) = \begin{pmatrix} a & 1 \\ 0 & a \end{pmatrix}$ | $q - 1$ | $q^2 - 1$ | $1$ |
| split | $\operatorname{diag}(a, b)$, $a \ne b$ | $(q - 1)(q - 2)/2$ | $q(q + 1)$ | $2$ |
| elliptic | no eigenvalue in $F$ | $q(q - 1)/2$ | $q(q - 1)$ | $0$ |

The last column counts the lines through $0$ in $F^2$ that the matrix maps to themselves, its eigenlines. An elliptic matrix $g$ has an irreducible characteristic polynomial $f$ of degree $2$. The ring $F[g]$ is isomorphic to $F[x]/(f)$, which is a field with $q^2$ elements by A4, @prop:rquo-irreducible-maximal and @thm:rquo-adjoin-root. The proof in A4 shows that the centralizer of $g$ is $F[g]^{\times}$, of order $q^2 - 1$. So an elliptic element is a nonzero element of a field $E$ with $q^2$ elements, acting on $E \cong F^2$ by multiplication.

::: figure fig:mck-gl2-classes {fig=a8-mck-gl2-classes width=0.95}
The $480$ elements of $\mathrm{GL}_2$ over the field with $5$ elements, in four bands, one for each family. The width of a band is its number of elements: $4 \cdot 1 = 4$ scalar, $4 \cdot 24 = 96$ in one block, $6 \cdot 30 = 180$ split and $10 \cdot 20 = 200$ elliptic. The ticks inside a band separate its classes.
:::

## Triangular matrices and lines

Let $B$ be the subgroup of the upper triangular matrices in $G$, of order $q(q - 1)^2$. Let $T$ be the diagonal matrices, and $U$ the matrices $\begin{pmatrix} 1 & b \\ 0 & 1 \end{pmatrix}$. The map $B \to T$ that keeps the diagonal is a homomorphism with the kernel $U$, so $U$ is normal in $B$ and $B/U \cong T$.

The group $G$ acts on the $q + 1$ lines through $0$ in $F^2$, and it is transitive on them. The stabilizer of the line $L_0 = \langle e_1 \rangle$ is $B$. So the left cosets $xB$ match the lines $xL_0$, and $\operatorname{Ind}_B^G 1$ is the permutation character $\pi$ on the lines (@prop:indr-induced-perm). Let $w = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.

::: proposition prop:mck-bruhat (Two double cosets) {lean="none: the statement is a computation in GL2 over a finite field, which is long and left to a later pass"}
$G = B \sqcup BwB$, and $B \cap wBw^{-1} = T$.
:::

::: proof
By Section 6.1, the double cosets $B \backslash G/B$ match the orbits of $B$ on the lines. The group $B$ fixes $L_0$. The other lines are $\langle (x, 1) \rangle$ for $x \in F$, and $\begin{pmatrix} 1 & b \\ 0 & 1 \end{pmatrix}$ maps $\langle (x, 1) \rangle$ to $\langle (x + b, 1) \rangle$. So $B$ is transitive on these $q$ lines, and there are two orbits. The matrix $w$ maps $L_0$ to $\langle e_2 \rangle \ne L_0$, so $B$ and $BwB$ are the two double cosets. Finally, $wBw^{-1}$ is the group of the lower triangular matrices, and it meets $B$ in $T$.
:::

@prop:mck-double-coset-size checks the sizes: $|BwB| = |B|^2/|T| = q^2(q - 1)^2$, and $|B| + |BwB| = q(q - 1)^2(q + 1) = |G|$. @fig:mck-lines shows the two orbits for $q = 5$.

::: figure fig:mck-lines {fig=a8-mck-lines width=0.8}
The $6$ lines through $0$ in the plane over $\mathbb{Z}/5$, drawn as points on a circle: the line $L_0 = \langle (1, 0) \rangle$ on top, and the lines $\langle (x, 1) \rangle$ for $x = 0, \dots, 4$. The group $B$ fixes $L_0$. The matrix with $b = 1$ in $U$ moves the other five lines in a cycle, as the arrows show. So $B$ has two orbits, and $G = B \sqcup BwB$.
:::

## The Steinberg character

The action on the lines is doubly transitive, since $G$ maps each pair of independent vectors to each other pair. By @thm:indr-doubly-transitive, $\pi - 1$ is irreducible, as Chapter 5 found.

::: definition def:mck-steinberg (Steinberg character)
The **Steinberg representation** of $G$ is the irreducible representation with the character $\mathrm{St} = \pi - 1$, where $\pi = \operatorname{Ind}_B^G 1$ is the permutation character on the $q + 1$ lines.
:::

::: lean def:mck-steinberg
:::

::: proposition prop:mck-steinberg (Values of the Steinberg character) {lean="none: the statement is a computation in GL2 over a finite field, which is long and left to a later pass"}
The character $\mathrm{St}$ is irreducible of degree $q$. Its values at the scalar, one block, split and elliptic classes are $q$, $0$, $1$ and $-1$.
:::

::: proof
It is irreducible by the remark above. The value $\pi(g)$ is the number of lines fixed by $g$, from the last column of the table. Subtract $1$.
:::

## The principal series

Let $\alpha$ and $\beta$ be linear characters of $F^{\times}$. Then
$$ (\alpha \otimes \beta)\begin{pmatrix} a & b \\ 0 & d \end{pmatrix} = \alpha(a)\beta(d) $$
is a linear character of $B$, since the diagonal of a product of triangular matrices is the product of the diagonals. It is $1$ on $U$.

::: definition def:mck-principal-series (Principal series)
The **principal series representation** $W(\alpha, \beta)$ is $\operatorname{Ind}_B^G(\alpha \otimes \beta)$, of degree $[G : B] = q + 1$. We write $W(\alpha, \beta)$ also for its character.
:::

::: lean def:mck-principal-series
:::

::: theorem thm:mck-principal-series (The principal series) {lean="none: the statement is a computation in GL2 over a finite field, which is long and left to a later pass"}
Let $\alpha, \beta, \alpha', \beta'$ be linear characters of $F^{\times}$.

1. $\langle W(\alpha, \beta), W(\alpha', \beta') \rangle = [\alpha = \alpha', \beta = \beta'] + [\alpha = \beta', \beta = \alpha']$, where $[\,\cdot\,]$ is $1$ when the condition holds and $0$ otherwise.
2. If $\alpha \ne \beta$, then $W(\alpha, \beta)$ is irreducible, and $W(\alpha, \beta) = W(\beta, \alpha)$. Different sets $\{\alpha, \beta\}$ give different characters.
3. $W(\alpha, \alpha) = \alpha(\det) + \alpha(\det)\,\mathrm{St}$, and both terms are irreducible.
4. At $g \in G$, $W(\alpha, \beta)(g) = \sum_L \alpha(\lambda_L)\beta(\det g/\lambda_L)$, over the lines $L$ fixed by $g$, where $\lambda_L$ is the eigenvalue of $g$ on $L$.
:::

::: proof
For part 1, use @cor:mck-intertwining with $H = K = B$ and the representatives $1, w$. The term for $1$ is $\langle \alpha \otimes \beta, \alpha' \otimes \beta' \rangle_B$. Distinct linear characters are orthogonal, and $\alpha \otimes \beta = \alpha' \otimes \beta'$ exactly when $\alpha = \alpha'$ and $\beta = \beta'$, by the values at $\operatorname{diag}(a, 1)$ and $\operatorname{diag}(1, d)$. For $w$, the group $K_w$ is $T$, and $w^{-1}\operatorname{diag}(a, d)w = \operatorname{diag}(d, a)$. So ${}^w(\alpha \otimes \beta)$ is $\beta \otimes \alpha$ on $T$, and the term for $w$ is $\langle \beta \otimes \alpha, \alpha' \otimes \beta' \rangle_T$, which is $1$ exactly when $\beta = \alpha'$ and $\alpha = \beta'$.

Part 2 follows from part 1 with @thm:chor-irreducibility. Two irreducible characters with inner product $1$ are equal.

For part 3, $\det$ restricts to $B$ as $ad$, so $\alpha \otimes \alpha = \operatorname{Res}_B(\alpha \circ \det)$. By @prop:indr-push-pull, $W(\alpha, \alpha) = \alpha(\det) \cdot \operatorname{Ind}_B^G 1 = \alpha(\det)(1 + \mathrm{St})$. Multiplying by $\alpha(\det)$, of absolute value $1$, keeps the norm, so $\alpha(\det)\mathrm{St}$ is irreducible.

For part 4, the coset $xB$ matches the line $L = xL_0$, and $x^{-1}gx \in B$ exactly when $g$ fixes $L$. The matrix $x^{-1}gx$ is then triangular with the diagonal $\lambda_L$ and $\det g/\lambda_L$. Apply $(\ast)$ of Section 6.2.
:::

The list so far has $q - 1$ characters $\alpha(\det)$ of degree $1$, $q - 1$ characters $\alpha(\det)\mathrm{St}$ of degree $q$, and $(q - 1)(q - 2)/2$ characters $W(\alpha, \beta)$ of degree $q + 1$. They are distinct. The map $\det$ is onto $F^{\times}$, so the $\alpha(\det)$ differ, and by part 1 the characters $W$ for different sets $\{\alpha, \beta\}$ have no common constituent. In all there are $(q - 1)(q + 2)/2$ characters. There are $q^2 - 1$ classes, so $q(q - 1)/2$ irreducible characters are still missing.

## Cuspidal characters

::: definition def:mck-cuspidal (Cuspidal representation)
An irreducible representation $V$ of $G$ is a **cuspidal representation** when no nonzero vector of $V$ is fixed by $U$.
:::

::: lean def:mck-cuspidal
:::

::: theorem thm:mck-gl2-degrees (The irreducible characters of GL2) {lean="none: the statement is a computation in GL2 over a finite field, which is long and left to a later pass"}
The group $G$ has the following $q^2 - 1$ irreducible characters:

1. the $q - 1$ characters $\alpha(\det)$, of degree $1$;
2. the $q - 1$ characters $\alpha(\det)\mathrm{St}$, of degree $q$;
3. the $(q - 1)(q - 2)/2$ characters $W(\alpha, \beta)$ with $\alpha \ne \beta$, of degree $q + 1$;
4. $q(q - 1)/2$ cuspidal characters, each of degree $q - 1$.
:::

::: proof
First, an irreducible $V$ is cuspidal exactly when its character is not on the list 1 to 3. The space $V^U$ of the vectors fixed by $U$ is mapped to itself by $B$, since $U$ is normal in $B$. If $V^U \ne 0$, then $B$ acts on it through the abelian group $B/U \cong T$, so some line in $V^U$ is stable under $B$. The group $B$ acts on it by a character $\alpha \otimes \beta$, so by reciprocity $V$ is a constituent of $W(\alpha, \beta)$, and it is on the list. Conversely, if $V$ is a constituent of $W(\alpha, \beta)$, then $\operatorname{Res}_B V$ contains $\alpha \otimes \beta$ by reciprocity, which is $1$ on $U$. So $V^U \ne 0$.

So the $q(q - 1)/2$ missing characters are the cuspidal ones. Let $P$ be the group of the matrices $\begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix}$. It maps the set of the vectors $(x, 1)$ to itself by $x \mapsto ax + b$, so $P \cong \operatorname{Aff}(F)$, with $U$ as the translations. Let $\chi$ be cuspidal. By @prop:mck-affine-group, the irreducible characters of $P$ are $q - 1$ linear characters that are $1$ on $U$ and $\psi_{q-1}$. If one of these $q - 1$ linear characters were a constituent of $\operatorname{Res}_P\chi$, it would give a nonzero vector fixed by $U$. So $\operatorname{Res}_P\chi = m\,\psi_{q-1}$ with $m \ge 1$, and $\chi(1) \ge q - 1$.

Now count. By @cor:chor-sum-squares, the cuspidal degrees satisfy
$$ \sum_{\chi \text{ cuspidal}}\chi(1)^2 = |G| - (q - 1)(1 + q^2) - \frac{(q - 1)(q - 2)}{2}(q + 1)^2 = \frac{q(q - 1)}{2}(q - 1)^2. $$
There are $q(q - 1)/2$ terms, each at least $(q - 1)^2$. So each is exactly $(q - 1)^2$.
:::

For $q = 3$ the four families have $2 + 2 + 1 + 3 = 8$ characters, of the degrees $1, 1, 3, 3, 4, 2, 2, 2$, as in Chapter 4. For $q = 5$ they have $4 + 4 + 6 + 10 = 24$ characters, and for $q = 7$, $6 + 6 + 15 + 21 = 48$. @fig:mck-gl2-degrees shows how the squares of the degrees fill $|G|$. For $q = 7$, $6 + 294 + 960 + 756 = 2016$. For $q = 2$ the theorem still holds, with $G \cong S_3$. Its one cuspidal character has degree $1$: it is the sign, which is not of the form $\alpha(\det)$.

::: figure fig:mck-gl2-degrees {fig=a8-mck-gl2-degrees width=0.95}
The sum of the squares of the degrees of $\mathrm{GL}_2$ over the fields with $3$, $5$ and $7$ elements, as bars of the length $|G| = 48$, $480$ and $2016$, each scaled to the same width. The four parts are the linear characters, the twisted Steinberg characters, the principal series and the cuspidal characters. For $q = 7$ the parts are $6$, $294$, $960$ and $756$.
:::

## Computing the degrees

The package `examples/A8/mackey` builds $G$ for a prime $q$, as permutations of the $q^2 - 1$ nonzero vectors, and follows the proof.

::: algorithm alg:mck-gl2 (Degrees of GL2 over a prime field)
Input: a prime $q \ge 3$. Output: the characters of the principal series, and the number and the degree of the cuspidal characters.

1. Build $G$ and $B$, and their classes.
2. For each pair $i \le j$ of indices of linear characters of $F^{\times}$, induce $\alpha_i \otimes \alpha_j$ from $B$ to $G$. For $i < j$ keep $W(\alpha_i, \alpha_j)$. For $i = j$ keep $\alpha_i(\det)$ and $W(\alpha_i, \alpha_i) - \alpha_i(\det)$.
3. Check that the kept characters are orthonormal.
4. Subtract the squares of their degrees from $|G|$. The number of cuspidal characters is the number of classes minus the number kept. Find the degree $d$ with $d^2$ times this number equal to the rest.
:::

```go file=examples/A8/mackey/mackey.go region=gl2
var irr [][]characters.Cyc
for i := range m {
    for j := i; j < m; j++ {
        ab := characters.FromPerm(clB, m, func(b groups.Perm) characters.Cyc {
            e := Entries(p, b)
            return lin(i, e[0][0]).Mul(lin(j, e[1][1]))
        })
        w := induce.Induce(cl, clB, in, ab)
        if i < j {
            irr = append(irr, w)
            continue
        }
        det := characters.FromPerm(cl, m, func(g groups.Perm) characters.Cyc { return lin(i, Det(p, g)) })
        st := make([]characters.Cyc, len(w))
        for c := range w {
            st[c] = w[c].Sub(det[c])
        }
        irr = append(irr, det, st)
    }
}
rest := int64(len(cl.G.Elems))
for _, chi := range irr {
    d, _ := chi[0].Rational()
    rest -= d.Num().Int64() * d.Num().Int64()
}
cusp := len(cl.Rep) - len(irr)
deg := int64(0)
for deg*deg*int64(cusp) < rest {
    deg++
}
```

Here `lin(i, a)` is $\alpha_i(a) = \zeta^{i\ell}$ for $a = r^{\ell}$, with $r$ the least generator of $F^{\times}$ and $\zeta = e^{2\pi i/(q - 1)}$. The function `Entries` reads the matrix back from the permutation. The step 3 check runs after the listing, in the function `Principal`. The tests confirm the degrees $1, 1, 2, 2, 2, 3, 3, 4$ for $q = 3$, the $24$ degrees for $q = 5$ (four of $1$, ten of $4$, four of $5$, six of $6$), and the $48$ degrees for $q = 7$.

::: check chk:mck-gl2
1. Find $|B|$, $|T|$ and $|U|$ for $q = 4$, and check that $|B| = |T|\,|U|$.
2. Compute $W(\alpha, \beta)$ at $\operatorname{diag}(a, b)$ with $a \ne b$ from part 4 of @thm:mck-principal-series.
3. How many cuspidal characters does $\mathrm{GL}_2$ have over the field with $4$ elements, and of which degree?
:::
