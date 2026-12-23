---
title: Ionescu-Tulcea from Kolmogorov
---

Many sequences are given step by step, each term with a law given the earlier ones. P3 stated that such a rule defines one law on the sequences (@thm:mkv-ionescu-tulcea), and proved it for a countable state space. Here we prove it for Polish spaces, with the extension theorem.

The rule of each step is a probability kernel $P_n$ from $E^{n+1}$ to $E$ (@def:cexp-kernel): given the past $x = (x_0, \ldots, x_n)$, the next term has the law $P_n(x, \cdot)$. @fig:kext-ionescu shows the first steps as a tree.

::: figure fig:kext-ionescu {fig=p4-kext-ionescu width=1.0 panels=2}
The kernels of Pólya's urn from one red and one black ball, with $1$ for red. (a) The tree of the first three draws, with the probability of each step given the past. (b) The probabilities of the eight leaves: $\frac14$ for $111$ and $000$, and $\frac{1}{12}$ for each of the other six.
:::

::: theorem thm:kext-ionescu-tulcea (Ionescu-Tulcea theorem for Polish spaces)
Let $E$ be a Polish space, $\mu$ a law on $E$, and $P_n$ a probability kernel from $E^{n+1}$ to $E$ for each $n \ge 0$. Let $X_n$ be the coordinates of $E^{\mathbb{N}}$, with $\mathbb{N} = \{0, 1, 2, \ldots\}$, and $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$.

1. There is exactly one probability $\mathbb{P}$ on $(E^{\mathbb{N}}, \mathcal{B}(E)^{\otimes \mathbb{N}})$ such that for all $n$ and all Borel sets $B_0, \ldots, B_n$,
$$ \mathbb{P}(X_0 \in B_0, \ldots, X_n \in B_n) = \int_{B_0} \mu(dx_0) \int_{B_1} P_0(x_0, dx_1) \cdots \int_{B_n} P_{n-1}(x_0, \ldots, x_{n-1}, dx_n) . $$ {#eq:kext-it-fdd}
2. Under $\mathbb{P}$, the law of $X_0$ is $\mu$, and $\mathbb{P}(X_{n+1} \in B \mid \mathcal{F}_n) = P_n(X_0, \ldots, X_n, B)$ almost surely, for each $n$ and each Borel $B$.
3. If $P_n(x_0, \ldots, x_n, \cdot) = P(x_n, \cdot)$ for a Markov kernel $P$ on $E$, then $\mathbb{P}$ is the law $\mathbb{P}_\mu$ of the canonical chain (@def:mkv-canonical), and $(X_n)$ is a Markov chain with the kernel $P$ and the initial law $\mu$.
:::

::: proof
*Step 1: the laws of the first terms.* Let $\lambda_0 = \mu$ on $E$. Given a probability $\lambda_n$ on $E^{n+1}$, put
$$ \lambda_{n+1}(C) = \int_{E^{n+1}} P_n(x, C_x) \, \lambda_n(dx) , \qquad C_x = \{ y \in E : (x, y) \in C \} , $$ {#eq:kext-it-step}
for $C \in \mathcal{B}(E^{n+2})$. The map $x \mapsto P_n(x, C_x)$ is measurable. Indeed, for $C = A \times B$ it is $\mathbf{1}_A(x) P_n(x, B)$. The sets $C$ for which it is measurable form a Dynkin system, by the additivity and the continuity of each $P_n(x, \cdot)$. So by the π-λ theorem (@thm:salg-pi-lambda) it is measurable for each $C$. By monotone convergence $\lambda_{n+1}$ is a probability. By simple functions and monotone convergence, for each measurable $g \ge 0$ on $E^{n+2}$ the map $x \mapsto \int_E g(x, y) \, P_n(x, dy)$ is measurable, and $\int g \, d\lambda_{n+1} = \int_{E^{n+1}} \int_E g(x, y) \, P_n(x, dy) \, \lambda_n(dx)$. For boxes @eq:kext-it-step gives the right side of @eq:kext-it-fdd with $n + 1$ in place of $n$.

*Step 2: consistency.* Since $P_n(x, E) = 1$, we get $\lambda_{n+1}(C \times E) = \lambda_n(C)$. For a finite $J \subseteq \mathbb{N}$ and $n \ge \max J$, let $\nu_J$ be the image of $\lambda_n$ under the restriction from $\{0, \ldots, n\}$ to $J$. It does not depend on $n$, by the last identity, and the family $(\nu_J)$ is projective by @eq:kext-proj-compose. By @thm:kext-extension there is a probability $\mathbb{P}$ on $E^{\mathbb{N}}$ with the images $\nu_J$, and it satisfies @eq:kext-it-fdd. Boxes over $\{0, \ldots, n\}$ form a π-system that generates the product σ-algebra, so $\mathbb{P}$ is unique by @thm:pspace-law-unique.

*Step 3: the conditional law.* By construction $(X_0, \ldots, X_n)$ has the law $\lambda_n$. Each $A' \in \mathcal{F}_n$ is $\{(X_0, \ldots, X_n) \in A\}$ for a Borel set $A \subseteq E^{n+1}$. By @eq:kext-it-step with $C = A \times B$,
$$ \mathbb{P}(A' \cap \{X_{n+1} \in B\}) = \int_A P_n(x, B) \, \lambda_n(dx) = \mathbb{E}\big[\mathbf{1}_{A'} \, P_n(X_0, \ldots, X_n, B)\big] . $$
This is part 2.

*Step 4: chains.* With $P_n(x, \cdot) = P(x_n, \cdot)$, @eq:kext-it-fdd is @eq:mkv-fdd, and part 2 gives @eq:mkv-chain.
:::

::: lean thm:kext-ionescu-tulcea
:::

Ionescu-Tulcea proved the theorem with no condition on $E$ [@ionescutulcea1949], by integrating over one coordinate at a time in place of compact sets. P3 stated this general form. The Polish case covers the countable sets of Chapter 2, the line and $\mathbb{R}^d$. Conversely, for $S = \mathbb{R}$ and $T = \mathbb{N}$ the theorem gives the extension theorem, since each $\lambda_{n+1}$ splits as $\lambda_n$ and a kernel $P_n$ by @thm:cexp-regular-exists (@exr:kext-extension-from-it). This split holds on each Polish space, but P3 does not prove it.

::: example ex:kext-polya-kernels (Pólya's urn by kernels)
Draw from an urn with one red and one black ball, and return each ball with one more of its colour. With $1$ for red, the first draw has the law $\mu = (\frac12, \frac12)$. After the draws $x_0, \ldots, x_n$ the urn holds $n + 3$ balls, and $1 + x_0 + \cdots + x_n$ of them are red. So
$$ P_n(x_0, \ldots, x_n, \{1\}) = \frac{1 + x_0 + \cdots + x_n}{n + 3} . $$
This kernel uses the whole past, not only the last draw. By @thm:kext-ionescu-tulcea the draws form one random sequence. The tree of @fig:kext-ionescu gives the sequence $110$ the probability $\frac12 \cdot \frac23 \cdot \frac14 = \frac{1}{12}$, and $101$ and $011$ get the same value. The Go function `PolyaSequenceProb` computes these products.
:::

::: check chk:kext-ionescu
1. Write @eq:kext-it-fdd for $n = 1$ with a kernel $P_0(x, \cdot) = \mathcal{N}(x, 1)$ and $\mu = \mathcal{N}(0, 1)$, and find the law of $(X_0, X_1)$.
2. In Pólya's urn, find $\mathbb{P}(X_0 = 1, X_1 = 1, X_2 = 1, X_3 = 1)$.
3. Where does the proof use that $E$ is Polish?
:::
