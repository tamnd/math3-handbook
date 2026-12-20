---
title: Substitution and replacement
---

F1 proved the law of De Morgan $\neg (p \wedge q) \equiv \neg p \vee \neg q$ for the letters $p$ and $q$ (@prop:de-morgan-logic), and then used it for any statements in place of $p$ and $q$. F1 also rewrote a part of a formula by an equivalent part, and took the result as equivalent to the start. This section proves that both steps are correct. The first is substitution, the second is replacement.

## Substitution

::: definition def:plf-substitution (Substitution)
Let $\psi$ be a formula and $p$ a variable. For each formula $\varphi$, the formula $\varphi[\psi/p]$ is defined by recursion on $\varphi$:
$$ p[\psi/p] = \psi, \qquad q[\psi/p] = q \text{ for each variable } q \neq p, \qquad \bot[\psi/p] = \bot, $$
$$ (\neg \theta)[\psi/p] = \neg \theta[\psi/p], \qquad (\theta \circ \chi)[\psi/p] = (\theta[\psi/p] \circ \chi[\psi/p]) . $$
:::

::: lean def:plf-substitution
:::

In words, $\varphi[\psi/p]$ is $\varphi$ with each occurrence of $p$ replaced by the string $\psi$. For example $(p \vee \neg p)[\psi/p]$ is $(\psi \vee \neg \psi)$. In the same way, $\varphi[\psi_1/p_1, \dots, \psi_n/p_n]$ replaces each $p_i$ by $\psi_i$ at the same time, for distinct variables $p_1, \dots, p_n$. This is not the same as $n$ substitutions one after another: $(p \wedge q)[q/p, p/q]$ is $(q \wedge p)$, while $(p \wedge q)[q/p][p/q]$ is $(p \wedge p)$.

The value of $\varphi[\psi/p]$ under $v$ is the value of $\varphi$ under an assignment that gives $p$ the value of $\psi$.

::: lemma lem:plf-substitution-values (Values of a substitution)
Let $v$ be a truth assignment, and let $w$ be the assignment with $w(p) = \overline{v}(\psi)$ and $w(q) = v(q)$ for each variable $q \neq p$. Then $\overline{v}(\varphi[\psi/p]) = \overline{w}(\varphi)$ for each formula $\varphi$.
:::

::: proof
By induction on $\varphi$. If $\varphi = p$, both sides are $\overline{v}(\psi)$. If $\varphi$ is a variable $q \neq p$, both sides are $v(q)$. If $\varphi = \bot$, both are 0. If $\varphi = \neg \theta$, then $\overline{v}(\neg \theta[\psi/p]) = 1 - \overline{v}(\theta[\psi/p]) = 1 - \overline{w}(\theta) = \overline{w}(\neg \theta)$ by the hypothesis for $\theta$. The binary case is the same with two parts.
:::

::: lean lem:plf-substitution-values
:::

::: proposition prop:plf-substitution (Substitution keeps consequence)
If $\Gamma \models \varphi$, then $\Gamma[\psi/p] \models \varphi[\psi/p]$, where $\Gamma[\psi/p]$ is the set of the $\gamma[\psi/p]$ for $\gamma \in \Gamma$. In particular, if $\varphi$ is a tautology, then so is $\varphi[\psi/p]$.
:::

::: proof
Let $v$ satisfy $\Gamma[\psi/p]$, and define $w$ as in @lem:plf-substitution-values. For each $\gamma \in \Gamma$, the lemma gives $\overline{w}(\gamma) = \overline{v}(\gamma[\psi/p]) = 1$. So $w$ satisfies $\Gamma$, and $\overline{w}(\varphi) = 1$. By the lemma again, $\overline{v}(\varphi[\psi/p]) = \overline{w}(\varphi) = 1$. The second claim is the case $\Gamma = \varnothing$.
:::

::: lean prop:plf-substitution
:::

The same proof works for a substitution of $n$ formulas at once. So each law of F1 about letters holds for all formulas. From $\models \neg (p \wedge q) \leftrightarrow (\neg p \vee \neg q)$ we get $\models \neg (\varphi \wedge \psi) \leftrightarrow (\neg \varphi \vee \neg \psi)$ for all $\varphi$ and $\psi$, and so $\neg (\varphi \wedge \psi) \equiv \neg \varphi \vee \neg \psi$. A law with letters is a scheme: one check of a table proves infinitely many tautologies.

The converse fails. The formula $(p \to q)[p/q]$ is $(p \to p)$, a tautology, while $p \to q$ is not.

## Replacement

Replacement changes one part of a formula. Take a formula $\varphi$ and one node of its tree, whose subtree gives the subformula $\psi$. Put a new variable $p$, one that does not occur in $\varphi$, in place of that subtree; call the result $\chi$. Then $\varphi = \chi[\psi/p]$, since $p$ occurs once in $\chi$, exactly at that node. To replace this occurrence of $\psi$ by $\psi'$ is to form $\chi[\psi'/p]$.

::: proposition prop:plf-replacement (Replacement)
Let $\chi$ be a formula and $p$ a variable. If $\psi \equiv \psi'$, then $\chi[\psi/p] \equiv \chi[\psi'/p]$.
:::

::: proof
Let $v$ be an assignment. Since $\psi \equiv \psi'$, we have $\overline{v}(\psi) = \overline{v}(\psi')$, so the two assignments built from $\psi$ and from $\psi'$ in @lem:plf-substitution-values are the same assignment $w$. By the lemma, $\overline{v}(\chi[\psi/p]) = \overline{w}(\chi) = \overline{v}(\chi[\psi'/p])$. This holds for each $v$.
:::

::: lean prop:plf-replacement
:::

::: example ex:plf-replacement (Replacing by De Morgan)
Let $\varphi = \neg (p \wedge q) \to r$. Its subformula $\neg (p \wedge q)$ is equivalent to $\neg p \vee \neg q$. With $\chi = s \to r$ for a new variable $s$, we have $\varphi = \chi[\neg (p \wedge q)/s]$, and @prop:plf-replacement gives $\varphi \equiv (\neg p \vee \neg q) \to r$. @fig:plf-replacement shows the two trees: they differ only in the shaded subtrees.
:::

::: figure fig:plf-replacement {fig=f2-plf-replacement width=0.95}
Replacement in a tree. The shaded subtree $\psi = \neg (p \wedge q)$ of $\varphi$ is replaced by the equivalent subtree $\psi' = \neg p \vee \neg q$. The rest of the tree does not change, and the new formula $\varphi'$ is equivalent to $\varphi$.
:::

## Computing with equivalences

Substitution and replacement together justify the algebra of formulas that F1 used. Each step of a chain below replaces one subformula by an equivalent one. The equivalence used is a law of F1 (@prop:implication-as-or, @prop:stmt-laws, @prop:de-morgan-logic) with formulas substituted for the letters:
$$ p \to (q \to r) \ \equiv \ \neg p \vee (\neg q \vee r) \ \equiv \ (\neg p \vee \neg q) \vee r \ \equiv \ \neg (p \wedge q) \vee r \ \equiv \ (p \wedge q) \to r . $$
Since $\equiv$ is an equivalence relation on formulas (F1, Chapter 6), the first and last formulas are equivalent. The first step uses @prop:implication-as-or twice: once for the whole formula, and once inside, for the part $q \to r$. Chapter 2 takes this algebra further. It treats the equivalence classes of formulas as the elements of a Boolean algebra.

::: check chk:plf-substitution
1. Compute $((p \to q) \vee \neg p)[\neg q / p]$ and $((p \to q) \vee \neg p)[q/p, p/q]$.
2. The formula $(p \to q) \vee (q \to p)$ is a tautology. Which tautology does @prop:plf-substitution give for $\psi = (r \wedge s)$ in place of $q$?
3. Show by a chain of replacements that $\neg (p \to q) \equiv p \wedge \neg q$.
:::
