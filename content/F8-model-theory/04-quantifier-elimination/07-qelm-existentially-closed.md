---
title: Models with all possible solutions
---

The equation $y^2 = 2$ has no solution in $\mathbb{Q}$, but it has one in a larger field. Algebraists enlarge a field until each such equation is solved. This section does the same for the models of any inductive theory.

## Orders with gaps

Recall that a model $\mathfrak{M}$ of $T$ is existentially closed if each primitive formula with parameters in $M$ that is true in some larger model of $T$ is already true in $\mathfrak{M}$ (@def:qelm-existentially-closed). This depends on $T$: only the models of $T$ count as larger structures.

::: example ex:qelm-existential-orders (Existentially closed orders)
Let $T$ be the theory of linear orders. *The existentially closed linear orders are exactly the dense linear orders without endpoints.*

Let $\mathfrak{M}$ be existentially closed. Suppose that $a < b$ in $M$ have no point between them. We can add a point $c$ and put it above $a$ and all points below $a$, and below $b$ and all points above $b$. The result is a linear order in which $\exists y \, (a < y \wedge y < b)$ is true, but it is false in $\mathfrak{M}$, a contradiction. In the same way $\mathfrak{M}$ has no last and no first point, since we can add a point at each end.

Conversely let $\mathfrak{M}$ be dense without endpoints, let $\mathfrak{N} \supseteq \mathfrak{M}$ be a linear order and $\mathfrak{N} \models \varphi(a)$ with a primitive formula $\varphi$ and $a$ in $M$. The lexicographic order $\mathfrak{N}' = N \times \mathbb{Q}$ is dense without endpoints, and it contains $\mathfrak{N}$ as the points $(b, 0)$. An existential formula passes to the larger structure, so $\mathfrak{N}' \models \varphi(a)$. Since $\operatorname{DLO}$ is model complete, $\mathfrak{M} \preccurlyeq \mathfrak{N}'$, and $\mathfrak{M} \models \varphi(a)$.
:::

@fig:qelm-existential shows the first half of the example.

::: figure fig:qelm-existential {fig=f8-qelm-existential width=0.95}
Above: the order $[0, 1] \cup [2, 3]$ with the order of the real numbers. It has a gap between $1$ and $2$, and two endpoints. Below: a larger order with a point $c$ in the gap, a point before $0$ and a point after $3$. Three primitive formulas are false above and true below. The picture leaves out that the larger order has gaps again.
:::

One step is not enough: the new point $c$ makes new gaps. We need a chain.

The other running examples behave in the same way. The existentially closed sets are the infinite sets. For the theory of all vector spaces over $K$ they are the infinite spaces. An existentially closed field is algebraically closed (@exr:qelm-fields), and Chapter 5 proves the converse.

## The construction

::: theorem thm:qelm-existentially-closed (Existentially closed extensions)
Let $T$ be an inductive $\mathcal{L}$-theory and $\mathfrak{M}$ a model of $T$. Then there is an existentially closed model $\mathfrak{N}$ of $T$ with $\mathfrak{M} \subseteq \mathfrak{N}$ and $\lvert N \rvert \leq \lvert M \rvert + \lvert \mathcal{L} \rvert$.
:::

::: proof
Let $\kappa = \lvert M \rvert + \lvert \mathcal{L} \rvert$. This is an infinite cardinal. The proof has two steps. The first step solves all systems with parameters in $M$, and the second step repeats this.

*Step 1. There is a model $\mathfrak{M}' \supseteq \mathfrak{M}$ of $T$ of size at most $\kappa$ with the following property. If a primitive formula $\varphi(a)$ with $a$ in $M$ is true in some model of $T$ that extends $\mathfrak{M}'$, then it is true in $\mathfrak{M}'$.*

There are at most $\kappa$ pairs of a primitive formula and a tuple in $M$. Write them as a list $(\varphi_\alpha, a_\alpha)$ with $\alpha < \lambda$ for an ordinal $\lambda \leq \kappa$. We define models $\mathfrak{M}_\alpha$ of $T$ of size at most $\kappa$ for $\alpha \leq \lambda$, with $\mathfrak{M}_\alpha \subseteq \mathfrak{M}_\beta$ for $\alpha < \beta$.

- $\mathfrak{M}_0 = \mathfrak{M}$.
- If $\varphi_\alpha(a_\alpha)$ is true in some model $\mathfrak{K} \supseteq \mathfrak{M}_\alpha$ of $T$, choose one. If $\lvert K \rvert > \kappa$, replace $\mathfrak{K}$ by an elementary substructure of size $\kappa$ that contains $M_\alpha$ (@thm:mstr-downward). Let $\mathfrak{M}_{\alpha + 1} = \mathfrak{K}$. If there is no such model, let $\mathfrak{M}_{\alpha + 1} = \mathfrak{M}_\alpha$.
- For a limit ordinal $\beta \leq \lambda$ let $\mathfrak{M}_\beta$ be the union of the $\mathfrak{M}_\alpha$ with $\alpha < \beta$. It is a model of $T$ by @thm:cpct-chang-los-suszko, since $T$ is inductive. Its size is at most $\kappa \cdot \kappa = \kappa$.

Let $\mathfrak{M}' = \mathfrak{M}_\lambda$. Suppose that $\varphi_\alpha(a_\alpha)$ is true in a model $\mathfrak{K}' \supseteq \mathfrak{M}'$ of $T$. Since $\mathfrak{K}' \supseteq \mathfrak{M}_\alpha$, we took the first case at $\alpha$, and $\mathfrak{M}_{\alpha + 1} \models \varphi_\alpha(a_\alpha)$. A primitive formula stays true in larger structures, so $\mathfrak{M}' \models \varphi_\alpha(a_\alpha)$.

*Step 2.* Let $\mathfrak{N}_0 = \mathfrak{M}$, and let $\mathfrak{N}_{i + 1}$ be the structure $(\mathfrak{N}_i)'$ of Step 1 for $i \in \mathbb{N}$. Let $\mathfrak{N}$ be the union of this chain. It is a model of $T$, again since $T$ is inductive, and its size is at most $\aleph_0 \cdot \kappa = \kappa$. Let $\varphi(a)$ be a primitive formula with $a$ in $N$ that is true in a model $\mathfrak{K} \supseteq \mathfrak{N}$ of $T$. The tuple $a$ is finite, so it lies in some $N_i$. We have $\mathfrak{K} \supseteq \mathfrak{N}_{i + 1}$, and so $\mathfrak{N}_{i + 1} \models \varphi(a)$ by Step 1. Hence $\mathfrak{N} \models \varphi(a)$.
:::

The proof uses the axiom of choice, for the lists and for the models $\mathfrak{K}$. The result need not be unique. For example, $\mathbb{Z}$ with its order lies in $\mathbb{Q}$ and in $\mathbb{R}$, and both orders are existentially closed.

::: example ex:qelm-no-closed-model (A theory that is not inductive)
Let $T$ be the theory of the discrete linear orders without endpoints: each point has a next one and a previous one. Let $\mathfrak{M}$ be a model, and let $b$ be the next point after $a$. In $M \times \{0, 1\}$ with the lexicographic order each point again has two neighbors. We identify $m \in M$ with $(m, 0)$. The larger model has the point $(a, 1)$ between $a$ and $b$, and so $\exists y \, (a < y \wedge y < b)$ becomes true. So no model of $T$ is existentially closed. The theorem does not apply, since $T$ is not inductive (@ex:cpct-discrete).
:::

An existentially closed model satisfies more than the axioms of $T$. The next section asks if we can write down the rest.

::: check chk:qelm-existentially-closed

1. Show that an existentially closed linear order is infinite, without the result of @ex:qelm-existential-orders.
2. Let $T$ be model complete. What are the existentially closed models of $T$?
3. Which vector spaces over $\mathbb{F}_2$ are existentially closed for the theory of vector spaces over $\mathbb{F}_2$ with at most $8$ elements?
:::
