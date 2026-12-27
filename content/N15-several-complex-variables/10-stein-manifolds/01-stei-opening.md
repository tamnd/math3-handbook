---
title: One theorem for many problems
---

Let $\Omega$ be an open set in $\mathbb{C}^n$. Chapter 6 has problems of the following kind on $\Omega$. The first two are in @sec:lvpb-cousin, and the third one is @exr:lvpb-two-functions. The problem of zeros in @sec:lvpb-cousin-two comes back in @sec:stei-consequences.

1. *Poles.* On the sets $U_i$ of an open cover meromorphic functions $m_i$ are given, and each $m_i - m_j$ is holomorphic on $U_i \cap U_j$. Find a meromorphic function $m$ on $\Omega$ with all $m - m_i$ holomorphic.
2. *Extension.* Let $A = \Omega \cap \{z_n = 0\}$, and let $g$ be a holomorphic function on $A$. Find $f \in \mathcal{O}(\Omega)$ with $f = g$ on $A$.
3. *Division.* Let $f_1, f_2 \in \mathcal{O}(\Omega)$ have no common zero. Find $a_1, a_2 \in \mathcal{O}(\Omega)$ with $a_1f_1 + a_2f_2 = 1$.

Each of them is easy near a point. In the second one take for $f$ the function $g(z_1, \dots, z_{n - 1})$. In the third one some $f_i$ is not $0$ at the point, and $a_i = 1/f_i$ with the other function $0$ is a solution. The problem is to join the solutions.

Each problem is an exact sequence of [[sheaf|sheaves]]. In the first one $\mathcal{M}$ is the sheaf of the meromorphic functions, and the data $(m_i)$ are a global section of $\mathcal{M}/\mathcal{O}$. In the second one the functions on $A$ are the sections of $\mathcal{O}/z_n\mathcal{O}$. In the third one the map $\mathcal{O}^2 \to \mathcal{O}$ is $(a_1, a_2) \mapsto a_1f_1 + a_2f_2$, and $\mathcal{R}$ is the sheaf of its relations. You see them in @fig:stei-problems.

::: figure fig:stei-problems {fig=n15-stei-problems width=1.0}
Three problems and their exact sequences. In each row the data are a section of the third sheaf. The question is whether they come from a section of the second one. The answer lies in $H^1$ of the first sheaf.
:::

Let $0 \to \mathcal{K} \to \mathcal{G} \to \mathcal{Q} \to 0$ be one of these sequences. By the long exact sequence @eq:drvf-sheaf-long a section $s \in \mathcal{Q}(\Omega)$ has an image $\delta(s)$ in $H^1(\Omega, \mathcal{K})$, and $s$ comes from $\mathcal{G}(\Omega)$ exactly if $\delta(s) = 0$. So if $H^1(\Omega, \mathcal{K}) = 0$, then the problem has a solution for all data. This is one condition for all three problems, and the sheaves $\mathcal{K}$ in them are coherent.

::: example ex:stei-obstruction (An obstruction that is not 0)
Let $\Omega = \mathbb{C}^2 \setminus \{0\}$ with $f_1 = z$ and $f_2 = w$. They have no common zero on $\Omega$. Suppose $a_1z + a_2w = 1$ with $a_1, a_2 \in \mathcal{O}(\Omega)$. By @cor:hart-isolated both functions extend to $\mathbb{C}^2$, and at the origin we get $0 = 1$. So there is no solution.

Where is the obstruction? On $\{z \ne 0\}$ take the solution $(1/z, 0)$ and on $\{w \ne 0\}$ the solution $(0, 1/w)$. Their difference is
$$ \Bigl(\frac{1}{z}, \, -\frac{1}{w}\Bigr) = \frac{1}{zw}\,(w, -z) . $$ {#eq:stei-obstruction}
Each relation between $z$ and $w$ is a multiple of $(w, -z)$, so $\mathcal{R} \cong \mathcal{O}$ and the obstruction is a class in $H^1(\Omega, \mathcal{O})$, given by the function $1/(zw)$ on $\{zw \ne 0\}$. We compute this group in @sec:stei-dolbeault, and we shall see this class in it.
:::

So the question is for which spaces $X$ and which sheaves the group $H^1$ is $0$. This chapter answers it for coherent sheaves. We need two preparations: a class of manifolds with enough global functions, and tools to compute cohomology.

::: check chk:stei-opening
1. Write the exact sequence for this problem. Given are $f_1, f_2, f_3 \in \mathcal{O}(\Omega)$ without common zeros. Find $a_1, a_2, a_3 \in \mathcal{O}(\Omega)$ with $\sum_i a_if_i = 1$.
2. For $\Omega = \mathbb{C}$ and the poles $m_1 = 1/z$ near $0$ and $m_2 = 0$ on $\mathbb{C} \setminus \{0\}$, give a solution $m$.
:::
