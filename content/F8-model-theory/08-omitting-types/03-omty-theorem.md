---
title: The omitting types theorem
---

Section 8.2 showed that each model of a complete theory realizes each isolated type. The **omitting types theorem** of this section proves the converse in a countable language: a type that no formula isolates is omitted by some countable model. The proof builds the model from constants, as in the proof of the completeness theorem in F2, and it kills one possible realization of the type at each step.

## The theorem

::: theorem thm:omty-omitting-types (Omitting types)
Let $\mathcal{L}$ be a countable language, and let $T$ be a set of $\mathcal{L}$-sentences with a model. For each $j \in \mathbb{N}$ let $\Sigma_j$ be a partial type of $T$ in $n_j$ variables that is not isolated over $T$. Then $T$ has a countable model that omits each $\Sigma_j$.
:::

The model can be finite. The family can be finite too: repeat one of its types. If the family is empty, leave out the steps $3k+2$ of the proof.

::: proof
Let $C = \{c_0, c_1, c_2, \dots\}$ be new constant symbols and $\mathcal{L}^+ = \mathcal{L} \cup C$. The language $\mathcal{L}^+$ is countable, so we can list its sentences as $\sigma_0, \sigma_1, \sigma_2, \dots$. We can also list the pairs $(j, e)$, where $j \in \mathbb{N}$ and $e$ is an $n_j$-tuple of constants from $C$, as $(j_0, e_0), (j_1, e_1), \dots$. A tuple $e$ may contain a constant more than once.

We build finite sets $\Delta_0 \subseteq \Delta_1 \subseteq \Delta_2 \subseteq \cdots$ of $\mathcal{L}^+$-sentences such that $T \cup \Delta_s$ has a model for each $s$. Let $\Delta_0 = \emptyset$. For each $k$ there are three steps, and @fig:omty-witnesses lists them.

*Step $3k$, decide $\sigma_k$.* If $T \cup \Delta_{3k} \cup \{\sigma_k\}$ has a model, let $\Delta_{3k+1} = \Delta_{3k} \cup \{\sigma_k\}$. Otherwise let $\Delta_{3k+1} = \Delta_{3k} \cup \{\neg \sigma_k\}$. In the second case a model of $T \cup \Delta_{3k}$ satisfies $\neg \sigma_k$, so $T \cup \Delta_{3k+1}$ has a model.

*Step $3k+1$, give a witness.* If $\sigma_k \in \Delta_{3k+1}$ and $\sigma_k$ is $\exists y \, \psi(y)$, choose $c \in C$ that does not occur in $\Delta_{3k+1}$. This is possible, since $\Delta_{3k+1}$ is finite. Let $\Delta_{3k+2} = \Delta_{3k+1} \cup \{\psi(c)\}$. By part 2 of @lem:mstr-new-constants, $T \cup \Delta_{3k+1} \cup \{\psi(c)\}$ has a model if and only if $T \cup \Delta_{3k+1} \cup \{\exists y \, \psi\}$ has one, and the second set is $T \cup \Delta_{3k+1}$. Otherwise let $\Delta_{3k+2} = \Delta_{3k+1}$.

*Step $3k+2$, kill a realization.* Let $(j, e) = (j_k, e_k)$, $m = n_j$ and $e = (e_1, \dots, e_m)$. From here on, $e_i$ is an entry of $e$; only in the pair $(j_k, e_k)$ is $e_k$ a whole tuple. Let $\delta$ be the conjunction of the sentences of $\Delta_{3k+2}$, or the sentence $\forall z \, z = z$ if this set is empty. Rename the bound variables of $\delta$ so that no $x_l$ and no $z_t$ occurs in it. Let $d_1, \dots, d_r$ be the constants of $C$ in $\delta$ that are not among $e_1, \dots, e_m$. In $\delta$ replace each $d_t$ by a new variable $z_t$, and each constant $e_i$ by the variable $x_l$ with the smallest $l$ such that $e_l = e_i$. This gives an $\mathcal{L}$-formula $\delta'(x, z)$. Let
$$ \chi(x) = \exists z \, \delta'(x, z) \wedge \bigwedge_{e_i = e_l} x_i = x_l . $$
In a model of $T \cup \Delta_{3k+2}$ the tuple $(e_1, \dots, e_m)$ satisfies $\chi$, so $T \cup \{\exists x \, \chi\}$ has a model. By hypothesis $\chi$ does not isolate $\Sigma_j$ over $T$. So there is $\sigma \in \Sigma_j$ with $T \not\models \forall x \, (\chi \to \sigma)$. Let $\mathfrak{K}$ be a model of $T$ and $a \in K^m$ with $\mathfrak{K} \models \chi(a) \wedge \neg \sigma(a)$, and let $b$ be a tuple with $\mathfrak{K} \models \delta'(a, b)$. Interpret $e_i$ as $a_i$, which is well defined since $a_i = a_l$ when $e_i = e_l$, interpret $d_t$ as $b_t$, and interpret the other constants of $C$ in any way. This gives a model of $T \cup \Delta_{3k+2} \cup \{\neg \sigma(e)\}$. Let $\Delta_{3k+3} = \Delta_{3k+2} \cup \{\neg \sigma(e)\}$.

Let $\Delta^* = \bigcup_s \Delta_s$. Each finite subset of $T \cup \Delta^*$ lies in some $T \cup \Delta_s$, so it has a model, and by @thm:lsk-compactness $T \cup \Delta^*$ has a model $\mathfrak{B}$. Now we show two properties.

1. For each $\mathcal{L}^+$-sentence $\sigma$, exactly one of $\sigma$ and $\neg \sigma$ lies in $\Delta^*$. At least one is there by step $3k$ for $\sigma = \sigma_k$. If both were there, they would lie in one $\Delta_s$, and $T \cup \Delta_s$ would have no model.
2. If $\exists y \, \psi \in \Delta^*$, then $\psi(c) \in \Delta^*$ for some $c \in C$. Indeed $\exists y \, \psi$ is some $\sigma_k$, and by property 1 step $3k$ put $\sigma_k$ itself into $\Delta_{3k+1}$. Step $3k+1$ then added a witness.

By property 1, $\Delta^*$ is the set of the $\mathcal{L}^+$-sentences that are true in $\mathfrak{B}$. Indeed, if $\mathfrak{B} \models \sigma$ and $\sigma \notin \Delta^*$, then $\neg \sigma \in \Delta^*$, and $\mathfrak{B} \models \neg \sigma$.

Let $M = \{c^{\mathfrak{B}} : c \in C\}$. If $f$ is a function symbol or a constant symbol of $\mathcal{L}$ and $c'_1, \dots, c'_q \in C$, then $\mathfrak{B} \models \exists y \, y = f(c'_1, \dots, c'_q)$. By property 2 some $c \in C$ has $c = f(c'_1, \dots, c'_q)$ in $\Delta^*$, so $f^{\mathfrak{B}}$ maps $M^q$ into $M$. Hence $M$ is the universe of a substructure $\mathfrak{M}^+$ of $\mathfrak{B}$. The same argument with an $\mathcal{L}^+$-formula $\psi(c'_1, \dots, c'_q, y)$ in place of the equation is the condition of @thm:lsk-tarski-vaught, so $\mathfrak{M}^+ \preccurlyeq \mathfrak{B}$. Let $\mathfrak{M}$ be the reduct of $\mathfrak{M}^+$ to $\mathcal{L}$. It is a model of $T$, since $T$ holds in $\mathfrak{B}$, and it is countable, since $C$ is countable.

Let $a \in M^{n_j}$. Choose constants $e_1, \dots, e_m \in C$ with $a_i = e_i^{\mathfrak{B}}$. The pair $(j, e)$ is $(j_k, e_k)$ for some $k$, so step $3k+2$ put $\neg \sigma(e)$ into $\Delta^*$ for some $\sigma \in \Sigma_j$. Then $\mathfrak{B} \models \neg \sigma(e)$, and so $\mathfrak{M} \models \neg \sigma(a)$, since $\mathfrak{M}^+ \preccurlyeq \mathfrak{B}$. So $a$ does not realize $\Sigma_j$, and $\mathfrak{M}$ omits each $\Sigma_j$.
:::

::: figure fig:omty-witnesses {fig=f8-omty-witnesses width=0.9}
The task list of the proof. The steps come in groups of three. Step $3k$ decides the sentence $\sigma_k$, step $3k+1$ adds a witness for $\sigma_k$ if it begins with $\exists$, and step $3k+2$ makes sure that the tuple $e_k$ does not realize $\Sigma_{j_k}$. Each step adds at most one sentence and keeps a model.
:::

Each element of $\mathfrak{M}$ has a name in $C$, and so each tuple does, maybe with repeats. This is why step $3k+2$ must handle tuples with repeated constants. The equations $x_i = x_l$ in $\chi$ make sure that the realization $a$ of $\neg \sigma$ respects the repeats.

With @prop:omty-isolated-realized we get a full answer for a complete theory in a countable language. A partial type of $T$ is omitted by some countable model if and only if it is not isolated over $T$. The same holds for a type $p$ over a countable set $A$ of parameters in a structure $\mathfrak{M}$ in a countable language. Apply the theorem to the complete theory $\operatorname{Th}(\mathfrak{M}_A)$ in the countable language $\mathcal{L}(A)$. A countable model of it that omits $p$ is a structure $\mathfrak{K} \equiv \mathfrak{M}$ with a partial elementary map $a \mapsto a^{\mathfrak{K}}$ from $A$ into $K$, and no tuple of $K$ realizes the image of $p$.

::: example ex:omty-arithmetic-omit (True arithmetic again)
The type $\Sigma = \{\bar{n} < x : n \in \mathbb{N}\}$ of Section 8.1 is not isolated over true arithmetic $T$. So $T$ has a countable model that omits $\Sigma$. Each model of $T$ that omits $\Sigma$ has no nonstandard element, so it is isomorphic to $\mathfrak{N}$ by part 3 of @prop:pa-standard-initial. Here the theorem gives a model that we already knew.

Now add a constant $c$ and let $T' = T \cup \{\bar{n} < c : n \in \mathbb{N}\}$. The type $\{x < c\} \cup \{x \neq \bar{n} : n \in \mathbb{N}\}$ says that $x$ is a nonstandard element below $c$. It is realized in each model of $T'$, by $c - 1$, so by the theorem some formula isolates it over $T'$. The formula $S(x) = c$ does.
:::

## Uncountable languages

The hypothesis on the language cannot be dropped.

::: example ex:omty-uncountable (A theory in an uncountable language)
Let $\mathcal{L}$ have constant symbols $c_\alpha$ for $\alpha < \omega_1$ and $d_n$ for $n \in \mathbb{N}$, and let $T$ say that the $c_\alpha$ are pairwise different and the $d_n$ are pairwise different. Let $\Sigma(x) = \{x \neq d_n : n \in \mathbb{N}\}$.

*Each model realizes $\Sigma$.* A model of $T$ has at least $\aleph_1$ elements, the values of the $c_\alpha$. Only countably many of them are values of the $d_n$, so some element differs from each $d_n$. In particular $\Sigma$ is a partial type of $T$.

*No formula isolates $\Sigma$.* Let $\varphi(x)$ be a formula, let $\mathfrak{K} \models T$ and let $b \in K$ with $\mathfrak{K} \models \varphi(b)$. If $b = d_m^{\mathfrak{K}}$ for some $m$, then $T \not\models \forall x \, (\varphi \to x \neq d_m)$. Otherwise choose $N$ such that $d_N$ does not occur in $\varphi$, and let $\mathfrak{K}'$ be $\mathfrak{K}$ with $d_N$ moved to $b$. The values of the $d_n$ in $\mathfrak{K}'$ are still pairwise different, so $\mathfrak{K}' \models T$. Also $\mathfrak{K}' \models \varphi(b)$, since $\varphi$ does not mention $d_N$, and $\mathfrak{K}' \models b = d_N$. So $T \not\models \forall x \, (\varphi \to x \neq d_N)$.

So $T$ has a model, $\Sigma$ is not isolated, and no model of $T$ omits $\Sigma$. The theory $T$ is not complete, and this example needs that. In a completion of $T$ each $d_n$ is equal to at most one $c_\alpha$. So some $c_\alpha$ differs from each $d_n$, and then the formula $x = c_\alpha$ isolates $\Sigma$. But complete theories do not save the theorem either. The solution of the check in Section 8.2 gives a complete theory in an uncountable language. It has a type that is not isolated and that no model omits.
:::

The proof of the theorem breaks at the list of the sentences. In an uncountable language the steps of the construction have to run through an uncountable list, and at a limit step the finite set $\Delta_s$ becomes infinite. The argument of step $3k+2$ then fails, since it needs the conjunction of $\Delta_s$ as one formula.

::: check chk:omty-theorem

1. In the proof, why does each element of $\mathfrak{M}$ have a name in $C$?
2. Let $T$ be the theory of an infinite set in the empty language. Is $\{x_1 \neq x_2\}$ isolated? Is $\{x_1 \neq x_2, x_2 \neq x_3, x_1 \neq x_3\}$ isolated? Which models omit it?
3. Let $T$ be complete in a countable language and let $\Sigma$ be a partial type of $T$ that is realized in each countable model of $T$. Show that $\Sigma$ is isolated.
:::
