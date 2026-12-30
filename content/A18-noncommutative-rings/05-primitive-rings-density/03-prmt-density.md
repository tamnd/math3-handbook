---
title: The density theorem
---

A ring moves any finite list of vectors of a simple module that are independent over its division ring to any other list. The proof finds elements that kill a subspace and not a given vector.

In this section $V$ is a simple left $R$-module and $D$ is its division ring, acting on the right as in @eq:prmt-right-action. A subspace is a $D$-subspace of $V$. For a subspace $W$ the left ideal $\operatorname{Ann}(W)$ kills $W$. The lemma says that it kills no vector outside $W$, when $W$ has finite dimension.

::: lemma lem:prmt-annihilator (Annihilators of subspaces) {lean="none: Mathlib has jacobson_density but no lemma on annihilators of subspaces over the endomorphism ring"}
Let $W$ be a subspace of $V$ of finite dimension over $D$, and let $v \in V$ with $v \notin W$. Then there is $r \in \operatorname{Ann}(W)$ with $rv \neq 0$.
:::

::: proof
We use induction on $\dim W$. If $W = 0$, then $v \neq 0$, and $r = 1$ works.

Let $\dim W = m \geq 1$, and write $W = W' + wD$ with $\dim W' = m - 1$ and $w \notin W'$. The induction hypothesis holds for $W'$ and every vector outside $W'$. Let $I = \operatorname{Ann}(W')$. Suppose that $rv = 0$ for every $r \in \operatorname{Ann}(W)$. We derive a contradiction.

The hypothesis for $W'$ and $w$ gives $r \in I$ with $rw \neq 0$. So $Iw$ is a nonzero submodule of $V$, since $I$ is a left ideal, and $Iw = V$. We define $\varphi : V \to V$ by
$$ \varphi(rw) = rv \qquad (r \in I) . $$
This is well defined. If $r, r' \in I$ and $rw = r'w$, then $r - r'$ kills $W'$ and $w$, so it kills $W$. By our assumption $(r - r')v = 0$, so $rv = r'v$. The map $\varphi$ is additive, and for $s \in R$ we have $sr \in I$ and $\varphi(s \cdot rw) = \varphi((sr)w) = srv = s \, \varphi(rw)$. So $\varphi$ is $R$-linear, and $\varphi$ is an element $d$ of $D$ with $\varphi(u) = ud$. For $r \in I$ this gives
$$ rv = \varphi(rw) = (rw)d = r(wd) , \qquad \text{so} \qquad r(v - wd) = 0 . $$
So every element of $\operatorname{Ann}(W')$ kills $v - wd$. By the hypothesis for $W'$ and the vector $v - wd$, this forces $v - wd \in W'$. Then $v \in W' + wD = W$, a contradiction.
:::

@fig:prmt-density shows the induction step.

::: figure fig:prmt-density {fig=a18-prmt-density width=0.9}
The step of the proof of @lem:prmt-annihilator. The subspace $W = W' + wD$ and a vector $v$ outside it. The left ideal $I = \operatorname{Ann}(W')$ moves $w$ to every vector of $V$. If $I$ sent $v$ along with $w$, the rule $rw \mapsto rv$ would be an element $d$ of $D$, and $v - wd$ would lie in $W'$.
:::

::: theorem thm:prmt-density (Jacobson's density theorem) {lean="none: Mathlib's jacobson_density is a form of this theorem for semisimple modules; the chapter uses the right action of D, which has no Mathlib name"}
Let $V$ be a simple left $R$-module with division ring $D$. Let $v_1, \dots, v_n \in V$ be linearly independent over $D$, and let $w_1, \dots, w_n \in V$. Then there is $r \in R$ with $r v_i = w_i$ for $i = 1, \dots, n$.
:::

This is the **Jacobson density theorem**.

::: proof
Fix $i$. Let $W_i$ be the span of the $v_j$ with $j \neq i$. It has finite dimension, and $v_i \notin W_i$, since the $v_j$ are independent. By @lem:prmt-annihilator there is $r_i \in \operatorname{Ann}(W_i)$ with $r_i v_i \neq 0$. As $V$ is simple, $R r_i v_i = V$, so there is $s_i \in R$ with $s_i r_i v_i = w_i$. Let $r = \sum_i s_i r_i$. For each $j$, the terms with $i \neq j$ kill $v_j$, since $v_j \in W_i$. So
$$ r v_j = \sum_i s_i r_i v_j = s_j r_j v_j = w_j . $$
:::

In terms of the module $V^n$ the theorem says this: if $v_1, \dots, v_n$ are independent over $D$, then the element $(v_1, \dots, v_n)$ generates the left $R$-module $V^n$.

The name comes from a topology. Give $\operatorname{End}(V_D)$ the topology in which each basic neighborhood of $T$ is the set of the maps that agree with $T$ on a given finite set. A map $T$ is fixed on a subspace $W$ of finite dimension by its values on a basis of $W$. So the theorem says that the image $\rho(R)$ meets every neighborhood of every $T$, that is, $\rho(R)$ is dense in $\operatorname{End}(V_D)$.

Independence over $D$ is the right condition. Let $R = \mathbb{C}$ and $V = \mathbb{C}$. Then $D = \mathbb{C}$. The vectors $1$ and $i$ are independent over $\mathbb{R}$, but no $r \in \mathbb{C}$ has $r \cdot 1 = 1$ and $r \cdot i = 0$.

::: example ex:prmt-density-matrices (Density for two by two matrices)
Let $R = M_2(\mathbb{Q})$ and $V = \mathbb{Q}^2$, with $D = \mathbb{Q}$ by @ex:prmt-matrix. Let $v_1 = (1, 1)^{\mathsf{T}}$, $v_2 = (1, -1)^{\mathsf{T}}$, $w_1 = e_1$ and $w_2 = 0$. We follow the proof. The annihilator of $v_2$ is the set of matrices whose rows are multiples of $(1, 1)$. We take
$$ r_1 = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix} , \qquad r_1 v_1 = \begin{pmatrix} 2 \\ 0 \end{pmatrix} , \qquad s_1 = \tfrac12 I . $$
Since $w_2 = 0$ we may take $s_2 = 0$. So $r = \frac12 r_1$ has $r v_1 = e_1$ and $r v_2 = 0$. With matrices, $r$ is the product of the matrix with columns $w_1, w_2$ and the inverse of the matrix with columns $v_1, v_2$.
:::

For $R = M_n(D)$ and a basis $v_1, \dots, v_n$ of $D^n$, the theorem says that every $D$-linear map of $D^n$ is the action of some matrix. This is @eq:prmt-end-matrices again.

::: check chk:prmt-density

1. In @ex:prmt-density-matrices, find $r$ with $r v_1 = 0$ and $r v_2 = e_1$.
2. Let $V$ be simple and $v \neq 0$. Which case of the theorem is the equality $Rv = V$?
3. Let $R = \mathbb{H}$, the quaternions, and $V = \mathbb{H}$. What is $D$? Is there $r$ with $r \cdot 1 = 1$ and $r \cdot i = j$?
:::
