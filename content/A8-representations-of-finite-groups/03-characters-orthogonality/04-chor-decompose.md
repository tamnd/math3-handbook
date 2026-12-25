---
title: Decomposing representations
---

With @cor:chor-multiplicity, a decomposition becomes a computation: take inner products with the irreducible characters. This section does it for actions of $S_4$, with the classes and sizes of Section 3.1.

## Five irreducible characters of $S_4$

The group $S_4$ has the two linear characters $1$ and $\operatorname{sgn}$. The map $S_4 \to S_3$ of @exr:rgal-lift-s4 lifts the plane of the triangle to a character $\chi_2$ of degree $2$. The standard representation gives $\chi_3$, and its product with $\operatorname{sgn}$ gives $\chi_3' = \operatorname{sgn} \cdot \chi_3$.

| class | $1$ | $(1\ 2)$ | $(1\ 2)(3\ 4)$ | $(1\ 2\ 3)$ | $(1\ 2\ 3\ 4)$ |
|---|---|---|---|---|---|
| size | $1$ | $6$ | $3$ | $8$ | $6$ |
| $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\operatorname{sgn}$ | $1$ | $-1$ | $1$ | $1$ | $-1$ |
| $\chi_2$ | $2$ | $0$ | $2$ | $-1$ | $0$ |
| $\chi_3$ | $3$ | $1$ | $-1$ | $0$ | $-1$ |
| $\chi_3'$ | $3$ | $-1$ | $-1$ | $0$ | $1$ |

Each row has the norm $1$. For example, $\langle \chi_2, \chi_2 \rangle = \frac{1}{24}(4 + 0 + 3 \cdot 4 + 8 \cdot 1 + 0) = 1$. So all five are irreducible by @thm:chor-irreducibility, and they are pairwise distinct, so the five representations are pairwise not equivalent. @cor:chor-regular below shows that $S_4$ has no other irreducible representation. The rotations of the cube are $S_4$ (@sec:rgal-examples), and they act on $\mathbb{R}^3$ with the traces $3, -1, -1, 0, 1$. So this action is $\chi_3'$, and not $\chi_3$.

## Points, edges and faces

On the four points, $\pi = 4, 2, 0, 1, 0$. Then $\langle \pi, \pi \rangle = \frac{1}{24}(16 + 6 \cdot 4 + 0 + 8 \cdot 1 + 0) = 2$, so $\pi$ is the sum of two irreducible characters, and $\pi = 1 + \chi_3$.

The group $S_4$ is also the group of all symmetries of a regular tetrahedron with the vertices $1, 2, 3, 4$. It acts on the six edges $\{i, j\}$. A transposition $(1\ 2)$ fixes the edges $\{1, 2\}$ and $\{3, 4\}$, and so does $(1\ 2)(3\ 4)$. A $3$-cycle or a $4$-cycle fixes no edge. So the edge character is $\varepsilon = 6, 2, 2, 0, 0$, and
$$ \langle \varepsilon, \varepsilon \rangle = \tfrac{1}{24}(36 + 6 \cdot 4 + 3 \cdot 4) = 3. $$
So $\varepsilon$ is a sum of three distinct irreducible characters. The inner products with the rows of the table are $1, 0, 1, 1, 0$. For example, $\langle \varepsilon, \chi_2 \rangle = \frac{1}{24}(12 + 0 + 3 \cdot 2 \cdot 2 + 0 + 0) = 1$. So $\varepsilon = 1 + \chi_2 + \chi_3$, and the dimensions agree: $6 = 1 + 2 + 3$.

The three pieces can be seen in the space $\mathbb{C}^6$ of functions on the edges (@fig:chor-decompose). The functions $F(\{i, j\}) = f(i) + f(j)$, for $f$ a function on the points, form a copy of $\mathbb{C}^4 = 1 + \chi_3$. The functions that take equal values on opposite edges form a copy of the permutation representation on the three pairs of opposite edges, with the character $3, 1, 3, 0, 1 = 1 + \chi_2$. The two copies meet in the constant functions, and $4 + 3 - 1 = 6$.

::: figure fig:chor-decompose {fig=a8-chor-decompose width=0.95}
The functions on the six edges of a tetrahedron split as $1 + 2 + 3$. Left: a constant function. Middle: a function that takes equal values on opposite edges and sums to $0$, from the part $\chi_2$. Right: the function $\{i, j\} \mapsto f(i) + f(j)$ for $f = (1, 1, -1, -1)$, from the part $\chi_3$. The numbers on the edges are the values.
:::

The rotations of the cube permute its three pairs of opposite faces. Under the isomorphism with $S_4$, the five classes are the identity, the half turns about the edge axes, the half turns about the face axes, the third turns and the quarter turns. An edge axis joins the midpoints of two opposite edges. Elements of these classes fix $3, 1, 3, 0, 1$ face pairs. This is the character $1 + \chi_2$ again. The kernel of the action on the face pairs is formed by $1$ and the three face half turns, so the action is a map $S_4 \to S_3$ with the kernel $V_4$, as in @exr:rgal-lift-s4.

The squares of Section 3.2 split in the same way. For $S_3$, the symmetric square $3, 1, 0$ of the plane has the inner products $1, 0, 1$ with $1$, $\operatorname{sgn}$ and the plane, so it is $1 + \chi$. In coordinates where $S_3$ acts by rotations and reflections, the invariant line is spanned by $x^2 + y^2$. For $S_4$, the symmetric square $6, 2, 2, 0, 0$ of the standard representation is the edge character $1 + \chi_2 + \chi_3$. The exterior square $3, -1, -1, 0, 1$ is $\chi_3'$.

A group also acts on itself by conjugation, $g \cdot x = gxg^{-1}$. The element $g$ fixes $x$ when they commute, so this permutation character $\kappa$ is $g \mapsto |C_G(g)|$, the order of the centralizer. For $S_3$ it is $6, 2, 3$ on the classes of $1$, $(1\ 2)$ and $(1\ 2\ 3)$. Then
$$ \langle \kappa, 1 \rangle = \tfrac{1}{6}(6 + 6 + 6) = 3, \quad \langle \kappa, \operatorname{sgn} \rangle = \tfrac{1}{6}(6 - 6 + 6) = 1, \quad \langle \kappa, \chi \rangle = \tfrac{1}{6}(12 + 0 - 6) = 1, $$
so $\kappa = 3 \cdot 1 + \operatorname{sgn} + \chi$, of degree $3 + 1 + 2 = 6$. The orbits explain this. Each orbit is a class and gives its own permutation representation. The class $\{1\}$ gives $1$. The class $\{r, r^2\}$, which the reflections swap, gives $1 + \operatorname{sgn}$. The three reflections are permuted like three points, so they give $1 + \chi$.

## The regular character

::: corollary cor:chor-regular (The regular character)
Let $\chi_{\mathrm{reg}}$ be the character of the regular representation. For each irreducible character $\chi$, $\langle \chi_{\mathrm{reg}}, \chi \rangle = \chi(1)$. So $\operatorname{Irr}(G)$ is finite, $\chi_{\mathrm{reg}} = \sum_{\chi \in \operatorname{Irr}(G)}\chi(1)\chi$, and $|G| = \sum_{\chi \in \operatorname{Irr}(G)}\chi(1)^2$.
:::

::: proof
The **regular character** is $|G|$ at $1$ and $0$ elsewhere (Section 3.1). So $\langle \chi_{\mathrm{reg}}, \chi \rangle = \frac{1}{|G|}|G|\overline{\chi(1)} = \chi(1)$. By @cor:chor-multiplicity, each irreducible representation appears in the regular representation $\chi(1) \ge 1$ times. A representation of degree $|G|$ has at most $|G|$ irreducible summands, so there are finitely many irreducible characters. The decomposition gives $\chi_{\mathrm{reg}} = \sum_\chi \chi(1)\chi$, and its value at $1$ gives $|G| = \sum_\chi \chi(1)^2$.
:::

::: lean cor:chor-regular
:::

For $S_4$, $1 + 1 + 4 + 9 + 9 = 24$. So the five characters of the table are all of $\operatorname{Irr}(S_4)$: a sixth one would add at least $1$ to the sum. A6, @thm:artw-sum-of-squares, gave the same sum from the structure of $\mathbb{C}[G]$. Here it comes from one inner product.

## Exact computation

The values of a character lie in $\mathbb{Q}(\zeta_m)$, where $m$ is the exponent of $G$ and $\zeta_m = e^{2\pi i/m}$, by @prop:chor-basic. The package `examples/A8/characters` stores such a value as a polynomial in $\zeta_m$ of degree less than $m$ with rational coefficients, and compares two values by their remainders modulo the cyclotomic polynomial $\Phi_m$. This polynomial is irreducible over $\mathbb{Q}$. A4, Chapter 6 proves this when $m$ is a prime power, and A5, Chapter 7 proves it for all $m$. So two values are equal exactly when their remainders are equal. Complex conjugation sends $\zeta_m^k$ to $\zeta_m^{-k}$.

::: algorithm alg:chor-inner (Inner product of class functions)
Input: the classes of $G$ with their sizes, and two class functions $\varphi$, $\psi$ with values in $\mathbb{Q}(\zeta_m)$. Output: $\langle \varphi, \psi \rangle$.

1. Start with $s = 0$.
2. For each class $C$, add $|C|\,\varphi(C)\overline{\psi(C)}$ to $s$.
3. Return $s/|G|$.
:::

```go file=examples/A8/characters/characters.go region=inner
m := phi[0].M
s := Int(m, 0)
for c, size := range cl.Size {
    s = s.Add(phi[c].Mul(psi[c].Conj()).Scale(big.NewRat(int64(size), 1)))
}
return s.Scale(big.NewRat(1, int64(len(cl.G.Elems))))
```

::: algorithm alg:chor-decompose (Decomposing a character)
Input: a character $\chi$ and a list of irreducible characters $\psi_1, \dots, \psi_k$. Output: the multiplicities $a_i = \langle \chi, \psi_i \rangle$, or failure.

1. For each $i$, compute $a_i$ with @alg:chor-inner. Fail if $a_i$ is not an integer at least $0$.
2. Fail if $\chi - \sum_i a_i\psi_i$ is not $0$, since then the list misses an irreducible character of $\chi$.
3. Return $a_1, \dots, a_k$.
:::

```go file=examples/A8/characters/characters.go region=decompose
mult := make([]int64, len(irr))
rest := append([]Cyc(nil), chi...)
for i, psi := range irr {
    r, ok := Inner(cl, chi, psi).Rational()
    if !ok || !r.IsInt() || r.Sign() < 0 {
        return nil, false
    }
    mult[i] = r.Num().Int64()
    for c := range rest {
        rest[c] = rest[c].Sub(psi[c].Scale(r))
    }
}
for _, v := range rest {
    if !Equal(v, Int(v.M, 0)) {
        return mult, false
    }
}
return mult, true
```

The tests build $S_4$ as permutations of its $4$ points, $6$ edges and $3$ splittings into pairs, and compute the classes. They check that the five characters of the table are orthonormal, that the edges give the multiplicities $1, 0, 1, 1, 0$, and that the regular character gives $1, 1, 2, 3, 3$. They also check characters of $A_4$ and $C_4$ with values in $\mathbb{Q}(\zeta_3)$ and $\mathbb{Q}(i)$.

::: check chk:chor-decompose
1. Decompose the permutation character of $S_4$ on the three splittings of $\{1, 2, 3, 4\}$ into two pairs.
2. Why must $\langle \chi, \chi \rangle$ be an integer for every character $\chi$?
3. A group has the irreducible degrees $1, 1, 1, 3$. What is its order?
:::
