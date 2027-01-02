---
title: "$n$-permutable varieties"
---

Let $\theta$ and $\varphi$ be relations on a set, and let $n \geq 1$. Let $\theta \circ_n \varphi$ be the product of $n$ factors that alternate between $\theta$ and $\varphi$, starting with $\theta$. So $\theta \circ_1 \varphi = \theta$, $\theta \circ_2 \varphi = \theta \circ \varphi$ and $\theta \circ_3 \varphi = \theta \circ \varphi \circ \theta$. In other words, $(a, c) \in \theta \circ_n \varphi$ when there are elements $a = a_0, a_1, \dots, a_n = c$ with
$$ a_j \mathrel{\theta} a_{j+1} \text{ for even } j , \qquad a_j \mathrel{\varphi} a_{j+1} \text{ for odd } j , \qquad 0 \leq j < n . $$ {#eq:mlc-n-path}

::: definition def:mlc-n-permutable ($n$-permutable) {lean="none: Mathlib has Relation.Comp at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $n \geq 2$. An algebra $A$ is *$n$-permutable* when $\theta \circ_n \varphi = \varphi \circ_n \theta$ for all $\theta, \varphi \in \operatorname{Con} A$. A variety is an **n-permutable variety** when each of its members is $n$-permutable.
:::

So the $2$-permutable algebras are the congruence permutable ones. For equivalence relations $\theta$ and $\varphi$, the join $\theta \vee \varphi$ is the union of the relations $\theta \circ_k \varphi$ for $k \geq 1$. Indeed, a path of @eq:alc-join uses steps of $\theta$ and of $\varphi$. Merge two neighboring steps of the same relation into one, and put a step $a \mathrel{\theta} a$ in front if the first step is a $\varphi$-step. The result is a path of the form @eq:mlc-n-path. @exr:mlc-n-plus-one shows that an $n$-permutable algebra is $(n+1)$-permutable, and that $\theta \vee \varphi = \theta \circ_n \varphi$ in it. So the condition grows weaker as $n$ grows.

::: theorem thm:mlc-hagemann-mitschke (Hagemann and Mitschke) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $\mathcal{V}$ be a variety and $n \geq 2$. Then $\mathcal{V}$ is $n$-permutable exactly when there are terms $p_0, p_1, \dots, p_n \in T(\{x, y, z\})$ with $p_0 = x$, $p_n = z$ and
$$ \mathcal{V} \models p_i(x, x, y) \approx p_{i+1}(x, y, y) \qquad \text{for } 0 \leq i \leq n - 1 . $$ {#eq:mlc-hm}
:::

For $i = 0$ and for $i = n - 1$, @eq:mlc-hm says $x \approx p_1(x, y, y)$ and $p_{n-1}(x, x, y) \approx y$. For $n = 2$ it says that $p_1$ is a Mal'cev term, and the theorem becomes @thm:mlc-malcev.

::: proof
($\Leftarrow$) Let $A \in \mathcal{V}$, let $\theta, \varphi \in \operatorname{Con} A$, and let $(a, c) \in \theta \circ_n \varphi$, with a path $a_0, \dots, a_n$ as in @eq:mlc-n-path. Put $a_{-1} = a_0$ and $a_{n+1} = a_n$. For $0 \leq i \leq n$ let
$$ b_i = p_i(a_{i-1}, a_i, a_{i+1}) , $$
computed in $A$. Then $b_0 = a_{-1} = a_0$ and $b_n = a_{n+1} = a_n$. Let $\rho_i = \varphi$ for even $i$ and $\rho_i = \theta$ for odd $i$. Fix $i$ with $0 \leq i \leq n - 1$. The step from $a_{i-1}$ to $a_i$ lies in $\rho_i$, or $a_{i-1} = a_i$ when $i = 0$. The step from $a_{i+1}$ to $a_{i+2}$ lies in $\rho_i$ too, or $a_{i+1} = a_{i+2}$ when $i = n - 1$. By @prop:hsp-term-preserved (2) and @eq:mlc-hm,
$$ b_i \mathrel{\rho_i} p_i(a_i, a_i, a_{i+1}) = p_{i+1}(a_i, a_{i+1}, a_{i+1}) \mathrel{\rho_i} p_{i+1}(a_i, a_{i+1}, a_{i+2}) = b_{i+1} . $$
So $b_i \mathrel{\rho_i} b_{i+1}$ for each $i$, and $b_0, \dots, b_n$ is a path from $a$ to $c$ of the form @eq:mlc-n-path for $\varphi \circ_n \theta$. Hence $\theta \circ_n \varphi \subseteq \varphi \circ_n \theta$. Exchange $\theta$ and $\varphi$ for the other inclusion.

($\Rightarrow$) Let $w_0, \dots, w_n$ be distinct variables in $X_\omega$, $W = \{w_0, \dots, w_n\}$ and $F = F_{\mathcal{V}}(W)$. Let $\theta = \operatorname{Cg}^F(\{ (\bar{w}_j, \bar{w}_{j+1}) : 0 \leq j < n, \ j \text{ even} \})$. Let $\varphi$ be the congruence that the pairs with $j$ odd generate in the same way. The path $\bar{w}_0, \dots, \bar{w}_n$ gives $(\bar{w}_0, \bar{w}_n) \in \theta \circ_n \varphi = \varphi \circ_n \theta$. So there are terms $q_0 = w_0, q_1, \dots, q_{n-1}, q_n = w_n$ in $T(W)$ with
$$ \bar{q}_i \mathrel{\varphi} \bar{q}_{i+1} \text{ for even } i , \qquad \bar{q}_i \mathrel{\theta} \bar{q}_{i+1} \text{ for odd } i . $$
For $0 \leq i \leq n - 1$, let $\tau_i \colon T(W) \to T(X_\omega)$ be the homomorphism that sends $w_j$ to $x$ for $j \leq i$ and to $y$ for $j > i$. It identifies $w_j$ and $w_{j+1}$ for each $j \neq i$. For even $i$, all generating pairs of $\varphi$ have odd $j$, so $\tau_i$ identifies them. For odd $i$ the same holds for $\theta$. By @lem:mlc-substitution, $\mathcal{V} \models \tau_i(q_i) \approx \tau_i(q_{i+1})$.

For $1 \leq i \leq n - 1$, let $\sigma_i \colon T(W) \to T(\{x, y, z\})$ be the homomorphism (@lem:hsp-term-universal) that sends $w_j$ to $x$ for $j < i$, $w_i$ to $y$, and $w_j$ to $z$ for $j > i$. Put $p_i = \sigma_i(q_i)$, with $p_0 = x$ and $p_n = z$. Follow $\sigma_i$ by the homomorphism that sends $x, y, z$ to $x, x, y$. The composite sends $w_j$ to $x$ for $j \leq i$ and to $y$ for $j > i$. By the uniqueness in @lem:hsp-term-universal it is $\tau_i$, so $p_i(x, x, y) = \tau_i(q_i)$. In the same way, $\sigma_{i+1}$ followed by the map that sends $x, y, z$ to $x, y, y$ is $\tau_i$. So $p_{i+1}(x, y, y) = \tau_i(q_{i+1})$. These two equations hold for $i = 0$ and $i = n - 1$ too, since $\tau_0(q_0) = x$ and $\tau_{n-1}(q_n) = y$. So the terms $p_i$ satisfy @eq:mlc-hm.
:::

The proof of ($\Rightarrow$) needs a free algebra on $n + 1$ generators, one for each point of the path. @fig:mlc-n-permutable shows both paths of the proof of ($\Leftarrow$). Hagemann and Mitschke proved the theorem in 1973 [@hagemannmitschke1973]. This book cites it through Lipparini, who gives the identities @eq:mlc-hm [@lipparini2024, p. 37]. Kearnes and Kiss name the condition after Hagemann and Mitschke [@kearneskiss2013, p. 166].

::: figure fig:mlc-n-permutable {fig=a14-mlc-n-permutable width=0.9}
The proof of ($\Leftarrow$) in @thm:mlc-hagemann-mitschke for $n = 4$. The upper path $a_0, \dots, a_4$ alternates $\theta$ and $\varphi$, starting with $\theta$. Each $b_i = p_i(a_{i-1}, a_i, a_{i+1})$ sits below $a_i$. The lower path alternates $\varphi$ and $\theta$, starting with $\varphi$.
:::

::: example ex:mlc-implication (Implication algebras)
On $\{0, 1\}$ let $a \to b = a' \vee b$, and let $\mathbf{2}_\to = (\{0, 1\}, \to)$. In this chapter, *implication algebras* are the members of $\mathsf{V}(\mathbf{2}_\to)$. Lipparini studies the variety generated by the term reducts of Boolean algebras with the one operation $x \wedge y'$. He reports that Mitschke proved it $3$-permutable, and not congruence permutable, in 1971 [@lipparini2022, p. 17; @mitschke1971]. Complementation carries one operation to the other, with the arguments exchanged: $(a \to b)' = b' \wedge (a')'$. We check both facts for $\mathsf{V}(\mathbf{2}_\to)$.

Here is one choice of terms for $n = 3$: $p_1 = (z \to y) \to x$ and $p_2 = (x \to y) \to z$. On $\{0, 1\}$ we have $1 \to a = a$, $a \to a = 1$ and $(a \to b) \to b = a \vee b$. So
$$ p_1(x, y, y) = x , \qquad p_1(x, x, y) = x \vee y = p_2(x, y, y) , \qquad p_2(x, x, y) = y . $$
These identities hold in $\mathbf{2}_\to$, so they hold in $\mathsf{V}(\mathbf{2}_\to)$ by @lem:hsp-identities-preserved. @exr:mlc-implication finds two congruences of a member that do not permute.
:::

::: check chk:mlc-n-permutable

1. Write out $(a, c) \in \theta \circ_3 \varphi$ and $(a, c) \in \varphi \circ_3 \theta$ as paths.
2. Show that $p_1 = xy^{-1}z$ and $p_2 = z$ satisfy @eq:mlc-hm for groups and $n = 3$.
:::
