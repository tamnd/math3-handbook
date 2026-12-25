---
title: The Rice-Shapiro theorem
---

By Rice's theorem, no nontrivial index set is decidable. Some index sets are still c.e. The set $\{ e : W_e \ne \emptyset \}$ is one: search over the pairs $(x, t)$ for a run of $P_e$ on $x$ that halts in $t$ steps. So is $\{ e : \varphi_e(3) = 5 \}$. In both cases a finite part of $\varphi_e$ already shows that $e$ belongs. This section proves that every c.e. index set works in this way.

::: definition def:cenum-index-ce (Finite functions, c.e. classes)
A *finite function* is a partial function $\theta \colon \mathbb{N} \rightharpoonup \mathbb{N}$ with a finite domain. For partial functions $\theta$ and $\psi$, $\theta \subseteq \psi$ means that $\psi(x) = \theta(x)$ for each $x$ in the domain of $\theta$. A class $\mathcal{C}$ of partial computable functions of one argument is *c.e.* if its index set $\{ e : \varphi_e \in \mathcal{C} \}$ is c.e.
:::

::: lean def:cenum-index-ce
:::

::: theorem thm:cenum-rice-shapiro (Rice-Shapiro theorem) {lean="none: the proof is long and is left to a later pass"}
Let $\mathcal{C}$ be a c.e. class of partial computable functions. Then for every partial computable $\psi$,
$$ \psi \in \mathcal{C} \iff \theta \in \mathcal{C} \text{ for some finite } \theta \subseteq \psi . $$
:::

The **Rice-Shapiro theorem** is named after Rice [@rice1956] and Shapiro [@shapiro1956]. @fig:cenum-rice-shapiro shows the direction from left to right on one function.

::: figure fig:cenum-rice-shapiro {fig=f5-cenum-rice-shapiro width=0.9}
The function $\psi(x) = (x^2 + 3) \bmod 7$ for $x = 0, \dots, 9$, and the class $\mathcal{C}$ of the partial functions that take the value $0$. Its index set is c.e.: search for an input and a run with the output $0$. The first $0$ of $\psi$ is at $x = 2$, so the finite function $\theta$ with the domain $\{ 0, 1, 2 \}$, drawn filled, is already in $\mathcal{C}$.
:::

::: proof
Let $A = \{ e : \varphi_e \in \mathcal{C} \}$, which is c.e. Each half of the proof assumes the half fails and builds a reduction $\overline{K} \le_m A$. By @prop:cenum-union this makes $\overline{K}$ c.e., against @prop:cenum-k-ce.

($\Rightarrow$) Let $\psi \in \mathcal{C}$, and suppose that no finite $\theta \subseteq \psi$ is in $\mathcal{C}$. By the s-m-n theorem there is a total computable $g$ such that $P_{g(e)}$ on $x$ does the following. It runs $P_e$ on $e$ for $x$ steps. If that run has halted, it loops; if not, it computes $\psi(x)$. If $e \notin K$, then $\varphi_{g(e)} = \psi \in \mathcal{C}$. If $P_e$ halts on $e$ after $t$ steps, then $\varphi_{g(e)}$ is $\psi$ on the inputs $x < t$ and undefined elsewhere. This is a finite function below $\psi$, so it is not in $\mathcal{C}$. Thus $e \in \overline{K} \iff g(e) \in A$.

($\Leftarrow$) Let $\theta \subseteq \psi$ be finite with $\theta \in \mathcal{C}$, and suppose that $\psi \notin \mathcal{C}$. By the s-m-n theorem there is a total computable $g$ such that $P_{g(e)}$ on $x$ outputs $\theta(x)$ if $x$ is in the domain of $\theta$, and otherwise run $P_e$ on $e$ and then compute $\psi(x)$. If $e \in K$, then $\varphi_{g(e)} = \psi \notin \mathcal{C}$, since $\theta \subseteq \psi$. If $e \notin K$, then $\varphi_{g(e)} = \theta \in \mathcal{C}$. Again $e \in \overline{K} \iff g(e) \in A$.
:::

The theorem turns questions about whole functions into questions about finite pieces. The finite pieces form a c.e. set of their own (@exr:cenum-finite-codes). Its first uses are negative.

::: proposition prop:cenum-tot (Totality, emptiness and finiteness)
None of the sets $\mathrm{Tot} = \{ e : \varphi_e \text{ is total} \}$, $\overline{\mathrm{Tot}}$, $E = \{ e : W_e = \emptyset \}$ and $\mathrm{Fin} = \{ e : W_e \text{ is finite} \}$ is c.e.
:::

::: proof
The identity is total, while no finite function is total. So the class of total functions breaks the direction from left to right, and $\mathrm{Tot}$ is not c.e. The other three classes contain the empty function, which is a finite part of every function. By the direction from right to left, a c.e. class that contains it contains every partial computable function. None of the three does, since the identity is total and has an infinite domain.
:::

::: lean prop:cenum-tot
:::

So $\mathrm{Tot}$ is neither c.e. nor co-c.e. A reduction $\mathrm{Tot} \le_m K$ would make $\mathrm{Tot}$ c.e. (@prop:cenum-union), and one to $\overline{K}$ would make it co-c.e. Neither exists, and $\mathrm{Tot}$ is harder than $K$ in the sense promised in Chapter 7. @fig:cenum-landscape places the sets of the chapter.

::: figure fig:cenum-landscape {fig=f5-cenum-landscape width=0.9}
The c.e. sets and the co-c.e. sets. They overlap in the decidable sets, such as $\emptyset$ and the even numbers. $K$ and $K_0$ are c.e. and not decidable, and their complements are co-c.e. and not c.e. So is $E$, whose complement $\{ e : W_e \ne \emptyset \}$ is c.e. $\mathrm{Tot}$ and $\mathrm{Fin}$ lie in neither class.
:::

::: check chk:cenum-rice-shapiro
1. The set $\{ e : 5 \in W_e \}$ is c.e. Which finite functions put a function in its class?
2. Why is $\{ e : \varphi_e \text{ is the constant } 0 \}$ not c.e.?
3. Is $\mathrm{Fin}$ co-c.e.?
:::
