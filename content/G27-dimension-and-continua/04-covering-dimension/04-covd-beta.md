---
title: The dimension of βX
---

For a normal space $X$, closures in $\beta X$ keep the empty intersections of finitely many closed sets. So finite closed covers of $X$ and of $\beta X$ match, and the two spaces have the same dimension.

Let $X$ be normal. It is a Tychonoff space by Urysohn's lemma, so it has a Stone-Čech compactification $\beta X$. The space $\beta X$ is compact and Hausdorff, so it is normal (@thm:sax-compact-normal), and $\dim \beta X$ is defined. Bars denote closures in $\beta X$.

For closed sets $A_1, \dots, A_k$ of $X$, part 4 of @thm:stch-c-star and induction on $k$ give
$$ \overline{A_1 \cap \dots \cap A_k} = \overline{A_1} \cap \dots \cap \overline{A_k} , $$
since $A_1 \cap \dots \cap A_{k-1}$ is again closed in $X$. In particular, closed sets of $X$ with empty intersection have closures with empty intersection.

::: proposition prop:covd-beta (The dimension of $\beta X$) {lean="none: Mathlib has stoneCechExtend but no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
For each normal space $X$, $\dim \beta X = \dim X$.
:::

::: proof
First, $\dim X \le \dim \beta X$. Let $\dim \beta X \le n$, and let $(U_1, \dots, U_k)$ be a finite open cover of $X$. The closed sets $F_i = X \setminus U_i$ have empty intersection, so $\overline{F_1} \cap \dots \cap \overline{F_k} = \varnothing$. Hence the open sets $U^*_i = \beta X \setminus \overline{F_i}$ cover $\beta X$. Also $U^*_i \cap X \subseteq U_i$, since a point of $X \setminus U_i = F_i$ lies in $\overline{F_i}$. Let $\mathcal{W}$ be a finite open refinement of $(U^*_i)$ of order at most $n$. The sets $W \cap X$ with $W \in \mathcal{W}$ form a finite open refinement of $(U_i)$, and their order is at most $\operatorname{ord}(\mathcal{W}) \le n$. So $\dim X \le n$.

Next, $\dim \beta X \le \dim X$. Let $\dim X \le n$, and let $(W_1, \dots, W_k)$ be a finite open cover of $\beta X$. By @lem:ury-shrinking in $\beta X$ there is an open cover $(V_i)$ of $\beta X$ with $\overline{V_i} \subseteq W_i$. The sets $V_i \cap X$ form a finite open cover of $X$. By part 4 of @lem:covd-shrink-order it has a closed shrinking $(E_i)$ in $X$ of order at most $n$. Then:

1. $\overline{E_i} \subseteq \overline{V_i} \subseteq W_i$;
2. the sets $\overline{E_i}$ cover $\beta X$, since their union is the closure of $E_1 \cup \dots \cup E_k = X$, and $X$ is dense in $\beta X$;
3. if $\lvert T \rvert = n + 2$, then $\bigcap_{i \in T} E_i = \varnothing$, so $\bigcap_{i \in T} \overline{E_i} = \varnothing$.

So $(\overline{E_i})$ is a finite closed refinement of $(W_i)$ of order at most $n$, and part 5 of @lem:covd-shrink-order gives $\dim \beta X \le n$.
:::

The first shrinking in the second half is needed. The closure of a set $E_i \subseteq W_i \cap X$ can leave $W_i$; the closure of a subset of $V_i$ cannot leave $\overline{V_i}$.

::: example ex:covd-beta-n (The spaces βℕ and βℝ)
The discrete space $\mathbb{N}$ has dimension $0$: each open cover has the refinement by the open sets $\{ m \}$, of order $0$. So $\dim \beta \mathbb{N} = 0$. This space has $2^{\mathfrak{c}}$ points and is not metrizable (Chapter 3). In the same way $\dim \beta \mathbb{R} = \dim \mathbb{R} = 1$ by @ex:covd-line.
:::

Besides the definition of $\dim X$ and the closed shrinking in $X$, normality enters through part 4 of @thm:stch-c-star. The proposition shows that a theory of $\dim$ for normal spaces reduces many questions to compact Hausdorff spaces.

::: check chk:covd-beta
1. Let $U, V$ be open sets of a normal space $X$ with $U \cup V = X$. Why do the open sets $\beta X \setminus \overline{X \setminus U}$ and $\beta X \setminus \overline{X \setminus V}$ cover $\beta X$?
2. Let $X = (0, 1)$ and $E = (0, \tfrac12]$. Is $E$ closed in $X$? Is the closure of $E$ in $\beta X$ equal to $E$?
:::
