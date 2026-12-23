---
title: Sigma-n and Pi-n relations
---

A c.e. set has the form $\{ x : \exists y \, R(x, y) \}$ with $R$ decidable. The totality set needs $\forall x \, \exists s$ in front of Kleene's predicate $T$ (@def:murec-t-predicate).

::: definition def:ahier-sigma-n ($\Sigma_n$ and $\Pi_n$ relations)
Let $n \ge 1$. A relation $R \subseteq \mathbb{N}^k$ is a **$\Sigma_n$ relation** if there is a decidable relation $D \subseteq \mathbb{N}^{k + n}$ with
$$ R(x) \iff \exists y_1 \, \forall y_2 \, \exists y_3 \cdots \mathsf{Q} y_n \; D(x, y_1, \dots, y_n) $$
for all $x \in \mathbb{N}^k$. Here the $n$ quantifiers alternate, and $\mathsf{Q}$ is $\exists$ for odd $n$ and $\forall$ for even $n$. A **$\Pi_n$ relation** is one of the same form with the quantifiers starting with $\forall$. A **$\Delta_n$ relation** is one that is both $\Sigma_n$ and $\Pi_n$. A set $A \subseteq \mathbb{N}$ is an **arithmetical set** if it is $\Sigma_n$ for some $n$.
:::

::: lean def:ahier-sigma-n
:::

The classes $\Sigma_n$, $\Pi_n$ and $\Delta_n$ form the **arithmetical hierarchy** (@fig:ahier-opening). Pushing $\neg$ through the quantifiers shows that complements of $\Sigma_n$ relations are $\Pi_n$. A quantifier on a new variable, at the end or at the front, shows $\Sigma_n \cup \Pi_n \subseteq \Delta_{n + 1}$.

The $\Sigma_1$ sets are the c.e. sets (@thm:cenum-equivalent-forms), and the $\Delta_1$ sets are the decidable sets (@thm:cenum-complement). The same holds on $\mathbb{N}^k$ via the pairing function (@alg:rgm-pair). A $\Sigma_0$ or $\Pi_0$ relation means a decidable relation.

## Contraction

::: proposition prop:ahier-contraction (Contraction)
1. If $D$ is decidable, then $\exists y \, \exists z \, D(x, y, z) \iff \exists w \, D(x, \pi_1(w), \pi_2(w))$ and $\forall y \, \forall z \, D(x, y, z) \iff \forall w \, D(x, \pi_1(w), \pi_2(w))$, with decidable matrices. So $n$ alternating blocks of like quantifiers in front of a decidable relation define a $\Sigma_n$ relation when the first block is $\exists$, and a $\Pi_n$ relation when it is $\forall$.
2. A relation is $\Sigma_n$ if and only if it is defined in $\mathfrak{N}$ by a formula with $n$ alternating blocks of unbounded quantifiers, the first block $\exists$, in front of a bounded formula (@def:pa-delta-zero). The same holds for $\Pi_n$ with the first block $\forall$.
:::

::: proof
Part 1: $(y, z)$ runs through $\mathbb{N}^2$ exactly when $w = \pi(y, z)$ runs through $\mathbb{N}$, and $\pi_1$ and $\pi_2$ are computable.

Part 2, from right to left: a bounded formula defines a decidable relation (@alg:pa-delta-zero), and part 1 merges each block. From left to right: let $R(x) \iff \exists y_1 \cdots \mathsf{Q} y_n \, D(x, y)$ with $D$ decidable. Then $D$ and $\neg D$ are c.e., so by @thm:ginc-ce-sigma-one there are bounded $\theta$ and $\theta'$ and blocks $u = (u_1, \dots, u_m)$ and $v = (v_1, \dots, v_l)$ with
$$ D(x, y) \iff \mathfrak{N} \models \exists u_1 \cdots \exists u_m \, \theta(x, y, u) \iff \mathfrak{N} \models \forall v_1 \cdots \forall v_l \, \neg \theta'(x, y, v). $$
If $\mathsf{Q}$ is $\exists$, put the $\exists u$ block with $\theta$ in place of $D$; if $\mathsf{Q}$ is $\forall$, put the $\forall v$ block with $\neg \theta'$. The new block joins the last block, and the formula has $n$ blocks. For $\Pi_n$ the proof is the same.
:::

::: lean prop:ahier-contraction
:::

Inside a formula, the bounded formula $z + z = (x + y) \cdot S(x + y) + (y + y)$ says $z = \pi(x, y)$, and it contracts a block (@fig:ahier-prefixes).

::: algorithm alg:ahier-classify (Level of a prenex formula)
Input: a formula $\varphi$ of $\mathcal{L}_A$. Output: its level, or "not of the form".

1. Strip unbounded quantifiers from the front until the rest is bounded. If a connective comes first, output "not of the form".
2. If none was stripped, output $\Delta_0$. Otherwise count the blocks, $n$ say, and output $\Sigma_n$ if the first is $\exists$ and $\Pi_n$ if it is $\forall$.
:::

```go file=examples/F5/hier/classify.go region=classify
qs, _, err := Prefix(f)
if err != nil || len(qs) == 0 {
    return Level{}, err
}
l := Level{Sigma: qs[0].Kind == fol.Ex, N: 1}
for i := 1; i < len(qs); i++ {
    if qs[i].Kind != qs[i-1].Kind {
        l.N++ // a new block starts here
    }
}
return l, nil
```

The level is only an upper bound: `Classify` places $\forall y \, \exists z \, (y < z \wedge x = x)$, which defines $\mathbb{N}$, at $\Pi_2$.

::: figure fig:ahier-prefixes {fig=f5-ahier-prefixes width=1.0}
Each block of like quantifiers is one box. The prefix $\exists \exists \forall \forall \exists$ has $3$ blocks and is $\Sigma_3$.
:::

## Closure

::: theorem thm:ahier-closure (Closure)
Let $n \ge 1$.

1. If $R \subseteq \mathbb{N}^j$ is $\Sigma_n$ and $f \colon \mathbb{N}^k \to \mathbb{N}^j$ is total computable, then $\{ x : R(f(x)) \}$ is $\Sigma_n$. So $A \le_m B \in \Sigma_n$ implies $A \in \Sigma_n$.
2. $\Sigma_n$ is closed under $\wedge$, $\vee$, $\exists y$ and the bounded quantifiers $\forall y < z$ and $\exists y < z$.
3. $\Pi_n$ is closed under $\wedge$, $\vee$, $\forall y$ and the bounded quantifiers, and $\Delta_n$ under $\wedge$, $\vee$, $\neg$ and the bounded quantifiers.
:::

::: proof
Part 1: $D(f(x), y)$ is decidable.

Part 2, for $\wedge$ and $\vee$: with distinct bound variables, $(\exists y_1 \forall y_2 \cdots D) \wedge (\exists u_1 \forall u_2 \cdots D')$ is equivalent to $\exists y_1 \, \exists u_1 \, \forall y_2 \, \forall u_2 \cdots (D \wedge D')$, and @prop:ahier-contraction merges the pairs. An $\exists y$ in front joins the first block.

For the bounded quantifiers we prove, by induction on $n \ge 0$, that $\Sigma_n$ and $\Pi_n$ are closed under $\forall y < z$ and $\exists y < z$. For $n = 0$ a program checks the $z$ cases. Let $n \ge 1$. A $\Sigma_n$ relation has the form $\exists v \, P$ with $P$ in $\Pi_{n - 1}$. Then
$$ \forall y < z \, \exists v \, P(x, y, v) \iff \exists s \, \forall y < z \, P(x, y, \operatorname{entry}(s, y + 1)). $$
From left to right, code the witnesses $v_0, \dots, v_{z - 1}$ as one sequence $s$ (@thm:rgm-sequence-coding). The relation $P(x, y, \operatorname{entry}(s, y + 1))$ is $\Pi_{n - 1}$ by part 1 and complements (directly when $n = 1$), and so is its $\forall y < z$ by the induction hypothesis. Also $\exists y < z \, \exists v \, P \iff \exists v \, \exists y < z \, P$, which is $\Sigma_n$ by the induction hypothesis for $\Pi_{n - 1}$. The case of $\Pi_n$ is the dual one, by complements.

Part 3 follows from part 2 by complements.
:::

::: lean thm:ahier-closure
:::

::: check chk:ahier-classes
1. What level does @alg:ahier-classify give $\forall x \, \forall y \, \exists z \, \exists w \, (x + y < z \cdot w)$?
2. Is $\{ e : W_e \ne \emptyset \}$ a $\Sigma_1$ set? Write the quantifiers.
3. Why does the proof of @thm:ahier-closure need the sequence $s$ for $\forall y < z \, \exists v$?
:::
