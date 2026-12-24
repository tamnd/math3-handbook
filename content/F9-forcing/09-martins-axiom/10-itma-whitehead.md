---
title: Whitehead groups
---

## A question of algebra that ZFC cannot answer {#sec:itma-whitehead-link link=A10}

This section links the chapter to the homological algebra of A10, and the rest of the book does not depend on it. All groups here are abelian and written with $+$. A group is *free* if it has a basis: each element is in exactly one way a sum of integer multiples of finitely many basis elements.

Let $f: B \to A$ be a homomorphism onto $A$. A *splitting* of $f$ is a homomorphism $g: A \to B$ with $f(g(a)) = a$ for all $a \in A$. If $A$ is free, then each such $f$ has a splitting: choose a value for each basis element. A group $A$ is a **Whitehead group** if each homomorphism onto $A$ whose kernel is isomorphic to $\mathbb{Z}$ has a splitting. So free groups are Whitehead groups. Whitehead asked whether all Whitehead groups are free. For countable groups the answer is yes. For size $\aleph_1$ Shelah showed that the axioms of this chapter decide the question, in different directions.

::: theorem thm:itma-shelah-whitehead (Shelah)
1. If $\mathbf{V} = \mathbf{L}$, then each Whitehead group of size $\aleph_1$ is free.
2. If $\mathrm{MA}(\aleph_1)$ is true, then there is a Whitehead group of size $\aleph_1$ that is not free.
:::

We state this without proof; see [@shelah1974]. But we prove the step in which part 1 meets ◊. It destroys one given splitting.

::: lemma lem:itma-whitehead-step (One step)
Let $A_0 \subseteq A_1$ be groups such that $A_1 / A_0$ is not a Whitehead group. Let $f_0: B_0 \to A_0$ be a homomorphism onto $A_0$ with a kernel $Z \cong \mathbb{Z}$, and let $g_0$ be a splitting of $f_0$. Then there are a group $B_1 \supseteq B_0$ and a homomorphism $f_1$ from $B_1$ onto $A_1$ that extends $f_0$ and has the same kernel $Z$, such that no splitting of $f_1$ extends $g_0$.
:::

::: proof
Let $C = A_1 / A_0$. There is a homomorphism $h: E \to C$ onto $C$ without a splitting, whose kernel is isomorphic to $\mathbb{Z}$. We may assume that the kernel is $Z$. Let
$$ B_1 = \{(e, a) \in E \times A_1 : h(e) = a + A_0\}, \qquad f_1(e, a) = a . $$
Since $h$ is onto, $f_1$ is onto $A_1$. Its kernel consists of the pairs $(z, 0)$ with $z \in Z$.

Each element of $B_0$ has exactly one form $z + g_0(a)$ with $z \in Z$ and $a \in A_0$. The map $z + g_0(a) \mapsto (z, a)$ is a one-to-one homomorphism from $B_0$ into $B_1$, since $h(z) = 0 = a + A_0$. We use it to see $B_0$ as a subgroup of $B_1$. Then $f_1$ extends $f_0$, and $g_0(a) = (0, a)$.

Suppose that a splitting $g_1$ of $f_1$ extends $g_0$. Then $g_1(a) = (u(a), a)$ for a homomorphism $u: A_1 \to E$ with $h(u(a)) = a + A_0$, and $u(a) = 0$ for $a \in A_0$. So $u$ defines a homomorphism $\bar{u}: C \to E$ by $\bar{u}(a + A_0) = u(a)$, and $h(\bar{u}(c)) = c$. This is a splitting of $h$, and there is none.
:::

Here is how ◊ uses the lemma. Let $A$ be the union of an increasing chain of countable free groups $A_\alpha$ for $\alpha < \omega_1$, with unions at limits, and suppose that $A_{\alpha + 1} / A_\alpha$ is not a Whitehead group for each limit $\alpha$. We build $f_\alpha: B_\alpha \to A_\alpha$ step by step. A splitting of the final map $f$ would be a set of size $\aleph_1$, and we cannot destroy all $2^{\aleph_1}$ candidates one after the other. But ◊ guesses the part of each candidate below $\alpha$ for some limit $\alpha$, and at this step the lemma destroys it. So $f$ has no splitting, and $A$ is not a Whitehead group. For part 1 one needs a form of ◊ for each stationary set, which is true in $\mathbf{L}$ as well.
