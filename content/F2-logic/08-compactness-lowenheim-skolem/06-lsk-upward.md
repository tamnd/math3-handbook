---
title: The upward Löwenheim-Skolem theorem
---

The downward theorem makes structures smaller. This section makes them larger. Compactness gives a model with many distinct elements, and a set of sentences with a name for each element of $\mathfrak{A}$ makes $\mathfrak{A}$ an elementary substructure of it. Together the two theorems show that a first-order theory with an infinite model does not fix the size of its models.

## The elementary diagram

Let $\mathfrak{A}$ be an $\mathcal{L}$-structure. Let $\mathcal{L}_A$ be $\mathcal{L}$ with a new constant symbol $c_a$ for each $a \in A$, and let $\mathfrak{A}_A$ be the $\mathcal{L}_A$-structure that is $\mathfrak{A}$ with $c_a$ interpreted as $a$. The *elementary diagram* of $\mathfrak{A}$ is the theory $\operatorname{Th}(\mathfrak{A}_A)$. It lists all facts about the elements of $\mathfrak{A}$ that formulas can state. For a formula $\varphi(x_1, \dots, x_n)$ of $\mathcal{L}$ and $a_1, \dots, a_n \in A$, we write $\varphi(c_{a_1}, \dots, c_{a_n})$ for the sentence of $\mathcal{L}_A$ with $c_{a_i}$ in place of the free occurrences of $x_i$.

::: lemma lem:lsk-diagram (Models of the elementary diagram)
Let $\mathfrak{B}'$ be a model of $\operatorname{Th}(\mathfrak{A}_A)$, and let $\mathfrak{B}$ be the $\mathcal{L}$-structure that is $\mathfrak{B}'$ without the constants $c_a$. Then the map $h(a) = c_a^{\mathfrak{B}'}$ is an elementary embedding of $\mathfrak{A}$ into $\mathfrak{B}$.
:::

::: proof
Let $\varphi(x_1, \dots, x_n)$ be a formula of $\mathcal{L}$ and $a_1, \dots, a_n \in A$, and let $\sigma$ be the sentence $\varphi(c_{a_1}, \dots, c_{a_n})$. By the substitution lemma (@thm:fol-substitution), applied once for each variable, $\mathfrak{A} \models \varphi[a_1, \dots, a_n]$ if and only if $\mathfrak{A}_A \models \sigma$, and $\mathfrak{B}' \models \sigma$ if and only if $\mathfrak{B} \models \varphi[h(a_1), \dots, h(a_n)]$. If $\mathfrak{A}_A \models \sigma$, then $\sigma \in \operatorname{Th}(\mathfrak{A}_A)$, so $\mathfrak{B}' \models \sigma$. If $\mathfrak{A}_A \models \sigma$ fails, then $\neg \sigma \in \operatorname{Th}(\mathfrak{A}_A)$, so $\mathfrak{B}' \models \neg \sigma$. So $\mathfrak{A}_A \models \sigma$ if and only if $\mathfrak{B}' \models \sigma$, and the two equivalences give the claim.
:::

An elementary embedding $h$ of $\mathfrak{A}$ into $\mathfrak{B}$ makes $\mathfrak{A}$ isomorphic to the elementary substructure on $h[A]$. Rename the elements of $h[A]$ as the elements of $A$, and use new objects for the other elements of $B$. This gives an isomorphic copy of $\mathfrak{B}$ that is an elementary extension of $\mathfrak{A}$. So an elementary embedding into a structure of a given size gives an elementary extension of the same size.

## The theorem

In the next theorem "$K$ is at least as large as $A$" means that there is an injection from $A$ into $K$ (@def:card-at-most).

::: theorem thm:lsk-upward (Upward Löwenheim-Skolem theorem)
Let $\mathfrak{A}$ be an infinite $\mathcal{L}$-structure, and let $K$ be a set at least as large as $A$ and as the set of formulas of $\mathcal{L}$. Then there is an $\mathcal{L}$-structure $\mathfrak{B}$ with a bijection from $K$ onto $B$ and an elementary embedding of $\mathfrak{A}$ into $\mathfrak{B}$.
:::

::: proof
Add to $\mathcal{L}_A$ a new constant symbol $d_k$ for each $k \in K$, and let
$$ \Sigma = \operatorname{Th}(\mathfrak{A}_A) \cup \{ \neg \, d_k = d_l : k, l \in K, \ k \neq l \} . $$
A finite subset $\Sigma_0$ of $\Sigma$ mentions finitely many constants $d_k$. Since $A$ is infinite, we can interpret them as distinct elements of $A$ in $\mathfrak{A}_A$, and the other $d_k$ as any element. This structure is a model of $\Sigma_0$. By @thm:lsk-compactness, $\Sigma$ has a model $\mathfrak{C}'$. The values of the constants $d_k$ are distinct, so $D = \{ d_k^{\mathfrak{C}'} : k \in K \}$ is a subset of $C$ in bijection with $K$.

The language of $\Sigma$ has the symbols of $\mathcal{L}$ and one symbol for each element of $A$ and of $K$. The set $K$ is infinite and at least as large as $A$ and the set of formulas of $\mathcal{L}$. So by the cardinal arithmetic of F3, the set of its formulas is not larger than $K$. By @rem:lsk-downward-general, $\mathfrak{C}'$ has an elementary substructure $\mathfrak{B}'$ with $D \subseteq B$ and a bijection from $K$ onto $B$. Then $\mathfrak{B}' \equiv \mathfrak{C}'$, so $\mathfrak{B}'$ is a model of $\Sigma$. By @lem:lsk-diagram, the $\mathcal{L}$-structure $\mathfrak{B}$ that is $\mathfrak{B}'$ without the new constants has an elementary embedding of $\mathfrak{A}$.
:::

::: lean thm:lsk-upward
:::

@fig:lsk-sizes shows how the two theorems move between sizes. Together they give the next corollary. We state it for a countable language, where the hypothesis on the set of formulas holds for each infinite $K$.

::: corollary cor:lsk-no-fixed-size (Models of each infinite size)
Let $\mathcal{L}$ be countable and let $T$ be a theory in $\mathcal{L}$ with an infinite model. Then for each infinite set $K$, $T$ has a model whose universe is in bijection with $K$.
:::

::: proof
Let $\mathfrak{A}$ be an infinite model of $T$. By @thm:lsk-downward, $\mathfrak{A}$ has a countable elementary substructure $\mathfrak{A}_0$, which is infinite, since it satisfies the sentences $\lambda_n$ that $\mathfrak{A}$ satisfies. If $K$ is countable, $\mathfrak{A}_0$ is the model. Otherwise $K$ is at least as large as $A_0$ and as the countable set of formulas, and @thm:lsk-upward gives $\mathfrak{B}$ with $\mathfrak{A}_0$ embedded elementarily. Then $\mathfrak{B} \equiv \mathfrak{A}_0 \equiv \mathfrak{A}$, so $\mathfrak{B}$ is a model of $T$.
:::

::: lean cor:lsk-no-fixed-size
:::

::: figure fig:lsk-sizes {fig=f2-lsk-sizes width=0.95}
The sizes of the models of a theory with an infinite model, in a countable language. Compactness gives infinite models from large finite ones. The downward theorem moves from any model to a countable elementary substructure. The upward theorem moves from a countable model to elementary extensions of each larger size. All these models satisfy the same sentences.
:::

So no first-order theory with an infinite model fixes its model up to isomorphism: models of different sizes are not isomorphic. For example, $\operatorname{Th}(\mathfrak{N})$ has uncountable models, and $\operatorname{Th}(\mathfrak{R})$ has countable ones (@ex:lsk-countable-reals). Some theories fix their model of one given size. The theory of dense linear orders with no least and no greatest element has, up to isomorphism, one countable model, $(\mathbb{Q}, <)$. Chapter 9 proves this with the back and forth argument of Cantor.

::: check chk:lsk-upward
1. In the proof of @thm:lsk-upward, why does the finite subset $\Sigma_0$ need $A$ to be infinite? What goes wrong for a finite $\mathfrak{A}$?
2. Let $\mathfrak{A}$ be a finite structure and $\mathfrak{A} \preccurlyeq \mathfrak{B}$. Show that $\mathfrak{A} = \mathfrak{B}$.
3. Does $\operatorname{Th}(\mathbb{Z}, <)$ have an uncountable model? Does it have a countable model that is not isomorphic to $(\mathbb{Z}, <)$?
:::
