---
title: Two algebras of programs
---

This section gives the two partial combinatory algebras that the rest of the chapter uses. Kleene's first algebra has the programs of a computer as elements. The graph model has sets of numbers as elements, and each element is a program and a datum at once.

## Kleene's first algebra

We use three facts of computability theory [@kleene1945; @rogers1967]. Let $\varphi_0, \varphi_1, \dots$ be the standard list of the partial computable functions $\mathbb{N} \rightharpoonup \mathbb{N}$, where $\varphi_n$ is the function that the program with code $n$ computes.

1. Each partial computable function of one argument is $\varphi_n$ for some $n$.
2. The function $(n, m) \mapsto \varphi_n(m)$ is partial computable.
3. For each partial computable $g(x, y)$ there is a total computable $c$ with $\varphi_{c(x)}(y) \simeq g(x, y)$ for all $x, y$. This is the theorem on parameters, often called the $s$-$m$-$n$ theorem.

::: example ex:eftp-kleene-first (Kleene's first algebra)
Let $\mathcal{K}_1$ be the set $\mathbb{N}$ with $n \, m \simeq \varphi_n(m)$. This is a nontrivial partial combinatory algebra, called **Kleene's first algebra**. Fact 3 for $g(x, y) = x$ gives a total computable $c$ with $\varphi_{c(x)}(y) = x$. By fact 1, $c = \varphi_{\mathsf{k}}$ for some number $\mathsf{k}$, so $\mathsf{k} \, a = c(a)$ and $\mathsf{k} \, a \, b = a$. For $\mathsf{s}$, the function $(a, b, x) \mapsto \varphi_{\varphi_a(x)}(\varphi_b(x))$ is partial computable by fact 2. Fact 3, used for the pair $(a, b)$ and then for $a$, gives total computable $g$ and $h$ with
$$ \varphi_{g(a, b)}(x) \simeq \varphi_{\varphi_a(x)}(\varphi_b(x)) , \qquad \varphi_{h(a)}(b) = g(a, b) . $$
Let $\mathsf{s}$ be a code of $h$. Then $\mathsf{s} \, a \, b = g(a, b)$ has a value and $\mathsf{s} \, a \, b \, x \simeq a \, x \, (b \, x)$. A code of the function with empty domain shows that application is partial.
:::

We call $\mathcal{K}_1$ and the structures built on it *effective*. In $\mathcal{K}_1$, an expression $e$ with one variable defines, by @prop:eftp-combinatory-completeness, a code of the function $a \mapsto e[a/x]$. So combinatory completeness is a form of the theorem on parameters. Part 1 of @thm:eftp-functions and some exercises rest on the three facts. The other results hold in each nontrivial algebra.

## The graph model

The second algebra has all subsets of $\mathbb{N}$ as elements. A program here is a list of rules. A rule says: if these finitely many numbers are in the input, then this number is in the output.

We code finite sets and pairs by numbers. For $n \in \mathbb{N}$, let $e_n$ be the set of the places of the binary digits 1 of $n$, so $e_0 = \varnothing$, $e_5 = \{0, 2\}$ and $e_{2^n} = \{ n \}$. Each finite subset of $\mathbb{N}$ is $e_n$ for exactly one $n$. The Cantor code
$$ \operatorname{cp}(m, n) = \tfrac{1}{2} (m + n)(m + n + 1) + n $$
is a bijection $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$. For $a, b \subseteq \mathbb{N}$ we put
$$ a \cdot b = \{ m : \operatorname{cp}(n, m) \in a \text{ for some } n \text{ with } e_n \subseteq b \} . $$
The number $\operatorname{cp}(n, m) \in a$ is the rule "if $e_n$ lies in the input, then $m$ lies in the output". Application is total. Two properties follow from the definition.

- *Monotone.* If $a \subseteq a'$ and $b \subseteq b'$, then $a \cdot b \subseteq a' \cdot b'$.
- *Continuous.* $a \cdot b$ is the union of the sets $a \cdot e_n$ over all finite $e_n \subseteq b$.

::: example ex:eftp-graph-step (One application)
Let $a = \{ 13, 85 \}$. Since $13 = \operatorname{cp}(1, 3)$ and $85 = \operatorname{cp}(5, 7)$, the element $a$ holds two rules: "if $0$ is in the input, output $3$" and "if $0$ and $2$ are in the input, output $7$". So $a \cdot \{0, 2\} = \{3, 7\}$ and $a \cdot \{0\} = \{3\}$. @fig:eftp-graph-model shows the two rules at work; the test `TestGraphExample` checks them.
:::

::: figure fig:eftp-graph-model {fig=f10-eftp-graph-model width=0.9}
The element $a = \{13, 85\}$ of the graph model as two rules, and its application to two inputs. A rule $\operatorname{cp}(n, m)$ puts $m$ in the output when $e_n$ lies in the input.
:::

::: theorem thm:eftp-graph-model (The graph model) {lean="none: this chapter has no Lean ties"}
The set $\mathcal{P}(\mathbb{N})$ with the application $a \cdot b$ and the elements
$$ \begin{aligned} \mathsf{k} &= \{ \operatorname{cp}(n, \operatorname{cp}(l, m)) : m \in e_n , \ l \in \mathbb{N} \} , \\ \mathsf{s} &= \{ \operatorname{cp}(n_0, \operatorname{cp}(n_1, \operatorname{cp}(n_2, m))) : m \in (e_{n_0} \cdot e_{n_2}) \cdot (e_{n_1} \cdot e_{n_2}) \} \end{aligned} $$
is a total, nontrivial partial combinatory algebra, the **graph model**. For each function $f : \mathbb{N} \to \mathbb{N}$, the element $\Gamma_f = \{ \operatorname{cp}(2^n, f(n)) : n \in \mathbb{N} \}$ has $\Gamma_f \cdot \{ n \} = \{ f(n) \}$ for each $n$.
:::

::: proof
For $\mathsf{k}$: a number $r$ is in $\mathsf{k} \cdot a$ when $\operatorname{cp}(n, r) \in \mathsf{k}$ for some $e_n \subseteq a$. So $\mathsf{k} \cdot a$ is the set of the $\operatorname{cp}(l, m)$ with $m \in e_n \subseteq a$ for some $n$. Since $e_n = \{ m \}$ is possible, this set is $\{ \operatorname{cp}(l, m) : l \in \mathbb{N}, \ m \in a \}$. Then $m \in (\mathsf{k} \cdot a) \cdot b$ when $m \in a$ and $e_l \subseteq b$ for some $l$. The choice $l = 0$, with $e_0 = \varnothing$, is always possible. So $\mathsf{k} \cdot a \cdot b = a$.

For $\mathsf{s}$: three steps of the same kind show that $m \in \mathsf{s} \cdot a \cdot b \cdot c$ exactly when there are $n_0, n_1, n_2$ with $e_{n_0} \subseteq a$, $e_{n_1} \subseteq b$, $e_{n_2} \subseteq c$ and $m \in (e_{n_0} \cdot e_{n_2}) \cdot (e_{n_1} \cdot e_{n_2})$. Monotonicity then gives $m \in (a \cdot c) \cdot (b \cdot c)$.

For the converse, let $m \in (a \cdot c) \cdot (b \cdot c)$. Then there is $n$ with $e_n \subseteq b \cdot c$ and $\operatorname{cp}(n, m) \in a \cdot c$. The second claim gives $j$ with $e_j \subseteq c$ and $\operatorname{cp}(j, \operatorname{cp}(n, m)) \in a$. For each $i \in e_n$, the first claim gives $j_i$ with $e_{j_i} \subseteq c$ and $\operatorname{cp}(j_i, i) \in b$. Let $n_0$, $n_1$ and $n_2$ be the codes of the finite sets
$$ \{ \operatorname{cp}(j, \operatorname{cp}(n, m)) \} \subseteq a , \qquad \{ \operatorname{cp}(j_i, i) : i \in e_n \} \subseteq b , \qquad e_j \cup \textstyle\bigcup_{i \in e_n} e_{j_i} \subseteq c . $$
Then $\operatorname{cp}(n, m) \in e_{n_0} \cdot e_{n_2}$ and $e_n \subseteq e_{n_1} \cdot e_{n_2}$. So $m \in (e_{n_0} \cdot e_{n_2}) \cdot (e_{n_1} \cdot e_{n_2})$, and $m \in \mathsf{s} \cdot a \cdot b \cdot c$.

Application is total, so $\mathsf{s} \cdot a \cdot b$ has a value. $\mathcal{P}(\mathbb{N})$ has more than one element, so the algebra is nontrivial by @lem:eftp-nontrivial. Finally, $e_j \subseteq \{ n \}$ holds only for $j = 0$ and $j = 2^n$. No rule of $\Gamma_f$ has the form $\operatorname{cp}(0, m)$, because $0$ is not a power of 2. So $\Gamma_f \cdot \{ n \} = \{ f(n) \}$.
:::

The function $f$ in the theorem need not be computable. This is the main difference between the two algebras. In $\mathcal{P}(\mathbb{N})$ each function on numbers is a program, but each program is monotone and continuous. In @sec:eftp-arithmetic this difference gives two different collections of maps $N \to N$. The graph model comes from Scott [@scott1976]. The file `graph.go` of the package computes with finite parts of the elements. The tests `TestGraphKS` and `TestGraphFunction` check the equations of $\mathsf{k}$ and $\mathsf{s}$ on random finite sets and the equation of $\Gamma_f$. Many more partial combinatory algebras exist; van Oosten's book lists them [@vanoosten2008].

::: check chk:eftp-algebras
Let $f(n) = 2n + 1$. Compute $\Gamma_f \cdot \{1, 3\}$ and $\Gamma_f \cdot \varnothing$. Then explain why $\Gamma_f \cdot b$ is the image $f[b]$ for each $b \subseteq \mathbb{N}$.
:::
