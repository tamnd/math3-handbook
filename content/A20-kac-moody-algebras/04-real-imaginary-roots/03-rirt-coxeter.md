---
title: A presentation
---

The proofs of A9 for the length and the presentation of a finite Weyl group need one property of roots: the exchange condition. We prove it for $W$, and the presentation follows.

## Coroots of real roots

::: lemma lem:rirt-coroot (Coroots move with roots) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Let $u \in W$ with $u(\alpha_i) = \alpha_j$. Then $u(\alpha_i^\vee) = \alpha_j^\vee$, and $ur_iu^{-1} = r_j$.
:::

::: proof
Let $\sigma$ be an automorphism of $\mathfrak{g}$ for $u$ as in @thm:rirt-weyl-roots. It maps $\mathfrak{g}_{\pm\alpha_i}$ onto $\mathfrak{g}_{\pm\alpha_j}$, and these spaces are $\mathbb{C}e_i$, $\mathbb{C}f_i$, $\mathbb{C}e_j$, $\mathbb{C}f_j$. So $\sigma(e_i) = ce_j$ and $\sigma(f_i) = c'f_j$ for some numbers $c, c'$. Then $u(\alpha_i^\vee) = \sigma([e_i, f_i]) = cc'\alpha_j^\vee$. By @eq:rirt-pairing, $\langle \alpha_j, u(\alpha_i^\vee) \rangle = \langle u^{-1}\alpha_j, \alpha_i^\vee \rangle = 2$, while $\langle \alpha_j, \alpha_j^\vee \rangle = 2$. So $cc' = 1$. Finally $ur_iu^{-1}(\lambda) = \lambda - \langle u^{-1}\lambda, \alpha_i^\vee \rangle u\alpha_i = \lambda - \langle \lambda, \alpha_j^\vee \rangle \alpha_j$.
:::

Let $\alpha = w(\alpha_i)$ be a real root. If also $\alpha = w'(\alpha_j)$, then $u = w'^{-1}w$ maps $\alpha_i$ to $\alpha_j$, so $w(\alpha_i^\vee) = w'(\alpha_j^\vee)$. So the *coroot* $\alpha^\vee = w(\alpha_i^\vee)$ depends only on $\alpha$. The same computation as in the proof shows that $r_\alpha = wr_iw^{-1} \in W$ is $r_\alpha(\lambda) = \lambda - \langle \lambda, \alpha^\vee \rangle \alpha$.

## Length and the exchange condition

The [[weyl-group-length|length]] $\ell(w)$ is the smallest $k$ such that $w$ is a product of $k$ simple reflections. A word $(i_1, \dots, i_k)$ with product $w$ and $k = \ell(w)$ is a *shortest word* of $w$. Since $\det r_i = -1$, we get $\ell(wr_j) = \ell(w) \pm 1$, as in A9. For $w \in W$ put
$$ N(w) = \{\alpha \in \Delta_+ : w\alpha \in \Delta_-\} . $$ {#eq:rirt-inversions}

::: proposition prop:rirt-length (Exchange condition and length) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Let $w = r_{i_1}\cdots r_{i_k}$.

1. If $w\alpha_j \in \Delta_-$, then $wr_j$ is the product of the word $(i_1, \dots, i_k)$ with one letter omitted.
2. $N(w)$ is a set of $\ell(w)$ real roots.
3. $\ell(wr_j) = \ell(w) + 1$ if $w\alpha_j \in \Delta_+$, and $\ell(wr_j) = \ell(w) - 1$ if $w\alpha_j \in \Delta_-$.
4. If $w\alpha_i \in \Delta_+$ for all $i$, then $w = 1$. So $W$ acts faithfully on $Q$.
:::

::: proof
1. Put $\beta_k = \alpha_j$ and $\beta_{a-1} = r_{i_a}\beta_a$. Then $\beta_k$ is positive and $\beta_0 = w\alpha_j$ is negative, so for some $a$ the root $\beta_a$ is positive and $r_{i_a}\beta_a$ is negative. By @lem:rirt-simple-permutes, $\beta_a = \alpha_{i_a}$. Let $u = r_{i_{a+1}}\cdots r_{i_k}$. Then $u\alpha_j = \alpha_{i_a}$, so $r_{i_a}u = ur_j$ by @lem:rirt-coroot, and
$$ wr_j = r_{i_1}\cdots r_{i_{a-1}}\,(r_{i_a}u)\,r_j = r_{i_1}\cdots r_{i_{a-1}}\,u . $$

2. For $\alpha \in \Delta_+ \setminus \{\alpha_j\}$ we have $wr_j(\alpha) = w(r_j\alpha)$ with $r_j\alpha \in \Delta_+ \setminus \{\alpha_j\}$, by @lem:rirt-simple-permutes. And $wr_j(\alpha_j) = -w\alpha_j$. So $N(wr_j) = r_jN(w) \cup \{\alpha_j\}$ if $w\alpha_j \in \Delta_+$, and $N(wr_j) = r_j(N(w) \setminus \{\alpha_j\})$ otherwise. Since $N(1) = \emptyset$, induction on the number of letters shows that $N(w)$ is a finite set of real roots, with at most $k$ elements. Let $(i_1, \dots, i_k)$ be a shortest word, and $w_b = r_{i_1}\cdots r_{i_b}$. If $|N(w)| < k$, then $|N(w_b)|$ goes down at some step, so $w_{b-1}\alpha_{i_b} \in \Delta_-$. By part 1, $w_b$ is a product of $b - 2$ letters, and $w$ of $k - 2$ letters. This contradicts $k = \ell(w)$.

3. This follows from part 2 and the two formulas for $N(wr_j)$.

4. If $w \neq 1$, let $j$ be the last letter of a shortest word. Then $\ell(wr_j) < \ell(w)$, so $w\alpha_j \in \Delta_-$ by part 3. An element that fixes each $\alpha_i$ is therefore $1$.
:::

Since $\ell(w^{-1}) = \ell(w)$, part 2 says that $\ell(w)$ is also the number of positive real roots that $w^{-1}$ makes negative. Part 2 also says that $W$ never makes a positive imaginary root negative. So $W$ maps $\Delta^{\mathrm{im}}_+$ onto itself.

## Two reflections

Let $i \neq j$ and $p = a_{ij}a_{ji}$, an integer $\ge 0$. On the plane $U$ spanned by $\alpha_i$ and $\alpha_j$,
$$ r_ir_j(\alpha_i) = (p - 1)\alpha_i - a_{ji}\alpha_j, \qquad r_ir_j(\alpha_j) = a_{ij}\alpha_i - \alpha_j . $$
This matrix has the trace $p - 2$ and the determinant $1$. For $p = 0$ it is $-1$. For $p = 1, 2, 3$ its eigenvalues are $e^{\pm i\varphi}$ with $2\cos\varphi = p - 2$, so $\varphi = 2\pi/3, \pi/2, \pi/3$, and it has the order $3, 4, 6$. For $p = 4$ both eigenvalues are $1$, but the matrix is not $1$ since $a_{ij} \neq 0$; so it has infinite order. For $p > 4$ it has a real eigenvalue greater than $1$, and again infinite order.

Both reflections fix the space $U'$ of the $\lambda$ with $\langle \lambda, \alpha_i^\vee \rangle = \langle \lambda, \alpha_j^\vee \rangle = 0$, which has codimension $2$. An element $x\alpha_i + y\alpha_j$ of $U'$ satisfies $2x + a_{ij}y = 0$ and $a_{ji}x + 2y = 0$, a system with the determinant $4 - p$. So for $p \neq 4$ we have $\mathfrak{h}^* = U \oplus U'$, and the order of $r_ir_j$ on $\mathfrak{h}^*$ is its order on $U$. For $p \ge 4$ the order on $U$ is already infinite. Let $m_{ij}$ be the order of $r_ir_j$, and $m_{ii} = 1$:

| $a_{ij}a_{ji}$ | $0$ | $1$ | $2$ | $3$ | $\ge 4$ |
| --- | --- | --- | --- | --- | --- |
| $m_{ij}$ | $2$ | $3$ | $4$ | $6$ | $\infty$ |

## The presentation

::: theorem thm:rirt-coxeter (A presentation of $W$) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
The Weyl group $W$ of a generalized Cartan matrix has the presentation
$$ W \cong \langle x_1, \dots, x_n \mid (x_ix_j)^{m_{ij}} \text{ for } i \le j \text{ with } m_{ij} < \infty \rangle , $$
with $x_i$ corresponding to $r_i$, and with the $m_{ij}$ of the table. For $m_{ij} = \infty$ there is no relation.
:::

The plan of the proof has four lines.

1. The relations hold in $W$, by the table.
2. So the group $G$ of the presentation maps onto $W$.
3. A9 proves injectivity for a finite Weyl group with the exchange condition only.
4. We check that its three steps work with @prop:rirt-length, also when some $m_{ij} = \infty$.

::: proof
Let $G$ be the group of the presentation (@def:pres-presentation). By von Dyck's theorem (@thm:pres-dyck) there is a homomorphism $\varphi : G \to W$ with $\varphi(x_i) = r_i$, and it is onto. The proof of @thm:wgrp-presentation shows that $\varphi$ is injective. It uses two facts about $W$: the exchange property, which is part 1 of @prop:rirt-length, and the rule that $\ell(wr_j) < \ell(w)$ exactly when $w\alpha_j$ is negative, which is part 3. It uses the root system nowhere else. At the end of its step 1 there are two alternating words in $i$ and $j$ with $k$ letters and the same product. Then $(r_ir_j)^k = 1$, so $m_{ij}$ is finite, and the argument there gives $k = m_{ij}$ and a relation of $G$. Steps 2 and 3 apply unchanged.
:::

A group with a presentation of this form is called a Coxeter group, and the volume G25 treats such groups.

::: example ex:rirt-dihedral (The infinite dihedral group)
For $A_1^{(1)}$ we have $a_{01}a_{10} = 4$, so $W = \langle x_0, x_1 \mid x_0^2, x_1^2 \rangle$, the infinite dihedral group. Put $t = r_0r_1$. By @eq:rirt-a11-reflections, $t(x, y) = (3x - 2y, 2x - y)$, so $t(\pm\alpha_1 + n\delta) = \pm\alpha_1 + (n \mp 2)\delta$. The positive real roots are $\alpha_1 + n\delta$ with $n \ge 0$ and $-\alpha_1 + n\delta$ with $n \ge 1$. Of these, $t$ makes exactly $\alpha_1$ and $\alpha_1 + \delta$ negative, so $N(t)$ has two elements and $\ell(t) = 2$. Every element is $t^k$ or $t^kr_0$, and $t^k \neq 1$ for $k \neq 0$. On the roots, $t$ acts like a translation by $-2\delta$ on one line and by $2\delta$ on the other. Section 4.8 shows that $t$ is the translation $t_{\alpha_1}$ of the affine Weyl group.
:::

::: check chk:rirt-coxeter
1. Find $m_{12}$ for $(2, -3; -3, 2)$ and for $(2, -1; -3, 2)$.
2. For $(2, -1; -1, 2)$, compute $N(r_1r_2)$.
:::
