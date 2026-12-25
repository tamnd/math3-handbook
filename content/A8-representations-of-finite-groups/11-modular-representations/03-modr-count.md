---
title: Brauer's count
---

Over $\mathbb{C}$ the number of irreducible representations is the number of classes (@thm:chor-basis). In characteristic $p$ some classes drop out of the count.

## The p-regular classes

::: definition def:modr-p-regular (p-regular elements)
Let $p$ be a prime. An element $g \in G$ is a **p-regular element** if $p$ does not divide its order. A class is $p$-regular if its elements are.
:::

::: lean def:modr-p-regular
:::

Each $g$ is a product $g = g_pg_{p'}$ of commuting powers of $g$, where the order of $g_p$ is a power of $p$ and $g_{p'}$ is $p$-regular. Indeed, let $g$ have the order $p^bc$ with $p \nmid c$, and take integers $u, v$ with $up^b + vc = 1$. Put $g_{p'} = g^{up^b}$ and $g_p = g^{vc}$.

The classes of $S_4$ are those of $1$, $(1\,2)$, $(1\,2)(3\,4)$, $(1\,2\,3)$ and $(1\,2\,3\,4)$. For $p = 2$, the $p$-regular classes are those of $1$ and $(1\,2\,3)$. For $p = 3$, all but the class of $(1\,2\,3)$ are $p$-regular (@fig:modr-regular-classes).

::: figure fig:modr-regular-classes {fig=a8-modr-regular-classes width=0.9}
The five classes of $S_4$, with their sizes, shaded when they are $p$-regular. For $p = 2$ two classes are shaded, and for $p = 3$ four are.
:::

## The count

::: theorem thm:modr-number-simples (Brauer's count of simple modules) {lean="none: Mathlib has no theory of Brauer characters and modular representations of finite groups, and the proof is left to a later pass"}
Let $k$ be algebraically closed of characteristic $p$. Then the number of simple $k[G]$-modules, up to isomorphism, is the number of $p$-regular classes of $G$.
:::

The proof compares two spaces. For an algebra $A$, let $[A, A]$ be the span of the elements $ab - ba$, and let $T(A)$ be the set of the $a \in A$ with $a^{p^n} \in [A, A]$ for some $n \ge 0$.

::: proof
Step 1. Let $a, b \in A$. Expand $(a + b)^p$ into the $2^p$ words of length $p$ in $a$ and $b$. Rotating a word gives a word with the same image modulo $[A, A]$, since $xy \equiv yx$. A word that is not $a^p$ or $b^p$ has $p$ distinct rotations, since $p$ is prime. So these words fall into sets of $p$ congruent terms, and each set sums to $0$ since $p = 0$ in $k$. So
$$ (a + b)^p \equiv a^p + b^p \pmod{[A, A]} . $$
Also $(ab)^p = a\bigl(b(ab)^{p-1}\bigr) \equiv \bigl(b(ab)^{p-1}\bigr)a = (ba)^p$, so $(ab - ba)^p \equiv (ab)^p - (ba)^p \equiv 0$, using $(-1)^p \equiv -1$. So $c^p \in [A, A]$ for $c \in [A, A]$, and $x \equiv y$ gives $x^p \equiv y^p$. If $a^{p^n}$ is in $[A, A]$, then so is $a^{p^N}$ for each $N \ge n$. So $T(A)$ is a subspace that contains $[A, A]$. It contains every nilpotent element, so it contains $J(A)$.

Step 2. Let $A = k[G]$ and $B = A/J \cong M_{n_1}(k) \times \dots \times M_{n_l}(k)$, as in @sec:modr-indecomposable. Let $\pi: A \to B$ be the quotient map. Then $\pi(T(A)) \subseteq T(B)$. Conversely, if $\pi(a)^{p^n} \in [B, B] = \pi([A, A])$, then $a^{p^n} = c + j$ with $c \in [A, A]$ and $j \in J$. For large $N$, $j^{p^N} = 0$, so $a^{p^{n+N}} \equiv c^{p^N} \equiv 0$ by step 1. So $T(A) = \pi^{-1}(T(B))$, and $A/T(A) \cong B/T(B)$.

Step 3. For $M = M_n(k)$, the commutators $E_{ij} = E_{ij}E_{jj} - E_{jj}E_{ij}$ with $i \ne j$ and $E_{ii} - E_{jj} = E_{ij}E_{ji} - E_{ji}E_{ij}$ span the matrices of trace $0$. The trace kills $[M, M]$, so $[M, M]$ is the space of trace $0$. If $a$ has the eigenvalues $\lambda_i$, then $\operatorname{tr}(a^p) = \sum \lambda_i^p = (\operatorname{tr} a)^p$. So $a \in T(M)$ exactly when $\operatorname{tr} a = 0$, and $T(M)$ has codimension $1$. Since $T(B)$ is the product of the spaces $T(M_{n_i}(k))$, $\dim B/T(B) = l$, the number of simple modules.

Step 4. In $A = k[G]$, $gh - hg = x - hxh^{-1}$ with $x = gh$. So $[A, A]$ is the span of the differences of conjugate elements, and the classes give a basis of $A/[A, A]$. Let $g = g_pg_{p'}$, where $g_p$ has the order $p^b$. Then $(g - g_{p'})^{p^b} \equiv g^{p^b} - g_{p'}^{p^b} = 0$, so $g \equiv g_{p'} \pmod{T(A)}$. So the $p$-regular classes span $A/T(A)$. Let $x_1, \dots, x_l$ represent them, and let $a = \sum \lambda_ix_i \in T(A)$. Then $a^{p^n} \in [A, A]$ for all large $n$. Take such an $n$ with $x^{p^n} = x$ for every $p$-regular $x$. By step 1, $a^{p^n} \equiv \sum \lambda_i^{p^n}x_i$, so each $\lambda_i^{p^n} = 0$. So the $p$-regular classes give a basis of $A/T(A)$, and step 2 and step 3 end the proof.
:::

The theorem holds also when $k$ contains a primitive $m$th root of unity, where $m$ is the largest divisor of $|G|$ prime to $p$ [@serre1977, Part III]. We do not prove this form.

## Examples

For $S_3$ and $p = 2$, the $p$-regular classes are those of $1$ and $(1\,2\,3)$: the simple modules are the trivial module and $V_0$. For $p = 3$, they are those of $1$ and $(1\,2)$: the trivial and sign modules. For $S_4$ and $p = 2$, there are two: the trivial module and $V_0$ through $S_4 \to S_3$, as in @sec:modr-indecomposable.

For $S_4$ and $p = 3$, there are four. Two are the trivial and sign modules. Let $W \subset k^4$ be the space of sum $0$. Since $4 \ne 0$ in $k$, the vector $(1, 1, 1, 1)$ is not in $W$. The group $V_4$ acts on $k^4$ as on itself. So $k^4$ is the sum of four lines, on which $V_4$ acts by its four characters with values $\pm 1$, and $W$ is the sum of the three nontrivial ones. A submodule of $W$ is a sum of some of these lines, and the $3$-cycles permute them in one orbit. So $W$ is simple of dimension $3$, and so is $W \otimes \operatorname{sgn}$. They differ, since $(1\,2)$ has the trace $1$ on $W$ and $-1$ on $W \otimes \operatorname{sgn}$. The dimensions $1, 1, 3, 3$ are those of @alg:modr-brauer in @sec:modr-decomposition.

For $A_4$ and $p = 2$, the $2$-regular classes are those of $1$, $(1\,2\,3)$ and $(1\,3\,2)$. By @prop:modr-p-group, $V_4$ acts as the identity, so the simple modules are those of $C_3$. Over $\mathbb{F}_4$ there are three, all of dimension $1$, on which $(1\,2\,3)$ acts as $1$, $\omega$ and $\omega^2$, with $\omega^2 + \omega + 1 = 0$. Over $\mathbb{F}_2$ there are only two, since $\omega \notin \mathbb{F}_2$.

::: check chk:modr-count
1. List the $3$-regular classes of $A_4$.
2. Write $g = (1\,2\,3)(4\,5)$ in $S_5$ as $g_pg_{p'}$ for $p = 2$ and for $p = 3$.
3. How many simple $\overline{\mathbb{F}}_5[S_5]$-modules are there?
:::
