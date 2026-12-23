---
title: Finite groups of rotations
---

A finite group of rotations is a subgroup $G$ of $SO(3)$, so it acts on each $V_{2l}$. This representation of $G$ can split, although $V_{2l}$ is irreducible under $SO(3)$. A8 has the method: characters of finite groups. No result of Sections 6.1 to 6.9 uses this section.

## The rotations of a cube {#sec:sutw-link-a8-cube link=A8}

The group $G$ of the rotations of a cube has $24$ elements: the identity, $6$ turns by $90^\circ$, $8$ turns by $120^\circ$, and $3 + 6 = 9$ turns by $180^\circ$, about axes through faces and through edges. By @eq:sutw-character-so3 the characters are

| | $0^\circ$ | $90^\circ$ | $120^\circ$ | $180^\circ$ | mean of $\chi^2$ | mean of $\chi$ |
|---|---|---|---|---|---|---|
| number of turns | $1$ | $6$ | $8$ | $9$ | | |
| $V_0$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $V_2$ | $3$ | $1$ | $0$ | $-1$ | $1$ | $0$ |
| $V_4$ | $5$ | $-1$ | $-1$ | $1$ | $2$ | $0$ |
| $V_6$ | $7$ | $-1$ | $1$ | $-1$ | $3$ | $0$ |
| $V_8$ | $9$ | $1$ | $0$ | $1$ | $4$ | $1$ |

By @cor:chor-multiplicity the mean of $\chi^2$ is the sum of the squares of the multiplicities. For the values $1$, $2$, $3$ this sum shows the number of parts, and all parts are different. So $V_0$ and $V_2$ stay irreducible (@thm:chor-irreducibility), $V_4$ has two parts and $V_6$ has three. The parts of $V_4 = \mathcal{H}_2$ are the span of $x^2 - y^2$ and $y^2 - z^2$ and the span of $xy$, $yz$ and $zx$, so $5 = 2 + 3$.

For $V_8$ the value $4$ can mean four different parts or one part twice. The last column is the dimension of the space of the fixed vectors. It is $1$, so one part has the multiplicity $1$, and there are four different parts. The fixed vector in $V_8 = \mathcal{H}_4$ is
$$ x^4 + y^4 + z^4 - \tfrac35(x^2 + y^2 + z^2)^2 , $$ {#eq:sutw-cube}
the first harmonic polynomial after the constants that keeps the symmetry of the cube (@fig:sutw-cube).

::: figure fig:sutw-cube {fig=g12-sutw-cube width=0.85}
The harmonic polynomial @eq:sutw-cube on the sphere. It is positive on the shaded part, around the six directions of the faces of the cube. Right: the surface whose distance from the center is $1$ plus a multiple of the value.
:::

This also counts the numbers in the elastic law of a crystal with the symmetry of a cube. The $21$ coefficients are $V_8 \oplus 2V_4 \oplus 2V_0$ (@exr:sutw-elastic-law). The fixed vectors have the dimension $1 + 0 + 2 = 3$. So such a crystal needs three numbers, and a material without a preferred direction needs two.

## The icosahedron {#sec:sutw-link-a8-icosahedron link=A8}

The rotations of an icosahedron form a group of $60$ elements: the identity, $12$ turns by $72^\circ$, $12$ by $144^\circ$, $20$ by $120^\circ$ and $15$ by $180^\circ$. The mean of $\chi_{2l}$ gives the dimension of the fixed vectors in $V_{2l}$. For $l \ge 1$ it is $0$ up to $l = 5$, and the first spaces with a fixed vector are
$$ V_{12} , \; V_{20} , \; V_{24} , \; V_{30} , \; V_{32} , \; V_{36} . $$
So a function on the sphere with the symmetry of the icosahedron has no harmonic part of the degrees $1$ to $5$. Its first part after the mean value has the degree $6$.

The odd $V_m$ need subgroups of $SU(2)$. The preimage in $SU(2)$ of the group of the cube has $48$ elements. It contains $-1$, which acts on $V_m$ by $(-1)^m$. So it fixes no vector $v \ne 0$ in $V_m$ for odd $m$.

::: check chk:sutw-link-a8
1. Split $V_4$ under the group of $4$ turns about the $z$-axis by multiples of $90^\circ$.
2. Compute the row of $V_{10}$ in the table of the cube. How many parts can $V_{10}$ have?
3. Compute the mean of $\chi_{12}$ over the group of the icosahedron.
:::
