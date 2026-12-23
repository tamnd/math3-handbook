---
title: Exercises
---

::: exercise exr:plf-is-formula {level=1}
Which of these strings are formulas? For each formula, give a construction sequence. For each string that is not a formula, say why, with @lem:plf-forms or @lem:plf-parenthesis-count.

1. $(p \wedge (q \vee r))$
2. $\neg (p) \to q$
3. $((p \to q))$
4. $(\neg p \leftrightarrow \neg \neg q)$
5. $(p \wedge q \wedge r)$
6. $\bot \bot$
:::

::: exercise exr:plf-trees {level=1}
Draw the formation tree of each formula, and give its main connective, its depth and its number of subformulas.

1. $((p \to q) \wedge (q \to p))$
2. $\neg \neg (p \vee \neg q)$
3. $(((p \wedge q) \wedge r) \vee \neg (p \to \bot))$
:::

::: exercise exr:plf-evaluate {level=1}
Let $v(p) = 1$, $v(q) = 0$ and $v(r) = 1$. Compute $\overline{v}(\varphi)$ for each formula, node by node.

1. $((p \to q) \vee (q \to r))$
2. $\neg (p \leftrightarrow (q \vee \neg r))$
3. $(((p \wedge q) \to r) \leftrightarrow (p \to (q \to r)))$
:::

::: exercise exr:plf-tautologies {level=1}
Decide with a truth table which formulas are tautologies. For each one that is not, give an assignment with value 0.

1. $p \to (q \to p)$
2. $((p \to q) \to p) \to p$
3. $(p \to q) \vee (q \to p)$
4. $(p \vee q) \to (p \wedge q)$
5. $\bot \to p$
6. $((p \to q) \wedge (q \to r)) \to (p \to r)$
:::

::: exercise exr:plf-smallest-set {level=2}
Call a set $S$ of strings closed when it contains each variable and $\bot$, and $\neg \sigma \in S$ and $(\sigma \circ \tau) \in S$ for all $\sigma, \tau \in S$ and each binary connective $\circ$.

1. Prove that the set of formulas is closed, and that it is a subset of each closed set. So it is the intersection of all closed sets.
2. Prove that the set of strings in which the number of left parentheses equals the number of occurrences of binary connectives is closed. Deduce that $(p)$ and $((p \wedge q))$ are not formulas.
:::

::: exercise exr:plf-recursion-parts {level=2}
Prove this form of @thm:plf-recursion-formulas, where the rules may use the parts themselves. Let $a$ be as there, and let $h_\neg$ and $h_\circ$ be functions such that $h_\neg(\psi, x) \in X$ and $h_\circ(\psi, \chi, x, y) \in X$ for all formulas $\psi$, $\chi$ and all $x, y \in X$. Then there is exactly one $F$ with $F(\alpha) = a(\alpha)$, $F(\neg \psi) = h_\neg(\psi, F(\psi))$ and $F((\psi \circ \chi)) = h_\circ(\psi, \chi, F(\psi), F(\chi))$. (Apply the theorem with values in the set of pairs $(\varphi, x)$.) Check that $\operatorname{Sub}$ is defined by such a recursion.
:::

::: exercise exr:plf-consequence-both {level=2}
Let $\Gamma$ and $\Delta$ be sets of formulas.

1. Prove that $\Gamma \models \varphi$ and $\Gamma \models \neg \varphi$ hold together exactly when $\Gamma$ is unsatisfiable.
2. Prove that if $\Gamma \subseteq \Delta$ and $\Gamma \models \varphi$, then $\Delta \models \varphi$.
3. Prove that if $\Gamma \models \varphi$ and $\Gamma \cup \{\varphi\} \models \psi$, then $\Gamma \models \psi$.
4. Prove that $\Gamma \models \varphi \wedge \psi$ exactly when $\Gamma \models \varphi$ and $\Gamma \models \psi$. Show by an example that $\Gamma \models \varphi \vee \psi$ does not imply that $\Gamma \models \varphi$ or $\Gamma \models \psi$.
:::

::: exercise exr:plf-depth {level=2}
Let $\varphi$ have length $\ell$ and depth $d$.

1. Prove that $\ell \leq 2^{d+2} - 3$.
2. Prove that $d \leq \ell - 1$.
3. For each $d$, find a formula with equality in part 1, and one with equality in part 2.
:::

::: exercise exr:plf-equivalences {level=2}
Prove the equivalences 1 to 3, by tables or by a chain of replacements as in @sec:plf-substitution, and disprove 4.

1. $p \leftrightarrow q \equiv (p \to q) \wedge (q \to p)$
2. $\neg (p \leftrightarrow q) \equiv p \leftrightarrow \neg q$
3. $(p \leftrightarrow q) \leftrightarrow r \equiv p \leftrightarrow (q \leftrightarrow r)$
4. $p \to (q \to r) \equiv (p \to q) \to r$
:::

::: exercise exr:plf-count-neg-and {level=2}
Let $N_k$ be the number of formulas built from the variables $p$ and $q$ with the connectives $\neg$ and $\wedge$, with $k$ occurrences of connectives in all. Prove that $N_0 = 2$ and $N_k = N_{k-1} + \sum_{i=0}^{k-1} N_i N_{k-1-i}$ for $k \geq 1$, and compute $N_1, \dots, N_4$.
:::

::: exercise exr:plf-readability-by-count {level=3}
Let $\varphi = (\psi \circ \chi)$ be a formula. For an occurrence of a binary connective in $\varphi$, let its count be $c(\tau)$, where $\tau$ is the part of $\varphi$ before that occurrence.

1. Prove that the main connective $\circ$ has count 1, and that each other binary connective of $\varphi$ has count at least 2.
2. Deduce @thm:plf-unique-readability again, without @cor:plf-no-prefix.
3. Describe an algorithm that finds the main connective of a formula by one pass from left to right.
:::

::: exercise exr:plf-replacement-direct {level=3}
Prove @prop:plf-replacement directly by induction on $\chi$, without @lem:plf-substitution-values. Then prove a stronger form: if $\Gamma \models \psi \leftrightarrow \psi'$, then $\Gamma \models \chi[\psi/p] \leftrightarrow \chi[\psi'/p]$.
:::

::: exercise exr:plf-polish {level=3}
Give each variable and $\bot$ the weight 1, $\neg$ the weight 0, and each binary connective the weight $-1$. The weight of a string is the sum of the weights of its symbols.

1. Prove that the Polish form of each formula has weight 1, and that each of its nonempty proper initial segments has weight at most 0.
2. Prove that no proper initial segment of a Polish form is a Polish form, and deduce unique readability for Polish forms.
3. Prove the converse of part 1: each nonempty string of these symbols, with weight 1 and with each nonempty proper initial segment of weight at most 0, is the Polish form of a formula.
:::

::: exercise exr:plf-catalan {level=3}
Let $T_n$ be as in @prop:plf-catalan. A formula counted by $T_n$ has the Polish form of $n$ symbols $\wedge$ and $n + 1$ symbols $p$, in some order.

1. Use @exr:plf-polish to show that $T_n$ is the number of strings of $n$ symbols $\wedge$ and $n + 1$ symbols $p$ whose nonempty proper initial segments have weight at most 0.
2. Take any string of $n$ symbols $\wedge$ and $n + 1$ symbols $p$. Prove that exactly one of its $2n + 1$ rotations (move a final part to the front) has the property of part 1.
3. Deduce that $T_n = \frac{1}{2n+1} \binom{2n+1}{n} = \frac{1}{n+1} \binom{2n}{n}$.
:::

::: exercise exr:plf-iff-parity {level=3}
Let $\varphi$ be a formula in which only variables, $\neg$ and $\leftrightarrow$ occur.

1. Prove by induction on $\varphi$ that for each assignment $v$, $\overline{v}(\varphi) \equiv c + \sum_p n_p v(p) \pmod 2$, where $n_p$ is the number of occurrences of the variable $p$ in $\varphi$, and $c$ is the number of occurrences of $\neg$ and $\leftrightarrow$.
2. Deduce that $\varphi$ is a tautology exactly when each variable occurs an even number of times in $\varphi$ and $\neg$ occurs an even number of times.
3. Is $((p \leftrightarrow q) \leftrightarrow (q \leftrightarrow p))$ a tautology? Is $(p \leftrightarrow (\neg p \leftrightarrow q))$?
:::

::: exercise exr:plf-post {level=4 source=post1921}
Emil Post studied the propositional part of *Principia Mathematica*. Its formulas use $\neg$ and $\vee$, with $\varphi \to \psi$ an abbreviation for $\neg \varphi \vee \psi$. The theorems are the formulas derived from five axioms by two rules. The axioms are
$$ \begin{gathered} (p \vee p) \to p, \quad q \to (p \vee q), \quad (p \vee q) \to (q \vee p), \\ (p \vee (q \vee r)) \to (q \vee (p \vee r)), \quad (q \to r) \to ((p \vee q) \to (p \vee r)) . \end{gathered} $$
The rules are substitution (from $\varphi$ derive $\varphi[\psi/p]$) and modus ponens (from $\varphi$ and $\varphi \to \psi$ derive $\psi$).

1. Prove that each axiom is a tautology.
2. Prove that each theorem is a tautology, by induction on the length of a derivation.
3. Deduce that the system is consistent: no formula $\varphi$ has both $\varphi$ and $\neg \varphi$ among the theorems. Show also that $p$ is not a theorem.
:::

::: exercise exr:plf-frege {level=4 source=frege1879}
Gottlob Frege's *Begriffsschrift* wrote formulas in two dimensions. "If $B$, then $A$" is drawn with $A$ on a horizontal line and $B$ on a lower line that joins it by a vertical stroke. A small vertical stroke under a line negates what follows it. The propositional axioms of the book are, in our notation, $a \to (b \to a)$; $(c \to (b \to a)) \to ((c \to b) \to (c \to a))$; $(d \to (b \to a)) \to (b \to (d \to a))$; $(b \to a) \to (\neg a \to \neg b)$; $\neg \neg a \to a$; and $a \to \neg \neg a$.

1. Prove that the six axioms are tautologies.
2. Frege's drawing of a formula is a tree drawn on its side. Explain why his notation needs no parentheses.
3. Show that every formula in $\neg$, $\wedge$, $\vee$, $\to$ and $\leftrightarrow$ is equivalent to one in $\neg$ and $\to$, so that Frege's two connectives lose nothing.
:::

::: exercise exr:plf-compute-table {level=2 compute=true}
Use the package examples/F2/formula, or write your own reader, to print the truth table of a formula given as a string.

1. Print the tables of the formulas of @exr:plf-tautologies, and check your answers.
2. Let $\varphi_n = ((\dots((p_1 \leftrightarrow p_2) \leftrightarrow p_3) \dots) \leftrightarrow p_n)$. Count the rows with value 1 for $n = 1, \dots, 12$, and explain the counts with @exr:plf-iff-parity.
3. Time the table of $\varphi_n$ for $n = 16, 18, 20, 22$, and estimate the time for $n = 40$.
:::
