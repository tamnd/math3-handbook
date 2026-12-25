---
title: Exercises
---

::: exercise exr:asm-eight {level=1}
The extended Hamming code $[8, 4, 4]$ has 14 words of weight 4. Prove without the theorems of this chapter that their supports form a $3$-$(8, 4, 1)$ design.
:::

::: exercise exr:asm-lambda-two {level=1}
Compute $\lambda_2$, $\lambda_1$ and $b$ for an $S(3, 4, 8)$. How many blocks miss two given points?
:::

::: exercise exr:asm-eleven {level=1}
Find the number of blocks of an $S(4, 5, 11)$, first with @thm:asm-lambda-s, then from the blocks of an $S(5, 6, 12)$ through one point.
:::

::: exercise exr:asm-recursion {level=2}
Let a $t$-$(v, k, \lambda)$ design and an $s$-subset $S$ with $s < t$ be given. Count the pairs $(p, B)$ of a point $p \notin S$ and a block $B$ that contains $S$ and $p$. Prove $(k - s) \lambda_s = (v - s) \lambda_{s+1}$, and deduce @thm:asm-lambda-s by induction.
:::

::: exercise exr:asm-quadruples {level=2}
Let $v \ge 4$. Prove that an $S(3, 4, v)$ can exist only if $v$ leaves the remainder 2 or 4 after division by 6. For which $v$ does @ex:asm-hamming-family give one?
:::

::: exercise exr:asm-symmetric {level=2}
A $2$-$(v, k, \lambda)$ design with $2 \le k < v$ has exactly $b = v$ blocks. Prove that any two different blocks share exactly $\lambda$ points. Show first that $\lambda_1 = k$, and then compute $M^{\mathsf T} M = M^{-1} (M M^{\mathsf T}) M$.
:::

::: exercise exr:asm-affine {level=2}
Let $m \ge 2$ and $0 \le r \le m$. Prove that the maps $x \mapsto Ax + a$ of $\mathbb{F}_2^m$, with $A$ invertible, map $\operatorname{RM}(r, m)$ onto itself. Prove that they can map each set of three points onto each other one. Which designs do the words of $\operatorname{RM}(r, m)$ give?
:::

::: exercise exr:asm-lean {level=2 lean=true}
In Lean 4 with Mathlib, let `blocks` be a `Finset` of finite sets of points of a finite type. Prove by `Finset.sum_comm` that the sum of the sizes of the blocks equals the sum over the points $x$ of the number of blocks that contain $x$.
:::

::: exercise exr:asm-one-weight {level=3}
Let $C$ be a binary $[n, k, d]$ code with $d \ge 2$, and let $t = d - 1$. Suppose that $C^{\perp}$ has exactly one nonzero weight $w_1 \le n - t$. Prove directly from @thm:macw-krawtchouk that each $t$-subset lies in exactly
$$ \lambda = n - t - 2w_1 + \frac{2w_1}{2^{n-t-k}} $$ {#eq:asm-one-weight}
supports of words of weight $d$. Check this for the $[7, 4, 3]$ and the $[8, 4, 4]$ code.
:::

::: exercise exr:asm-forty-eight {level=3}
The extended quadratic residue code of length 48 is a self-dual $[48, 24, 12]$ code with the nonzero weights $12, 16, \dots, 36, 48$ and with 17296 words of weight 12. Prove that these words give a $5$-$(48, 12, 8)$ design. Compute its numbers $\lambda_0, \dots, \lambda_4$.
:::

::: exercise exr:asm-hexads {level=3}
Prove without @thm:asm-assmus-mattson that the supports of the words of weight 6 of $\mathcal{G}_{12}$ form an $S(5, 6, 12)$. Show that two words of weight 6 whose supports share five positions are multiples of each other, and then count.
:::

::: exercise exr:asm-split {level=3}
Let $D$ be a dodecad of $\mathcal{G}_{24}$. Prove that an octad shares 2, 4 or 6 positions with $D$, and that the sets $O \cap D$ of size 6 form an $S(5, 6, 12)$ on $D$. How many octads are there of each kind?
:::

::: exercise exr:asm-seven-unique {level=3}
Prove that any two Steiner systems $S(2, 3, 7)$ are isomorphic. Start with the three blocks through one point.
:::

::: exercise exr:asm-plane-code {level=3}
Suppose that a projective plane of order 10 exists, and let $C$ be the binary code of length 111 that its lines span.

1. Let $c \in C$. Prove that every line shares with $\operatorname{supp}(c)$ an even number of points if $\operatorname{wt}(c)$ is even, and an odd number if $\operatorname{wt}(c)$ is odd.
2. Prove that $C$ has minimum distance 11, and that its words of weight 11 are the lines.
:::

::: exercise exr:asm-compute {level=3 compute=true}
List the 759 octads of $\mathcal{G}_{24}$, and check that each of the 42504 sets of five positions lies in exactly one. Then find the largest $t$ for which the dodecads form a $t$-design.
:::

::: exercise exr:asm-paper {level=4 source=assmusmattson1969}
Let $C$ be a self-dual $[24, 12, 9]_3$ code. All its weights are divisible by 3.

1. Prove that the supports of the words of weight 9, 12 and 15 form 5-designs.
2. Find the weight distribution of $C$ from the MacWilliams identity, and show that $\lambda = 6$, $576$ and $8580$ for these designs.
3. Find the theorem of the paper that gives such designs. Translate its hypothesis and its proof into our notation, and compare them with @thm:asm-assmus-mattson.
:::
