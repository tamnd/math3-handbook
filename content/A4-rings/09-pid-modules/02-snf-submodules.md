---
title: Submodules of free modules
---

A subspace of $F^n$ has a basis of at most $n$ vectors. Over a ring this can fail. In $\mathbb{Z}[x]$ the ideal $(2, x)$ is a submodule of the free module $\mathbb{Z}[x]^1$, and @pit:snf-not-pid shows that it has no basis. Over a principal ideal domain the statement of linear algebra survives, with a new proof, since we cannot divide.

::: theorem thm:snf-submodule-free (Submodules of a free module)
Let $R$ be a principal ideal domain and $N$ a submodule of $R^n$. Then $N$ is free of rank at most $n$.
:::

::: proof
We use induction on $n$. For $n = 0$ the module $R^0$ is $0$, and so is $N$, with the empty basis.

Let $n \geq 1$, and let $\pi: R^n \to R$ send a vector to its last entry. It is a homomorphism, so $\pi(N)$ is a submodule of $R$, that is an ideal. Since $R$ is a principal ideal domain, $\pi(N) = (d)$ for some $d \in R$. The kernel $N' = N \cap \ker \pi$ consists of the vectors of $N$ with last entry $0$. It is a submodule of $R^{n-1} \oplus 0$, a copy of $R^{n-1}$. By induction $N'$ has a basis $h_1, \dots, h_k$ with $k \leq n - 1$.

If $d = 0$, then $N = N'$ and we are done. Otherwise choose $h \in N$ with $\pi(h) = d$. We show that $h_1, \dots, h_k, h$ is a basis of $N$. Let $v \in N$. Then $\pi(v) = cd$ for some $c \in R$, so $v - ch$ lies in $N$ and has last entry $0$. So $v - ch \in N'$, and $v - ch = a_1 h_1 + \dots + a_k h_k$ for some $a_i \in R$. This writes $v$ as a combination. For independence, let $a_1 h_1 + \dots + a_k h_k + ch = 0$. Apply $\pi$: $cd = 0$. Since $R$ is a domain and $d \neq 0$, $c = 0$. Then $a_1 = \dots = a_k = 0$, since the $h_i$ are independent. So $N$ is free of rank $k + 1 \leq n$.
:::

::: lean thm:snf-submodule-free
:::

The proof is the proof of @thm:fab-subgroup-free in A3, with one change. A3 used that a subgroup of $\mathbb{Z}$ is $d\mathbb{Z}$. Here we use that an ideal of $R$ is $(d)$, and that $R$ has no zero divisors. These are the two places where the hypothesis on $R$ enters.

::: example ex:snf-submodules (Bases of submodules)
1. Let $N = \{ (a, b) \in \mathbb{Z}^2 : a + b \text{ even} \}$. The last entries of vectors of $N$ fill $\mathbb{Z}$, since $(1, 1) \in N$, so $d = 1$ and $h = (1, 1)$. The vectors of $N$ with last entry $0$ are the $(a, 0)$ with $a$ even, with the basis $(2, 0)$. So $N$ has the basis $(2, 0), (1, 1)$.
2. Let $N = \{ (f, g) \in \mathbb{Q}[x]^2 : f(1) = g(1) \}$. It contains $(1, 1)$, so again $d = 1$. The vectors $(f, 0)$ of $N$ have $f(1) = 0$, so $f$ is a multiple of $x - 1$. So $N$ has the basis $(x - 1, 0), (1, 1)$.
3. The submodule $2\mathbb{Z}$ of $\mathbb{Z}$ is free of rank $1$, the same rank as $\mathbb{Z}$, and it is not all of $\mathbb{Z}$. Its basis $2$ cannot be extended to a basis of $\mathbb{Z}$. For subspaces of $F^n$ neither of these things happens.
:::

::: pitfall pit:snf-not-pid (Over other rings)
Both hypotheses are needed.

1. Let $R = \mathbb{Z}[x]$, a domain that is not a principal ideal domain. In $R$ any two elements $a$ and $b$ satisfy $b \cdot a - a \cdot b = 0$, so a free ideal has a basis of one element and is principal. The ideal $(2, x)$ is not principal (Chapter 4), so it is a submodule of $R^1$ that is not free.
2. Let $R = \mathbb{Z}/6$, a principal ideal ring with zero divisors. The submodule $\{0, 2, 4\}$ of $R^1$ has $3$ elements. A free $R$-module of rank $k$ has $6^k$ elements, so this submodule is not free.
:::

The theorem gives finite presentations, which we need for the rest of the chapter.

::: proposition prop:snf-presentation-exists (Finite presentations)
Let $R$ be a principal ideal domain and $M$ an $R$-module spanned by $n$ elements.

1. Every submodule of $M$ is spanned by at most $n$ elements.
2. $M$ has an $n \times k$ presentation matrix with $k \leq n$ and with independent columns.
:::

::: proof
Let $\pi: R^n \to M$ send $e_i$ to the $i$-th generator. It is onto, by @prop:modh-quotient-of-free. For a submodule $L$ of $M$, the preimage $\pi^{-1}(L)$ is a submodule of $R^n$. By @thm:snf-submodule-free it has a basis of at most $n$ elements, and their images span $L$. This proves part 1. For part 2, take $L = 0$: the kernel $K = \ker \pi$ has a basis $c_1, \dots, c_k$ with $k \leq n$. The matrix with the columns $c_j$ spans $K$, so it presents $R^n / K \cong M$, and its columns are independent.
:::

::: lean prop:snf-presentation-exists
:::

Over $\mathbb{Z}$ the first part is @cor:fab-subgroup-fg of A3. Over a ring that is not a principal ideal domain it can fail. Chapter 11 studies the rings for which every submodule of a finitely generated module is finitely generated, and @exr:modh-not-finitely-generated gives a ring for which this is false.

::: check chk:snf-submodules
1. Find a basis of $N = \{ (a, b, c) \in \mathbb{Z}^3 : a + 2b + 3c = 0 \}$ by the method of the proof of @thm:snf-submodule-free. What is its rank?
2. Is the ideal $(x^2 - 1, x - 1)$ of $\mathbb{Q}[x]$ free? Give a basis or a reason.
3. Give a submodule of $\mathbb{Z}^2$ of rank $2$ that is not $\mathbb{Z}^2$, and a submodule of rank $1$.
:::
