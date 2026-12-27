---
title: Two sizes at one time
---

In a model of size $\aleph_1$ with two infinite classes, one class can be countable. Then an infinite definable set is smaller than the model. A theory with this property cannot be categorical in the size $\aleph_1$, because it also has a model in which all infinite definable sets are large. This section and the next one turn this remark into a proof for every uncountable size. The first step replaces "smaller" by a condition without sizes.

::: definition def:mcat-vaughtian-pair (Vaughtian pair)
Let $T$ be a complete theory. A **Vaughtian pair** of $T$ consists of models $\mathfrak{M} \preccurlyeq \mathfrak{N}$ of $T$ with $M \neq N$ such that for some $\mathcal{L}(M)$-formula $\varphi(x)$ in $n \geq 1$ variables the set $\varphi(\mathfrak{M})$ is infinite and $\varphi(\mathfrak{N}) = \varphi(\mathfrak{M})$.
:::

So the model grows from $\mathfrak{M}$ to $\mathfrak{N}$, and the infinite set defined by $\varphi$ gets no new element. A finite definable set never grows, since its number of elements is part of the theory of $\mathfrak{M}$ with names. This is why $\varphi(\mathfrak{M})$ must be infinite.

::: example ex:mcat-pair-classes (A pair for two classes)
Let $\mathfrak{M}$ be the countable model with two infinite classes $C_0$ and $C_1$, and let $\mathfrak{N}$ be $\mathfrak{M}$ with one new point $c$ in the class $C_1$. We show $\mathfrak{M} \preccurlyeq \mathfrak{N}$ by the test of Tarski and Vaught. If $\mathfrak{N} \models \psi(c, b)$ with $b$ in $M$, take $c' \in C_1$ that is not an entry of $b$. The transposition of $c$ and $c'$ is an automorphism of $\mathfrak{N}$ that fixes $b$, so $\mathfrak{N} \models \psi(c', b)$. Now let $a \in C_0$. The formula $x \mathrel{E} a$ defines $C_0$ in both models. So $\mathfrak{M} \preccurlyeq \mathfrak{N}$ is a Vaughtian pair, as in @fig:mcat-vaughtian.
:::

::: figure fig:mcat-vaughtian {fig=f8-mcat-vaughtian width=0.95}
On the left the pair of the example: the class $C_1$ gets the new point $c$, and the class $C_0$ stays the same. On the right a pair in general: $\mathfrak{N}$ is larger than $\mathfrak{M}$, but the infinite set defined by $\varphi$ lies inside $\mathfrak{M}$. The classes are infinite, and the picture shows five points of each.
:::

There is no such pair for $\operatorname{ACF}_0$. An infinite definable subset of $K^n$ has an infinite projection to some coordinate. This projection is cofinite in $K$, so it gets each new element of the field, and the set gets a new tuple.

::: theorem thm:mcat-two-cardinal (A large model with a countable infinite definable set)
Let $T$ be a complete theory with infinite models in a countable language that has a Vaughtian pair. Then there are a model $\mathfrak{K}$ of $T$ of size $\aleph_1$ and an $\mathcal{L}(K)$-formula $\varphi$ such that $\varphi(\mathfrak{K})$ is countably infinite.
:::

After a preparation the proof has four steps. We make the pair countable. We make both models homogeneous with the same types, so that they become isomorphic. Then we can put a copy of the pair on top of itself $\omega_1$ times.

::: proof
Let $\mathfrak{M} \preccurlyeq \mathfrak{N}$ be a Vaughtian pair with the formula $\varphi(x, a)$ and the finite tuple $a$ in $M$.

**Step 0: names for the parameters.** Add constants for the entries of $a$ to the language, and replace $T$ by $\operatorname{Th}(\mathfrak{M}_a)$. This theory is complete, the language is still countable, and $\mathfrak{M}_a \preccurlyeq \mathfrak{N}_a$ is a Vaughtian pair of it. So we may suppose that $\varphi(x)$ is an $\mathcal{L}$-formula. At the end we forget the names, and $a$ becomes a tuple of parameters in $\mathfrak{K}$.

**Step 1: a countable pair.** Let $\mathcal{L}_P$ be $\mathcal{L}$ with a new unary predicate $P$. Let $(\mathfrak{N}, M)$ be the $\mathcal{L}_P$-structure that expands $\mathfrak{N}$ by $P = M$. For an $\mathcal{L}$-formula $\psi$ let $\psi^P$ be the formula in which all quantifiers run over $P$. For $b$ in $M$ we have $(\mathfrak{N}, M) \models \psi^P(b)$ if and only if $\mathfrak{M} \models \psi(b)$. So the following facts are expressed by $\mathcal{L}_P$-sentences that are true in $(\mathfrak{N}, M)$:

- $P$ contains the constants and is closed under the functions of $\mathcal{L}$;
- $\forall y \in P \; (\psi^P(y) \leftrightarrow \psi(y))$ for each $\mathcal{L}$-formula $\psi(y)$, so $P$ is an elementary substructure;
- some element is not in $P$;
- each solution of $\varphi$ has all its entries in $P$, and $\varphi$ has at least $k$ solutions, for each $k \in \mathbb{N}$.

Let $\Sigma$ be the set of these sentences together with $T$. A model of $\Sigma$ is a Vaughtian pair of $T$ with the formula $\varphi$. By @thm:mstr-downward there is a countable elementary substructure $(\mathfrak{N}_0, M_0)$ of $(\mathfrak{N}, M)$, and it is a model of $\Sigma$.

**Step 2: homogeneous models with the same types.** We build a chain of countable $\mathcal{L}_P$-structures
$$ (\mathfrak{N}_0, M_0) \preccurlyeq (\mathfrak{N}_1, M_1) \preccurlyeq (\mathfrak{N}_2, M_2) \preccurlyeq \cdots . $$
Let $(\mathfrak{N}_i, M_i)$ be given. We write down countably many sets of formulas and show that each is a partial type in $(\mathfrak{N}_i, M_i)$.

1. For each tuple $b$ in $N_i$ the set of the formulas $\psi^P(x)$ with $\mathfrak{N}_i \models \psi(b)$, together with $P(x_j)$ for each entry $x_j$ of $x$. *Finitely many of them have a solution:* let $\psi$ be the conjunction of the finitely many formulas $\psi_k$. Then $\mathfrak{N}_i \models \exists x \, \psi$, so $\mathfrak{M}_i \models \exists x \, \psi$. A solution in $M_i$ satisfies the formulas $\psi_k^P$.
2. For all finite tuples $b, c$ in $M_i$ with the same type in $\mathfrak{M}_i$ and each $d \in M_i$ the set of the formulas $\psi^P(x, c)$ with $\mathfrak{M}_i \models \psi(d, b)$, together with $P(x)$. *Finitely many have a solution:* $\mathfrak{M}_i \models \exists x \, \psi(x, b)$ for their conjunction, and $b$ and $c$ have the same type. So $\mathfrak{M}_i \models \exists x \, \psi(x, c)$.
3. For all finite tuples $b, c$ in $N_i$ with the same type in $\mathfrak{N}_i$ and each $d \in N_i$ the set of the formulas $\psi(x, c)$ with $\mathfrak{N}_i \models \psi(d, b)$. Finitely many have a solution for the same reason.

There are countably many finite tuples, so these are countably many partial types. By part 2 of @prop:mtyp-realize a countable elementary extension $(\mathfrak{N}_{i+1}, M_{i+1})$ realizes all of them.

Let $(\mathfrak{N}', M')$ be the union of the chain. It is an elementary extension of each member (@thm:mstr-elementary-chain), so it is a countable model of $\Sigma$. Also $\mathfrak{M}_i \preccurlyeq \mathfrak{M}'$ and $\mathfrak{N}_i \preccurlyeq \mathfrak{N}'$ for each $i$.

*$\mathfrak{M}'$ is homogeneous.* Let $b, c$ be finite tuples in $M'$ with the same type, and let $d \in M'$. All these elements lie in some $M_i$. By item 2 some $e \in M_{i+1}$ has $\operatorname{tp}(e, c) = \operatorname{tp}(d, b)$. In the same way $\mathfrak{N}'$ is homogeneous, by item 3.

*The same types.* A tuple in $M'$ has the same type in $\mathfrak{M}'$ and in $\mathfrak{N}'$. A tuple $b$ in $N'$ lies in some $N_i$, and by item 1 a tuple in $M_{i+1}$ has the same type. So the same types are realized in both models, and $\mathfrak{M}' \cong \mathfrak{N}'$ by @prop:mtyp-homogeneous-unique.

**Step 3: a chain of length $\omega_1$.** We write $\mathfrak{M} \preccurlyeq \mathfrak{N}$ for the pair $\mathfrak{M}' \preccurlyeq \mathfrak{N}'$ of step 2. We build an elementary chain $(\mathfrak{M}_\alpha)_{\alpha < \omega_1}$ of $\mathcal{L}$-structures with $\mathfrak{M}_0 = \mathfrak{M}$ such that $\mathfrak{M}_\alpha \cong \mathfrak{M}$, $\varphi(\mathfrak{M}_\alpha) = \varphi(\mathfrak{M})$ and $M_\alpha \neq M_{\alpha + 1}$.

*Successor.* Let $g \colon \mathfrak{M} \to \mathfrak{M}_\alpha$ be an isomorphism. Add new elements to $M_\alpha$ in the place of the elements of $N \setminus M$. This gives a structure $\mathfrak{M}_{\alpha + 1} \succcurlyeq \mathfrak{M}_\alpha$ and an isomorphism $h \colon \mathfrak{N} \to \mathfrak{M}_{\alpha + 1}$ that extends $g$. Then $\mathfrak{M}_{\alpha + 1} \cong \mathfrak{N} \cong \mathfrak{M}$. Moreover $\varphi(\mathfrak{M}_{\alpha + 1}) = h(\varphi(\mathfrak{N})) = h(\varphi(\mathfrak{M})) = \varphi(\mathfrak{M}_\alpha)$.

*Limit.* Let $\lambda < \omega_1$ be a limit ordinal, and let $\mathfrak{M}_\lambda$ be the union of the $\mathfrak{M}_\alpha$ with $\alpha < \lambda$. It is countable, and it is an elementary extension of each $\mathfrak{M}_\alpha$. Each finite tuple in $M_\lambda$ lies in some $M_\alpha$, and $\mathfrak{M}_\alpha \cong \mathfrak{M}$ is homogeneous. So $\mathfrak{M}_\lambda$ is homogeneous, and it realizes the same types as $\mathfrak{M}$. By @prop:mtyp-homogeneous-unique $\mathfrak{M}_\lambda \cong \mathfrak{M}$. An element of $\varphi(\mathfrak{M}_\lambda)$ lies in some $\varphi(\mathfrak{M}_\alpha) = \varphi(\mathfrak{M})$.

**Step 4: the union.** Let $\mathfrak{K}$ be the union of the whole chain. It is a model of $T$. Each step adds an element, and each $M_\alpha$ is countable, so $\lvert K \rvert = \aleph_1$. And $\varphi(\mathfrak{K}) = \varphi(\mathfrak{M})$ is countable and infinite.
:::

@fig:mcat-two-cardinal shows the chain of step 3.

::: figure fig:mcat-two-cardinal {fig=f8-mcat-two-cardinal width=0.95}
The chain of length $\omega_1$. Each step puts a copy of the pair on top of the last model, and each model of the chain is isomorphic to the first one. At a limit ordinal the union is again isomorphic to it. The set of $\varphi$ is the same in all of them. The picture leaves out most of the ordinals between $\omega$ and $\omega_1$.
:::

The proof does not use that $T$ is ω-stable. The limit steps are the reason for step 2: a union of countable homogeneous models with fixed types is again the same model. This lets the chain go on after $\omega$. After $\omega_1$ steps the models are no longer countable, and the argument ends. For larger sizes we need a different idea.

::: check chk:mcat-vaughtian

1. Let $\mathfrak{M}$ be a model with $\varphi(\mathfrak{M})$ finite. Why is $\varphi(\mathfrak{N}) = \varphi(\mathfrak{M})$ for each $\mathfrak{N} \succcurlyeq \mathfrak{M}$?
2. Give a Vaughtian pair for the theory of an equivalence relation with infinitely many classes, all infinite.
3. Which item of step 2 makes $\mathfrak{M}'$ and $\mathfrak{N}'$ realize the same types?
4. Why does the chain of step 3 not go on to a model of size $\aleph_2$?
:::
