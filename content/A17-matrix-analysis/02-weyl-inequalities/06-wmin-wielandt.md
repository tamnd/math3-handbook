---
title: Any set of eigenvalues
---

The theorem of Courant and Fischer writes one eigenvalue as a max-min, and Ky Fan's maximum principle writes the sum of the $k$ largest as a maximum. H. Wielandt found in 1955 a formula that contains both [@wielandt1955]. It treats any sum of eigenvalues, with a chain of subspaces in place of one subspace.

::: theorem thm:wmin-wielandt (Wielandt) {lean="none: Mathlib has no theorem of Courant and Fischer for all eigenvalues"}
Let $A \in H_n$ and $1 \le i_1 < i_2 < \dots < i_k \le n$. Then
$$ \sum_{j = 1}^k \lambda_{i_j}(A) = \max_{S_1 \subset \dots \subset S_k} \; \min \Big\{ \sum_{j = 1}^k x_j^*Ax_j : x_1, \dots, x_k \text{ orthonormal}, \ x_j \in S_j \Big\} , $$ {#eq:wmin-wielandt}
where the maximum is over the chains of subspaces of $\mathbb{C}^n$ with $\dim S_j = i_j$.
:::

We call @eq:wmin-wielandt **Wielandt's minimax principle**. The minimum exists by @thm:mcont-extreme-value, since the orthonormal lists with $x_j \in S_j$ form a closed and bounded set in $\mathbb{C}^{nk} = \mathbb{R}^{2nk}$, which is compact by @thm:cpt-heine-borel. The set is not empty: Gram-Schmidt (@alg:cip-gram-schmidt) applied to a basis of $S_k$ that begins with bases of $S_1, S_2, \dots$ gives such a list, since $\dim S_j \ge j$.

For $k = 1$ the formula is the max-min form of @eq:wmin-courant-fischer. For $i_j = j$ the list is an orthonormal basis of $S_k$, the sum is a trace, and the formula is @thm:wmin-ky-fan.

The proof needs a lemma on a rising and a falling chain of subspaces.

::: lemma lem:wmin-two-chains (Two chains) {lean="none: Mathlib has subspaces and their dimensions, but not this lemma"}
Let $S_1 \subset \dots \subset S_k$ and $W_1 \supset \dots \supset W_k$ be subspaces of a complex inner product space of finite dimension, with
$$ \dim(S_l \cap W_j) \ge l - j + 1 \qquad \text{for } 1 \le j \le l \le k . $$ {#eq:wmin-two-chains-hyp}
Then there is a subspace $X$ of dimension $k$ with $\dim(X \cap S_l) \ge l$ and $\dim(X \cap W_l) \ge k - l + 1$ for $l = 1, \dots, k$.
:::

::: proof
We use induction on $k$. Each step also lowers the dimension of the space by one. For $k = 1$ the hypothesis says that $S_1 \cap W_1 \ne 0$, and $X$ is the span of a nonzero vector in it.

Let $k \ge 2$. By @eq:wmin-two-chains-hyp with $j = l = 1$ there is a unit vector $a$ in $S_1 \cap W_1$. Let $r$ be the largest index with $a \in W_r$. Let $Y$ be the orthogonal complement of $a$ and $P$ the orthogonal projection onto $Y$. Its kernel is the span of $a$. So for a subspace $Z$, $\dim P(Z) = \dim Z - 1$ if $a \in Z$, and $\dim P(Z) = \dim Z$ if $a \notin Z$. In $Y$ we form two chains of length $k - 1$. The rising chain is $S'_l = P(S_{l + 1})$. The falling chain leaves out $W_r$: it is $W'_j = P(W_j)$ for $j < r$ and $W'_j = P(W_{j + 1})$ for $r \le j \le k - 1$.

We check @eq:wmin-two-chains-hyp for the new chains, with $j \le l \le k - 1$. Always $P(Z \cap Z') \subset P(Z) \cap P(Z')$. If $j < r$, then $a \in S_{l + 1} \cap W_j$, so
$$ \dim(S'_l \cap W'_j) \ge \dim P(S_{l + 1} \cap W_j) = \dim(S_{l + 1} \cap W_j) - 1 \ge (l + 1 - j + 1) - 1 = l - j + 1 . $$
If $j \ge r$, then $a \notin W_{j + 1}$, so
$$ \dim(S'_l \cap W'_j) \ge \dim P(S_{l + 1} \cap W_{j + 1}) = \dim(S_{l + 1} \cap W_{j + 1}) \ge l - j + 1 . $$
By the induction hypothesis there is a subspace $X'$ of $Y$ of dimension $k - 1$ with $\dim(X' \cap S'_l) \ge l$ and $\dim(X' \cap W'_l) \ge k - l$. Put $X = X' + \operatorname{span}(a)$. It has dimension $k$, and it is the set of the $z$ with $Pz \in X'$.

For a subspace $Z$, the map $P$ sends $X \cap Z$ onto $X' \cap P(Z)$. Indeed, if $y = Pz \in X'$ with $z \in Z$, then $z \in X$. So $\dim(X \cap Z) \ge \dim(X' \cap P(Z))$, and if $a \in Z$, then $a$ spans the kernel of $P$ on $X \cap Z$ and $\dim(X \cap Z) = \dim(X' \cap P(Z)) + 1$. Now we check the claims.

1. $a \in X \cap S_1$. For $1 \le l \le k - 1$, $a \in S_{l + 1}$ and $\dim(X \cap S_{l + 1}) = \dim(X' \cap S'_l) + 1 \ge l + 1$.
2. For $j < r$, $a \in W_j$ and $\dim(X \cap W_j) = \dim(X' \cap W'_j) + 1 \ge k - j + 1$.
3. For $j > r$, $\dim(X \cap W_j) \ge \dim(X' \cap W'_{j - 1}) \ge k - j + 1$.
4. For $j = r$: if $r = k$, then $a \in X \cap W_k$. If $r < k$, then $X \cap W_r$ contains $X \cap W_{r + 1}$, of dimension at least $k - r$ by item 3, and also $a$, which is not in $W_{r + 1}$. So $\dim(X \cap W_r) \ge k - r + 1$.
:::

::: proof (of @thm:wmin-wielandt)
Let $u_1, \dots, u_n$ be an eigenbasis of $A$.

The maximum is at least the sum. Take $S_j = \operatorname{span}(u_1, \dots, u_{i_j})$. If $x_j \in S_j$ is a unit vector, then $x_j^*Ax_j \ge \lambda_{i_j}(A)$ by @lem:wmin-rayleigh. So each orthonormal list with $x_j \in S_j$ has $\sum_j x_j^*Ax_j \ge \sum_j \lambda_{i_j}(A)$.

The minimum over each chain is at most the sum. Let $S_1 \subset \dots \subset S_k$ with $\dim S_j = i_j$, and put $W_j = \operatorname{span}(u_{i_j}, \dots, u_n)$, of dimension $n - i_j + 1$. By @lem:wmin-meet,
$$ \dim(S_l \cap W_j) \ge i_l + (n - i_j + 1) - n = i_l - i_j + 1 \ge l - j + 1 , $$
since the $i_j$ are integers that increase. So @lem:wmin-two-chains gives a subspace $X$ of dimension $k$. Let $Q$ be an $n \times k$ matrix whose columns are an orthonormal basis of $X$, and let $\gamma_1 \ge \dots \ge \gamma_k$ be the eigenvalues of the compression $C = Q^*AQ$. As in the proof of @thm:wmin-interlacing, @eq:wmin-courant-fischer for $C$ reads
$$ \gamma_j = \min_{Z \subset X, \ \dim Z = k - j + 1} \; \max_{x \in Z, \, \lVert x \rVert = 1} x^*Ax . $$
Take for $Z$ a subspace of $X \cap W_j$ of dimension $k - j + 1$. On $W_j$ we have $x^*Ax \le \lambda_{i_j}(A)$ by @lem:wmin-rayleigh, so $\gamma_j \le \lambda_{i_j}(A)$.

Now choose the vectors. Take a unit vector $x_1$ in $X \cap S_1$. If $x_1, \dots, x_{j - 1}$ are chosen, they lie in $X \cap S_j$, which has dimension at least $j$. So $X \cap S_j$ has a unit vector $x_j$ orthogonal to $x_1, \dots, x_{j - 1}$. The list $x_1, \dots, x_k$ is an orthonormal basis of $X$. So $R = (x_1, \dots, x_k)$ equals $QU$ for a unitary $k \times k$ matrix $U$, and
$$ \sum_{j = 1}^k x_j^*Ax_j = \operatorname{tr}(R^*AR) = \operatorname{tr}(U^*CU) = \operatorname{tr}(C) = \sum_{j = 1}^k \gamma_j \le \sum_{j = 1}^k \lambda_{i_j}(A) . $$
So the minimum over this chain is at most the sum. By the first part it equals the sum for the chain of the $\operatorname{span}(u_1, \dots, u_{i_j})$, and this proves @eq:wmin-wielandt.
:::

@fig:wmin-chain shows the two chains in a case with $k = 2$ that is not a case of Ky Fan.

::: figure fig:wmin-chain {fig=a17-wmin-chain width=0.8}
The proof of @thm:wmin-wielandt in $\mathbb{R}^3$ for $i_1 = 1$ and $i_2 = 3$. The rising chain is the line $S_1$ inside $S_2 = \mathbb{R}^3$. The falling chain is $W_1 = \mathbb{R}^3$ and the line $W_2$ spanned by the eigenvector $u_3$. The subspace $X$ (shaded) is the plane through $S_1$ and $W_2$. The unit vector $x_1$ spans $S_1$, and $x_2$ is a unit vector of $X$ orthogonal to it.
:::

Section 4.6 uses the theorem to prove Lidskii's theorem on the eigenvalues of $A + B$.

::: check chk:wmin-wielandt
1. Write @eq:wmin-wielandt for $n = 3$, $i_1 = 2$ and $i_2 = 3$. What is the chain in the first part of the proof for $A = \operatorname{diag}(3, 1, 0)$?
2. Check @eq:wmin-two-chains-hyp for $k = 2$ in $\mathbb{C}^2$ with $S_1 = W_2$ a line, $S_2 = W_1 = \mathbb{C}^2$, and find $X$.
3. Why is the set of the orthonormal lists with $x_j \in S_j$ closed?
:::
