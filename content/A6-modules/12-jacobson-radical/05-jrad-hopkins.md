---
title: The Hopkins-Levitzki theorem
---

## Semisimple layers

Chapter 9 promised that a left Artinian ring is left Noetherian. The proof cuts the ring into layers by the powers of $J$. Each layer is semisimple, and for semisimple modules the two chain conditions agree.

::: lemma lem:jrad-semisimple-chains (Chains in a semisimple module)
Let $M = \bigoplus_{a \in A} S_a$ be a direct sum of simple modules. Then $M$ is Artinian exactly when $A$ is finite, and also Noetherian exactly when $A$ is finite. For finite $A$, $M$ has length $|A|$.
:::

::: proof
If $A$ is finite, the sums $S_{a_1} \oplus \dots \oplus S_{a_i}$ form a composition series of length $|A|$, so $M$ has finite length and both chain conditions hold (@thm:flen-finite-length). If $A$ is infinite, choose distinct $a_1, a_2, \ldots \in A$. The sums $\bigoplus_{i \leq n} S_{a_i}$ increase for ever, and the sums $\bigoplus_{a \neq a_1, \dots, a_n} S_a$ decrease for ever.
:::

::: lean lem:jrad-semisimple-chains
:::

## The theorem

::: theorem thm:jrad-hopkins-levitzki (Hopkins-Levitzki theorem)
Let $R$ be a left Artinian ring, and $M$ a left $R$-module. Then $M$ is Artinian exactly when $M$ is Noetherian, and then $M$ has finite length. In particular $R$ is left Noetherian.
:::

::: proof
Let $J = J(R)$, with $J^k = 0$ (@thm:jrad-artinian-nilpotent), and consider
$$ M \supseteq JM \supseteq J^2 M \supseteq \dots \supseteq J^k M = 0 . $$
Each layer $V_i = J^i M / J^{i+1} M$ is killed by $J$, so it is a module over $R/J$, and its $R$-submodules are its $R/J$-submodules. Since $R/J$ is semisimple (@thm:jrad-semisimple-quotient), $V_i$ is a semisimple module (@thm:ssm-ring-modules).

Suppose $M$ is Artinian. Then each $V_i$ is Artinian, as a quotient of a submodule (@prop:flen-extension). By @lem:jrad-semisimple-chains each $V_i$ has finite length. By induction downward on $i$, from $J^kM = 0$ and with @thm:flen-length-additive, each $J^iM$ has finite length, and so has $M$. So $M$ is Noetherian. If $M$ is Noetherian, the same argument with Noetherian in place of Artinian gives finite length, so $M$ is Artinian. For $M = R$ this gives the last sentence.
:::

::: lean thm:jrad-hopkins-levitzki
:::

The proof gives the length: $\ell(M) = \sum_i \ell(J^i M / J^{i+1} M)$. For $R = T_3(k)$, look at the left module $R$. Left multiplication by $E_{jj}$ keeps the entries in row $j$ and clears the others. So $R/J \cong S_1 \oplus S_2 \oplus S_3$, while $J/J^2$, spanned by the images of $E_{12}$ and $E_{23}$, is $S_1 \oplus S_2$, and $J^2 = kE_{13}$ is $S_1$ (@fig:jrad-filtration). So $\ell(R) = 3 + 2 + 1 = 6 = \dim_k R$. The factor $S_1$ occurs three times, $S_2$ twice and $S_3$ once.

::: figure fig:jrad-filtration {fig=a6-jrad-filtration width=0.9}
The filtration $R \supset J \supset J^2 \supset 0$ of $R = T_3(k)$ as a left module. Each layer is semisimple: $R/J \cong S_1 \oplus S_2 \oplus S_3$, $J/J^2 \cong S_1 \oplus S_2$ and $J^2 \cong S_1$. The entry $E_{jl}$ spans a copy of $S_j$, since $E_{jj}$ is the diagonal unit that fixes it.
:::

For $R = \mathbb{F}_2[C_4] \cong \mathbb{F}_2[u]/(u^4)$, with $u = g - 1$, the four layers are copies of $\mathbb{F}_2$, so $\ell(R) = 4$ (@fig:jrad-loewy). Each $f \neq 0$ in $R$ is $u^i v$ with $i < 4$ and $v$ a unit. So the ideals are $0$, $(u^3)$, $(u^2)$, $(u)$ and $R$, and they form one chain.

::: figure fig:jrad-loewy {fig=a6-jrad-loewy width=0.6}
The layers of $R = \mathbb{F}_2[C_4]$, with $u = g - 1$. Each box is a copy of the trivial module $\mathbb{F}_2$, spanned by the image of $u^i$ in $J^i/J^{i+1}$. Multiplication by $u$ moves each box to the one below it, and the bottom box is $J^3 = \mathbb{F}_2 u^3$.
:::

## The module version fails

Over a ring that is not Artinian, an Artinian module need not be Noetherian. The Prüfer group $\mathbb{Z}(p^\infty)$ is an Artinian $\mathbb{Z}$-module that is not Noetherian (@prop:flen-prufer). This does not contradict the theorem, since $\mathbb{Z}$ is not Artinian. The ring $\mathbb{Z}$ is Noetherian, so the converse direction also fails: a Noetherian ring has Noetherian modules, such as $\mathbb{Z}$ itself, that are not Artinian.

::: check chk:jrad-hopkins
1. Find the length of $\mathbb{Z}/72$ from its layers $R/J$, $J/J^2$ and $J^2$.
2. Find the length of $\mathbb{F}_3[C_6]$ as a module over itself.
3. Is $\mathbb{Z}(p^\infty)$ a module of finite length over $\mathbb{Z}$?
:::
