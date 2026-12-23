---
title: One module, three rings
---

## Generators, relations and so on

**Over $\mathbb{Z}$.** The group $\mathbb{Z}/2$ has one generator, and its relations are the multiples of $2$. There is no further relation, so we get the exact sequence
$$ 0 \to \mathbb{Z} \xrightarrow{\ 2\ } \mathbb{Z} \to \mathbb{Z}/2 \to 0 . $$ {#eq:resl-over-z}

**Over $\mathbb{Z}/4$.** The relations of the generator are $\{0, 2\}$, with the generator $2$. The relations of $2$ are again $\{0, 2\}$, since $2 \cdot 2 = 0$. The step comes back forever:
$$ \cdots \to \mathbb{Z}/4 \xrightarrow{\ 2\ } \mathbb{Z}/4 \xrightarrow{\ 2\ } \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0 . $$ {#eq:resl-over-z4}

**Over $R = \mathbb{Z}[C_2]$.** Let $g$ be the generator of a group $C_2$ with two elements. The ring $R$ has the elements $u + vg$ with $u, v \in \mathbb{Z}$, and $g^2 = 1$. It acts on $\mathbb{Z}/2$ with $g$ as the identity. The relations of the generator are the $u + vg$ with $u + v$ even, and they have the two generators $2$ and $1 - g$. We take $P_0 = R$ and $P_n = R^2$ for $n \geq 1$, with
$$ d_1(a, b) = 2a + (1 - g)b, \qquad d_n(a, b) = \bigl(-(1 \mp g)a,\ 2a + (1 \pm g)b\bigr) \quad (n \geq 2) . $$ {#eq:resl-over-zc2}
The upper signs hold for even $n$ and the lower signs for odd $n$. Then $d_1d_2 = 0$ and $d_{n}d_{n+1} = 0$, because $(1 - g)(1 + g) = 1 - g^2 = 0$.

::: proposition prop:resl-three-rings (The third row is exact) {lean="none: the proof is long and is left to a later pass"}
The sequence $\cdots \to P_2 \to P_1 \to P_0 \to \mathbb{Z}/2 \to 0$ with the maps @eq:resl-over-zc2 is exact.
:::

::: proof
The kernel of multiplication by $1 - g$ on $R$ is $(1 + g)R$, and the kernel of multiplication by $1 + g$ is $(1 - g)R$. Both follow from $(1 \mp g)(u + vg) = (u \mp v) \mp (u \mp v)g$. Let $\varepsilon\colon R \to \mathbb{Z}$ be the ring map with $\varepsilon(g) = 1$. Its kernel is also $(1 - g)R$. The images of $2$ and $1 - g$ generate the ideal of the $u + vg$ with $u + v$ even, so the sequence is exact at $P_0$.

Let $2a + (1 - g)b = 0$. Then $2\varepsilon(a) = 0$, so $a = -(1 - g)a'$ for some $a'$. Hence $(1 - g)(b - 2a') = 0$ and $b - 2a' = (1 + g)b'$. So $(a, b) = d_2(a', b')$.

Let $n \geq 2$ and $d_n(a, b) = 0$. Then $(1 \mp g)a = 0$, so $a = -(1 \pm g)a'$, and $(1 \pm g)(b - 2a') = 0$. So $b - 2a' = (1 \mp g)b'$, and $(a, b) = d_{n+1}(a', b')$.
:::

## A second person

A second person describes $\mathbb{Z}/2$ over $\mathbb{Z}$ with two generators, both equal to $1$. The map $\mathbb{Z}^2 \to \mathbb{Z}/2$ is $(u, v) \mapsto u + v$ modulo $2$. Its kernel has the basis $(1, 1), (1, -1)$, so the description is
$$ 0 \to \mathbb{Z}^2 \xrightarrow{\ \left(\begin{smallmatrix} 1 & 1 \\ 1 & -1 \end{smallmatrix}\right)\ } \mathbb{Z}^2 \to \mathbb{Z}/2 \to 0 . $$ {#eq:resl-second-person}
The ranks and the maps differ from those of @eq:resl-over-z. But if we remove $\mathbb{Z}/2$ and tensor both complexes with $\mathbb{Z}/2$, the first map becomes $0$ on $\mathbb{Z}/2$, and the second becomes a matrix of rank $1$ on $(\mathbb{Z}/2)^2$. Both complexes then have the cohomology $\mathbb{Z}/2$ in the two degrees. The same holds for every additive functor in place of $- \otimes \mathbb{Z}/2$, because the two complexes are homotopy equivalent (@sec:resl-comparison). It also follows that no finite rows can replace the second and the third row of @fig:resl-three-rings (@ex:resl-infinite).

::: check chk:resl-opening
1. Tensor @eq:resl-over-z4, without the term $\mathbb{Z}/2$, with $\mathbb{Z}/2$ over $\mathbb{Z}/4$. What is the cohomology?
2. Check that $d_2d_3 = 0$ in @eq:resl-over-zc2.
3. The second person now takes three generators, all equal to $1$. What are the ranks?
:::
