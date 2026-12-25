---
title: Exact recovery
---

We now prove the milestone. The hypothesis is about lengths of sparse vectors, and the conclusion is about the 1-norm. The null space property joins the two.

::: theorem thm:cpsr-exact-recovery (Exact recovery by basis pursuit) {lean="none: the exact recovery from delta_2k needs the null space property from the isometry constant with a split of the null vector into blocks of k entries, which has no short proof from Mathlib"}
Let $A$ be an $m \times N$ matrix over $\mathbb{K}$ and $2k \le N$. If $\delta_{2k} < \frac13$, then every $k$-sparse vector $x \in \mathbb{K}^N$ is the only solution of basis pursuit for $y = Ax$.
:::

The idea of the proof is this. A vector $h$ of the null space is not sparse, so the constant $\delta_{2k}$ says nothing about $h$ itself. We cut $h$ into blocks of $k$ entries, in the order of their sizes (@fig:cpsr-blocks). Each block is sparse, and two blocks together are $2k$-sparse. The images of the blocks add up to $0$. If the first block were too large, its image could not be cancelled by the images of the others, since these are nearly orthogonal to it.

::: figure fig:cpsr-blocks {fig=c6-cpsr-blocks width=0.85}
The sizes of the entries of a vector $h$ in falling order, cut into blocks of $k = 4$ entries. In each block after the first one the entries are at most the mean of the block before it, which is drawn as a dashed line.
:::

::: proof
Let $Ah = 0$ with $h \ne 0$, and write $\delta = \delta_{2k}$. Let $S_0$ be the set of the indices of the $k$ largest entries of $h$, $S_1$ the set of the next $k$ largest ones, and so on. The last set can be smaller. By @thm:cpsr-null-space it is enough to show that
$$ \lVert h_{S_0} \rVert_1 < \tfrac12 \lVert h \rVert_1 , $$
because no other set of at most $k$ indices has a larger sum.

*The later blocks.* For $j \ge 1$ each entry in $S_j$ is in size at most each entry in $S_{j-1}$, and so at most their mean $\frac1k \lVert h_{S_{j-1}} \rVert_1$. There are at most $k$ entries in $S_j$, so
$$ \lVert h_{S_j} \rVert \le \frac{1}{\sqrt k} \lVert h_{S_{j-1}} \rVert_1 , \qquad \text{and} \qquad \sum_{j \ge 1} \lVert h_{S_j} \rVert \le \frac{1}{\sqrt k} \lVert h \rVert_1 . $$ {#eq:cpsr-blocks}

*The first block.* From $Ah = 0$ we get $A h_{S_0} = - \sum_{j \ge 1} A h_{S_j}$. The vector $h_{S_0}$ is $k$-sparse and $\delta_k \le \delta$, so @lem:cpsr-disjoint gives
$$ (1 - \delta) \lVert h_{S_0} \rVert^2 \le \lVert A h_{S_0} \rVert^2 = - \sum_{j \ge 1} \langle A h_{S_0}, A h_{S_j} \rangle \le \delta \, \lVert h_{S_0} \rVert \sum_{j \ge 1} \lVert h_{S_j} \rVert . $$
We divide by $\lVert h_{S_0} \rVert$, which is not $0$, and use @eq:cpsr-blocks:
$$ \lVert h_{S_0} \rVert \le \frac{\delta}{1 - \delta} \cdot \frac{\lVert h \rVert_1}{\sqrt k} . $$ {#eq:cpsr-first-block}

*The 1-norm.* The Cauchy-Schwarz inequality gives $\lVert h_{S_0} \rVert_1 \le \sqrt k \, \lVert h_{S_0} \rVert \le \frac{\delta}{1 - \delta} \lVert h \rVert_1$. For $\delta < \frac13$ the factor $\frac{\delta}{1 - \delta}$ is less than $\frac12$.
:::

One matrix serves for all signals. After we have checked $A$ once, or proved that a random $A$ is good with high probability, the theorem holds for every $k$-sparse $x$. We need not know $k$ or the support when we solve the linear program.

## Comparison with the coherence

@prop:cpsr-coherence says $\delta_{2k} \le (2k - 1) \mu$. So $\delta_{2k} < \frac13$ holds for $k < \frac12 \big(1 + \frac{1}{3\mu}\big)$. The direct proof of @thm:sprs-basis-pursuit gave the better limit $\frac12 \big( 1 + \frac1\mu \big)$. For a matrix about which we know only the coherence, the new theorem is weaker than the old one.

::: example ex:cpsr-simplex (A regular simplex)
Let $a_1, \dots, a_{11}$ be the corners of a regular simplex with center $0$ in $\mathbb{R}^{10}$, scaled to unit vectors. Any two have the product $-\frac{1}{10}$, and their sum is $0$. As in @ex:cpsr-tetrahedron, $\delta_s = \frac{s - 1}{10}$ for $s \ge 2$. So $\delta_4 = 0.3 < \frac13$ and $\delta_6 = 0.5$, and the milestone proves the recovery of all $2$-sparse vectors.

The null space is spanned by $(1, \dots, 1)$. A set of $k$ entries has the share $\frac{k}{11}$ of the 1-norm, so the null space property holds exactly for $k \le 5$. The coherence $\mu = \frac{1}{10}$ gives $k < 5.5$, which is the whole truth here.
:::

The gain comes with random matrices. For the running $64 \times 256$ matrix the coherence, computed after scaling the columns, is $0.568$. Then $\frac12 \big( 1 + \frac1\mu \big) = 1.38$, and the old theorem covers only vectors with one nonzero entry. Even the smallest coherence that the Welch bound allows, $\mu = 0.108$, gives only $k \le 5$. A small isometry constant can hold for a $k$ that is almost proportional to $m$. We prove this in @sec:cpsr-random.

::: check chk:cpsr-exact
1. Where does the proof use that $S_0$ holds the *largest* entries of $h$?
2. What does the theorem say if $\delta_2 = 0.3$?
3. Suppose that $\delta_{2k} = \frac12$. Which bound for $\lVert h_{S_0} \rVert_1$ does the proof give, and why is it useless?
:::
