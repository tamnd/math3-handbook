---
title: Many steps
---

Two steps are one step. So three steps are one step, and each finite number of steps. For a model of Martin's axiom we need $\kappa$ steps with $\kappa \ge \aleph_2$, and the question is what to do at a limit. We work in a countable transitive model $M$ of ZFC.

## Iterations with finite support

The conditions of a long iteration are functions. The value $p(\beta)$ is what $p$ says about the step $\beta$. It is a name, and the part of $p$ before $\beta$ knows that this name is an element of the poset of that step.

::: definition def:itma-iteration (Iterated forcing with finite support)
Let $\delta$ be an ordinal of $M$. **Iterated forcing** of length $\delta$ with **finite support** consists of two sequences $(\mathbb{P}_\alpha)_{\alpha \le \delta}$ and $(\dot{\mathbb{Q}}_\beta)_{\beta < \delta}$ in $M$. For $\alpha \le \delta$, $\mathbb{P}_\alpha$ is a forcing poset, and its elements are functions with domain $\alpha$. For $\beta < \delta$, $\dot{\mathbb{Q}}_\beta$ is a $\mathbb{P}_\beta$-name for a poset, with names $\dot{\le}_\beta$ for its order and $\dot{\mathbb{1}}_\beta \in \operatorname{dom}(\dot{\mathbb{Q}}_\beta)$ for its largest element. The following rules hold.

1. $\mathbb{P}_0 = \{\emptyset\}$.
2. A function $p$ on $\beta + 1$ is in $\mathbb{P}_{\beta + 1}$ if and only if $p \restriction \beta \in \mathbb{P}_\beta$, $p(\beta) \in \operatorname{dom}(\dot{\mathbb{Q}}_\beta)$ and $p \restriction \beta \Vdash p(\beta) \in \dot{\mathbb{Q}}_\beta$.
3. If $\alpha$ is a limit, then a function $p$ on $\alpha$ is in $\mathbb{P}_\alpha$ if and only if $p \restriction \beta \in \mathbb{P}_\beta$ for each $\beta < \alpha$, and $p(\beta) = \dot{\mathbb{1}}_\beta$ for all but finitely many $\beta < \alpha$.
4. For $p, p' \in \mathbb{P}_\alpha$ we have $p' \le p$ if and only if
$$ p' \restriction \beta \Vdash p'(\beta) \mathrel{\dot{\le}_\beta} p(\beta) \quad \text{for each } \beta < \alpha . $$ {#eq:itma-iteration-order}

The *support* of $p$ is the set $\operatorname{supp}(p) = \{\beta : p(\beta) \ne \dot{\mathbb{1}}_\beta\}$. We also call $\mathbb{P}_\delta$ a **finite support iteration** of the $\dot{\mathbb{Q}}_\beta$.
:::

By induction all supports are finite. A list of names $\dot{\mathbb{Q}}_\beta$ determines the iteration by recursion, and $\dot{\mathbb{Q}}_\beta$ may depend on $\mathbb{P}_\beta$. By rule 2 the map $p \mapsto (p \restriction \beta, p(\beta))$ is an isomorphism from $\mathbb{P}_{\beta + 1}$ onto $\mathbb{P}_\beta * \dot{\mathbb{Q}}_\beta$.

::: example ex:itma-cohen-iteration (An old poset in a new form)
Let each $\dot{\mathbb{Q}}_\beta$ be the check name of $\operatorname{Fn}(\omega, 2)$, and let $\delta = \kappa$ be a cardinal. A condition $p$ of $\mathbb{P}_\kappa$ is a function with $p(\beta) = \check{s}_\beta$ and $s_\beta \in \operatorname{Fn}(\omega, 2)$, where only finitely many $s_\beta$ are not empty. If we set $s(\beta, n) = s_\beta(n)$, then $s$ is a finite partial function from $\kappa \times \omega$ to $2$. So $\mathbb{P}_\kappa$ is isomorphic to $\operatorname{Fn}(\kappa \times \omega, 2)$, the poset of Chapter 6.
:::

## Restrictions

All that we need about iterations is in one lemma. For $\beta \le \alpha$ and $p \in \mathbb{P}_\beta$ let $i_{\beta\alpha}(p)$ be the function on $\alpha$ that extends $p$ by the values $\dot{\mathbb{1}}_\gamma$ for $\beta \le \gamma < \alpha$.

::: lemma lem:itma-restriction (Restriction and extension)
Let $\beta \le \alpha \le \delta$.

1. Let $p \in \mathbb{P}_\alpha$ and $r \in \mathbb{P}_\beta$ with $r \le p \restriction \beta$. Then the function that is $r$ on $\beta$ and $p$ on the rest of $\alpha$ is a condition in $\mathbb{P}_\alpha$ that extends $p$.
2. Let $p, p' \in \mathbb{P}_\alpha$. If $p \restriction \beta$ and $p' \restriction \beta$ are compatible in $\mathbb{P}_\beta$, and $\operatorname{supp}(p) \cap \operatorname{supp}(p') \subseteq \beta$, then $p$ and $p'$ are compatible.
3. The map $i_{\beta\alpha}: \mathbb{P}_\beta \to \mathbb{P}_\alpha$ is a complete embedding.
4. Let $G$ be generic on $\mathbb{P}_\alpha$ over $M$. Then $G_\beta = \{p \restriction \beta : p \in G\}$ is generic on $\mathbb{P}_\beta$ over $M$. For $p \in \mathbb{P}_\beta$ we have $p \in G_\beta$ if and only if $i_{\beta\alpha}(p) \in G$. And $M[G_\beta] \subseteq M[G]$.
:::

::: proof
*Part 2.* Let $r$ be a common extension of $p \restriction \beta$ and $p' \restriction \beta$. Let $q$ be $r$ on $\beta$. For $\beta \le \gamma < \alpha$ let $q(\gamma) = p(\gamma)$ if $\gamma \in \operatorname{supp}(p)$, and $q(\gamma) = p'(\gamma)$ otherwise. We show by induction on $\gamma$ that $q \restriction \gamma$ is a condition below $p \restriction \gamma$ and $p' \restriction \gamma$, for $\beta \le \gamma \le \alpha$. For $\gamma = \beta$ this is the choice of $r$. At a limit it follows from the earlier steps, since the support of $q$ is finite. Let it be true for $\gamma$. Then $q \restriction \gamma$ forces $p(\gamma)$ and $p'(\gamma)$ to be in $\dot{\mathbb{Q}}_\gamma$. At least one of the two is $\dot{\mathbb{1}}_\gamma$, and $q(\gamma)$ is the other one. So $q \restriction \gamma$ forces that $q(\gamma)$ is below both, and the statement is true for $\gamma + 1$.

*Part 1.* This is the construction of part 2 for $p' = i_{\beta\alpha}(r)$.

*Part 3.* By @eq:itma-iteration-order the map keeps the order. If $q$ is a common extension of $i_{\beta\alpha}(p)$ and $i_{\beta\alpha}(p')$, then $q \restriction \beta$ is one of $p$ and $p'$. Let $q \in \mathbb{P}_\alpha$. Then $q \restriction \beta$ is a reduction of $q$: if $r \le q \restriction \beta$, then the condition of part 1 extends $q$ and $i_{\beta\alpha}(r)$.

*Part 4.* By part 1 of @lem:fpos-dense-embedding the set $G' = \{p \in \mathbb{P}_\beta : i_{\beta\alpha}(p) \in G\}$ is generic on $\mathbb{P}_\beta$ over $M$. If $p \in G'$, then $p$ is the restriction of $i_{\beta\alpha}(p) \in G$. If $q \in G$, then $q \le i_{\beta\alpha}(q \restriction \beta)$, so $q \restriction \beta \in G'$. Hence $G' = G_\beta$. This set is in $M[G]$, and @thm:fnam-extension gives $M[G_\beta] \subseteq M[G]$.
:::

So a generic filter $G$ on $\mathbb{P}_\delta$ gives a tower of models
$$ M = M[G_0] \subseteq M[G_1] \subseteq \dots \subseteq M[G_\beta] \subseteq M[G_{\beta + 1}] \subseteq \dots \subseteq M[G_\delta] . $$ {#eq:itma-tower}
By @thm:itma-two-step we have $M[G_{\beta + 1}] = M[G_\beta][H_\beta]$, where $H_\beta$ is generic on the value of $\dot{\mathbb{Q}}_\beta$ over $M[G_\beta]$. It consists of the values $p(\beta)_{G_\beta}$ for $p \in G$. @fig:itma-iteration shows the tower.

::: figure fig:itma-iteration {fig=f9-itma-iteration width=0.95}
The tower of the models of an iteration of regular length $\kappa$. The step from $M[G_\beta]$ to $M[G_{\beta + 1}]$ adds a filter $H_\beta$. A real of the last model is already in some earlier model.
:::

## The chain condition

::: theorem thm:itma-ccc-iteration (The ccc for finite support iterations)
Let $\mathbb{P}_\delta$ be a finite support iteration in $M$ of the names $\dot{\mathbb{Q}}_\beta$. Suppose that for each $\beta < \delta$ the largest element of $\mathbb{P}_\beta$ forces that $\dot{\mathbb{Q}}_\beta$ has the ccc. Then $\mathbb{P}_\alpha$ has the ccc in $M$ for each $\alpha \le \delta$.
:::

::: proof
We use induction on $\alpha$ in $M$. The poset $\mathbb{P}_0$ has one element. Since $\mathbb{P}_{\beta + 1}$ is isomorphic to $\mathbb{P}_\beta * \dot{\mathbb{Q}}_\beta$, the successor step is @thm:itma-ccc-two-step.

Let $\alpha$ be a limit, and let $(p_\xi)_{\xi < \omega_1}$ be a family of conditions in $\mathbb{P}_\alpha$. We show that two of them are compatible. The supports are finite sets. By @lem:cnch-delta-system there are an uncountable $J \subseteq \omega_1$ and a finite set $R$ with
$$ \operatorname{supp}(p_\xi) \cap \operatorname{supp}(p_\eta) = R \quad \text{for all } \xi \ne \eta \text{ in } J . $$
Since $R$ is finite and $\alpha$ is a limit, there is a $\beta < \alpha$ with $R \subseteq \beta$. By the induction hypothesis $\mathbb{P}_\beta$ has the ccc. So there are $\xi \ne \eta$ in $J$ such that $p_\xi \restriction \beta$ and $p_\eta \restriction \beta$ are equal or compatible. By part 2 of @lem:itma-restriction the conditions $p_\xi$ and $p_\eta$ are compatible.
:::

@fig:itma-support shows the limit step. The proof is the same for each limit, of whatever cofinality. It is the place where we need finite supports.

::: figure fig:itma-support {fig=f9-itma-support width=0.95}
Four conditions of an iteration, one in each row, with their finite supports. The supports form a Δ-system. The root lies below $\beta$, and beyond $\beta$ no two supports meet. So two conditions are compatible as soon as their parts below $\beta$ are compatible.
:::

## A real appears early

At a limit step new sets can appear. The model $M[G_\omega]$ is in general larger than the union of the models $M[G_n]$. In fact finite support iterations of nontrivial posets add a new real at each limit step (@exr:itma-limit-cohen). If the length has a large cofinality, this does not harm the last step.

::: lemma lem:itma-reals-last-stage (Small sets appear early)
Let $\kappa$ be an uncountable regular cardinal in $M$. Let $\mathbb{P}_\kappa$ be a finite support iteration of length $\kappa$ that has the ccc in $M$, and let $G$ be generic on $\mathbb{P}_\kappa$ over $M$. Let $\mu < \kappa$ be an ordinal, and let $X \in M[G]$ be a subset of $\mu$. Then $X \in M[G_\alpha]$ for some $\alpha < \kappa$.
:::

::: proof
By @prop:fnam-nice-names $X$ is the value of a nice name. This is given by a sequence $(C_\xi)_{\xi < \mu}$ in $M$ of antichains, and
$$ X = \{\xi < \mu : G \cap C_\xi \ne \emptyset\} . $$ {#eq:itma-nice-value}
Work in $M$. Each $C_\xi$ is countable, and each condition in it has a finite support. So the union $S$ of all these supports has at most $\max(|\mu|, \aleph_0) < \kappa$ elements (@thm:crd-union-bound). Since $\kappa$ is regular, the set $S \subseteq \kappa$ is bounded by some $\alpha < \kappa$ (@lem:cof-bounded).

Let $p \in C_\xi$. The support of $p$ is contained in $\alpha$, so $p = i_{\alpha\kappa}(p \restriction \alpha)$. By part 4 of @lem:itma-restriction we have $p \in G$ if and only if $p \restriction \alpha \in G_\alpha$. So $X$ is the set of all $\xi < \mu$ such that $p \restriction \alpha \in G_\alpha$ for some $p \in C_\xi$. This set is in $M[G_\alpha]$.
:::

For $\mu = \omega$ this says that each real of the last model is in an earlier model. The same is true for codes of posets of size less than $\kappa$, and this is what the next section uses.

::: pitfall
The lemma is about *small* sets. The filter $G$ itself is a subset of $\mathbb{P}_\kappa$ and is in no $M[G_\alpha]$ if the posets are nontrivial.
:::

::: check chk:itma-iteration
1. In @ex:itma-cohen-iteration let $p$ be the condition for the partial function $\{((0, 3), 1), ((5, 0), 0), ((5, 2), 1)\}$. What are $\operatorname{supp}(p)$ and $p \restriction 5$?
2. Where does the proof of @thm:itma-ccc-iteration use that $\alpha$ is a limit?
3. Why is the lemma about small sets false for length $\omega$? Look at the place in the proof where $\kappa$ is regular and uncountable.
4. Let $p \in \mathbb{P}_\alpha$ with $\operatorname{supp}(p) \subseteq \beta$. Why is $p = i_{\beta\alpha}(p \restriction \beta)$?
:::
