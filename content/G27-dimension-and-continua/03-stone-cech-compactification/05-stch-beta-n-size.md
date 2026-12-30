---
title: The size of beta N
---

This section proves that $\beta \mathbb{N}$ has $2^{\mathfrak{c}}$ points, the lower bound that G1 left without proof in @prop:tych-beta-n-size. The tool is a large family of subsets of a countable set in general position.

## Independent families

::: definition def:stch-independent (Independent family) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $S$ be an infinite set. A family $\mathcal{X}$ of subsets of $S$ is independent when for distinct $X_1, \dots, X_n, Y_1, \dots, Y_m \in \mathcal{X}$ the set
$$ X_1 \cap \dots \cap X_n \cap (S \setminus Y_1) \cap \dots \cap (S \setminus Y_m) $$
is infinite. For a finite set $S$ we ask only that these sets are not empty.
:::

In $\mathbb{N}$ the sets $\{ n : \text{bit } k \text{ of } n \text{ is } 1 \}$, $k \in \mathbb{N}$, form a countable independent family. We need one with $\mathfrak{c}$ members.

Let $P$ be the set of the pairs $(F, \mathcal{A})$ in which $F$ is a finite subset of $\mathbb{N}$ and $\mathcal{A}$ is a family of subsets of $F$. There are countably many $F$ and finitely many $\mathcal{A}$ for each, so $P$ is countably infinite. For $A \subseteq \mathbb{N}$ put
$$ X_A = \{ (F, \mathcal{A}) \in P : A \cap F \in \mathcal{A} \} . $$
A pair looks at $A$ only through the window $F$, and $\mathcal{A}$ lists the views that it accepts (@fig:stch-independent).

::: figure fig:stch-independent {fig=g27-stch-independent width=0.9}
The sets $A = \{0\}$, $B = \{1\}$ and $C = \{0, 1\}$ have the traces $a = \{0\}$, $b = \{1\}$ and $c = \{0, 1\}$ on $F = \{0, 1\}$. Each column is a pair $(F, \mathcal{A})$, with $\mathcal{A}$ written at the bottom. A filled dot means that the pair is in $X_A$, $X_B$ or $X_C$. The eight columns give all eight patterns.
:::

::: theorem thm:stch-beta-n-size (The size of $\beta \mathbb{N}$) {lean="none: Mathlib has StoneCech; this count is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. The sets $X_A$, $A \subseteq \mathbb{N}$, form an independent family of subsets of $P$, and $X_A \ne X_B$ when $A \ne B$. So there is an independent family of $\mathfrak{c}$ subsets of $\mathbb{N}$.
2. There are exactly $2^{\mathfrak{c}}$ free ultrafilters on $\mathbb{N}$. So $\lvert \mathbb{N}^* \rvert = \lvert \beta \mathbb{N} \rvert = 2^{\mathfrak{c}}$, for each Stone-Čech compactification of $\mathbb{N}$.
3. The set $\mathbb{N}^*$ is closed in $\beta \mathbb{N}$ and has no isolated point. Each nonempty open set of $\mathbb{N}^*$ has $2^{\mathfrak{c}}$ points.
:::

::: proof
1. Let $A_1, \dots, A_n, B_1, \dots, B_m$ be distinct subsets of $\mathbb{N}$. For each two of them choose a number in their symmetric difference, and let $F_0$ be the set of these numbers. For each finite $F \supseteq F_0$ the traces $A_i \cap F$ and $B_j \cap F$ are all distinct. Put $\mathcal{A} = \{ A_1 \cap F, \dots, A_n \cap F \}$. Then $(F, \mathcal{A})$ is in each $X_{A_i}$ and in no $X_{B_j}$. There are infinitely many finite $F \supseteq F_0$, so the Boolean combination is infinite. For $n = m = 1$ this gives $X_A \ne X_B$. The family has $\lvert \mathcal{P}(\mathbb{N}) \rvert = \mathfrak{c}$ members (@prop:crd-continuum), and a bijection of $P$ onto $\mathbb{N}$ moves it to $\mathbb{N}$.

2. We work on $P$ in place of $\mathbb{N}$. For each map $\varphi \colon \mathcal{P}(\mathbb{N}) \to \{ 0, 1 \}$ let $\mathcal{S}_\varphi$ consist of the sets $X_A$ with $\varphi(A) = 1$, the sets $P \setminus X_A$ with $\varphi(A) = 0$, and the cofinite subsets of $P$. A finite intersection of members of $\mathcal{S}_\varphi$ contains a Boolean combination of distinct sets $X_A$ minus a finite set, so it is not empty by part 1. By @thm:club-ultrafilter-exists the filter that $\mathcal{S}_\varphi$ generates lies in an ultrafilter $u_\varphi$, which is free. If $\varphi(A) = 1$ and $\psi(A) = 0$, then $X_A \in u_\varphi$ and $P \setminus X_A \in u_\psi$, so $u_\varphi \ne u_\psi$. So there are at least $2^{\mathfrak{c}}$ free ultrafilters.

An ultrafilter is a subset of $\mathcal{P}(\mathbb{N})$, so there are at most $2^{\mathfrak{c}}$. By the Schröder-Bernstein theorem there are exactly $2^{\mathfrak{c}}$, and they are the points of $\mathbb{N}^*$ (@thm:tych-beta-n). Also $\lvert \beta \mathbb{N} \rvert = \aleph_0 + 2^{\mathfrak{c}} = 2^{\mathfrak{c}}$, and two Stone-Čech compactifications are homeomorphic (@thm:tych-stone-cech).

3. Each point $n$ is the open set $\hat{\{n\}}$, so $\mathbb{N}^*$ is closed. A nonempty open set of $\mathbb{N}^*$ contains a nonempty set $\hat{A} \cap \mathbb{N}^*$, and $A$ is infinite, since a free ultrafilter contains no finite set. Let $j \colon \mathbb{N} \to A$ be a bijection. For a free ultrafilter $u$, the family $\{ B \subseteq \mathbb{N} : j^{-1}(B \cap A) \in u \}$ is a free ultrafilter that contains $A$, and different $u$ give different families. By part 2 there are $2^{\mathfrak{c}}$ of them. So each nonempty open set of $\mathbb{N}^*$ has more than one point, and $\mathbb{N}^*$ has no isolated point.
:::

The program in examples/G27/independent checks the first cases of part 1. The $8$ sets $X_A$ with $A \subseteq \{0, 1, 2\}$ realize all $256$ patterns on the $318$ pairs with $F \subseteq \{0, 1, 2\}$ (@exr:stch-patterns-compute).

The theorem holds for each infinite set in place of $\mathbb{N}$ (@exr:stch-independent-kappa): a set of size $\kappa$ has $2^{2^\kappa}$ ultrafilters. Pospíšil proved this count in 1937 [@pospisil1937].

::: check chk:stch-beta-n-size
1. Why is the family $\{ \{ n : \text{bit } k \text{ of } n \text{ is } 1 \} : k \in \mathbb{N} \}$ independent?
2. Let $A = \{0\}$ and $B = \{1\}$. Find a pair in $X_A \cap X_B$ and a pair in $X_A \setminus X_B$.
3. Why must the ultrafilters $u_\varphi$ in the proof contain the cofinite sets, if we want them to be points of $\mathbb{N}^*$?
:::
