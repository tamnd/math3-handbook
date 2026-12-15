---
title: Solutions
---

## Check yourself

::: answer chk:plf-formulas
1. $p$, $q$, $(p \vee q)$, $\neg (p \vee q)$, $\neg p$, $\neg q$, $(\neg p \wedge \neg q)$, $(\neg (p \vee q) \leftrightarrow (\neg p \wedge \neg q))$.
2. $\neg \neg p$ and $(p \to (q \to p))$ are formulas. $(\neg p)$ starts with a parenthesis but has no binary connective. $((p \vee q)$ has two left parentheses and one right one, and each formula has as many of each (@lem:plf-parenthesis-count).
3. It is a statement of the metalanguage about the string $(p \to q)$. It is true.
:::

::: answer chk:plf-unique-readability
1. The root is $\leftrightarrow$, the main connective. Its left child is $\neg$, over $\vee$, over the leaves $p$ and $q$. Its right child is $\wedge$, over $\neg$ over $p$ and $\neg$ over $q$.
2. Along $(\neg (p \to q) \vee p)$ the counts after each symbol are $1, 1, 2, 2, 2, 2, 1, 1, 1, 0$.
3. $\to \wedge p q \neg r$. The string $\leftrightarrow \neg p \vee q \neg r$ reads as $\neg p \leftrightarrow (q \vee \neg r)$.
:::

::: answer chk:plf-induction
1. The subformulas are $((p \to q) \to (\neg p \vee r))$, $(p \to q)$, $(\neg p \vee r)$, $\neg p$, $p$, $q$ and $r$, seven in all. The depth is 3 and the length is 14.
2. There are $b = 3$ binary connectives and $m = 3$ negations, so the length is $4 \cdot 3 + 3 + 1 = 16$, and there are 4 occurrences of variables. Counting the symbols gives the same.
3. $n(\alpha) = 0$ for atomic $\alpha$, $n(\neg \psi) = n(\psi) + 1$, and $n((\psi \circ \chi)) = n(\psi) + n(\chi)$.
:::

::: answer chk:plf-valuations
1. $p \to q$ gets 0, $\neg p$ gets 0, $\neg p \vee r$ gets 0, and the root gets $0 \to 0 = 1$.
2. The variables are $p_1$, $p_2$ and $p_3$, so the table has 8 rows.
3. $\varphi = p$ has $\overline{v}(\varphi) = 1 \neq 0 = \overline{w}(\varphi)$. The formula $p \vee q$ contains $p$ and gets 1 under both.
:::

::: answer chk:plf-consequence
1. Neither is satisfiable. In the first, $\neg p$ and $\neg q$ force $p = q = 0$, and then $p \vee q$ is 0. In the second, $\neg r$ forces $r = 0$, then $p \to r$ and $q \to r$ force $p = q = 0$, and $p \vee q$ is 0.
2. $p \vee q, \neg p \models q$ holds: if $p \vee q$ is 1 and $p$ is 0, then $q$ is 1. $p \to q \models q \to p$ fails: $p = 0$, $q = 1$ satisfies $p \to q$ and gives $q \to p$ the value 0.
3. Each $v$ gives $p \vee \neg p$ the value 1, so $\neg (p \vee \neg p)$ the value 0. So $\{\neg (p \vee \neg p)\}$ is unsatisfiable, and @prop:plf-consequence-unsat with $\Gamma = \varnothing$ gives $\models p \vee \neg p$.
:::

::: answer chk:plf-substitution
1. $((\neg q \to q) \vee \neg \neg q)$, and $((q \to p) \vee \neg q)$.
2. $(p \to (r \wedge s)) \vee ((r \wedge s) \to p)$.
3. $\neg (p \to q) \equiv \neg (\neg p \vee q) \equiv \neg \neg p \wedge \neg q \equiv p \wedge \neg q$, by @prop:implication-as-or, De Morgan's law (@prop:de-morgan-logic) and double negation (@prop:stmt-laws), each with @prop:plf-replacement.
:::

::: answer chk:plf-counting
1. $2^{2^3} = 256$. A function with value 1 in exactly one row is fixed by that row, so there are 8.
2. $T_4 = T_0 T_3 + T_1 T_2 + T_2 T_1 + T_3 T_0 = 5 + 2 + 2 + 5 = 14$. The five formulas of $T_3$ are $(((p \wedge p) \wedge p) \wedge p)$, $((p \wedge (p \wedge p)) \wedge p)$, $((p \wedge p) \wedge (p \wedge p))$, $(p \wedge ((p \wedge p) \wedge p))$ and $(p \wedge (p \wedge (p \wedge p)))$.
3. $2^{20} = 1\,048\,576$ rows at one microsecond each: about one second.
:::

## Exercises

::: solution exr:plf-is-formula
1. A formula: $p, q, r, (q \vee r), (p \wedge (q \vee r))$.
2. Not a formula. It starts with $\neg$, so it would be $\neg \psi$ with $\psi = (p) \to q$. That string starts with a parenthesis, so it would be $(\theta \circ \chi)$ and end with a right parenthesis; it ends with $q$.
3. Not a formula. If it were $(\psi \circ \chi)$, then $\psi$ and $(p \to q)$ would both be formulas that start at the second symbol, so $\psi = (p \to q)$ by @cor:plf-no-prefix. The next symbol is then a right parenthesis, not a binary connective.
4. A formula: $p, \neg p, q, \neg q, \neg \neg q, (\neg p \leftrightarrow \neg \neg q)$.
5. Not a formula. If it were $(\psi \circ \chi)$, then $\psi$ would start with the variable $p$, so $\psi = p$ by @lem:plf-forms; then $\circ = \wedge$, and $\chi = q \wedge r$, which starts with a variable and has more than one symbol.
6. Not a formula: it starts with $\bot$, so it would be atomic, but it has two symbols.
:::

::: solution exr:plf-trees
1. Main connective $\wedge$, over the trees of $p \to q$ and $q \to p$. Depth 2. Subformulas: the formula, $(p \to q)$, $(q \to p)$, $p$, $q$; five.
2. Main connective $\neg$; then $\neg$, $\vee$, and the leaves $p$ and $\neg$ over $q$. Depth 4. Subformulas: $\neg \neg (p \vee \neg q)$, $\neg (p \vee \neg q)$, $(p \vee \neg q)$, $p$, $\neg q$, $q$; six.
3. Main connective $\vee$. The left part $((p \wedge q) \wedge r)$ and the right part $\neg (p \to \bot)$ have depth 2, so the depth is 3. Subformulas: the formula, $((p \wedge q) \wedge r)$, $(p \wedge q)$, $\neg (p \to \bot)$, $(p \to \bot)$, $p$, $q$, $r$, $\bot$; nine.
:::

::: solution exr:plf-evaluate
1. $p \to q$ is 0, $q \to r$ is 1, so the value is 1.
2. $\neg r$ is 0, $q \vee \neg r$ is 0, $p \leftrightarrow 0$ is 0, and the value is 1.
3. $p \wedge q$ is 0, so $(p \wedge q) \to r$ is 1. $q \to r$ is 1, so $p \to (q \to r)$ is 1. The value is $1 \leftrightarrow 1 = 1$. In fact the formula is a tautology.
:::

::: solution exr:plf-tautologies
1, 2, 3, 5 and 6 are tautologies. For 2, the value 0 needs $p = 0$ and $(p \to q) \to p$ equal to 1; but $p \to q$ is 1 when $p = 0$, so $(p \to q) \to p$ is $1 \to 0 = 0$. Formula 4 is not a tautology: $p = 1$, $q = 0$ gives $1 \to 0 = 0$.
:::

::: solution exr:plf-smallest-set
1. The set of formulas contains the atomic formulas, and if $\psi$ and $\chi$ are formulas, so are $\neg \psi$ and $(\psi \circ \chi)$: join construction sequences and add the new string. Now let $S$ be closed. By induction on formulas, each formula is in $S$: the atomic ones are, and the rules keep $S$. So the set of formulas is closed and lies inside each closed set, and it is the intersection of all closed sets.
2. Let $L(\sigma)$ be the number of left parentheses and $B(\sigma)$ the number of binary connectives. Atomic formulas have $L = B = 0$. The string $\neg \sigma$ has the $L$ and $B$ of $\sigma$. The string $(\sigma \circ \tau)$ has $L = L(\sigma) + L(\tau) + 1$ and $B = B(\sigma) + B(\tau) + 1$. So the set where $L = B$ is closed, and by part 1 it contains each formula. The string $(p)$ has $L = 1$ and $B = 0$, and $((p \wedge q))$ has $L = 2$ and $B = 1$.
:::

::: solution exr:plf-recursion-parts
Let $Y$ be the set of pairs $(\varphi, x)$ with $\varphi$ a formula and $x \in X$. Apply @thm:plf-recursion-formulas with values in $Y$: $a'(\alpha) = (\alpha, a(\alpha))$, $g'_\neg((\psi, x)) = (\neg \psi, h_\neg(\psi, x))$ and $g'_\circ((\psi, x), (\chi, y)) = ((\psi \circ \chi), h_\circ(\psi, \chi, x, y))$. Let $G$ be the function that it gives. By induction on $\varphi$, the first entry of $G(\varphi)$ is $\varphi$. So if $F(\varphi)$ is the second entry of $G(\varphi)$, then $F(\neg \psi) = h_\neg(\psi, F(\psi))$, and the same for $\circ$. Uniqueness is an induction on formulas, as in the theorem. For $\operatorname{Sub}$, take $h_\neg(\psi, A) = \{\neg \psi\} \cup A$ and $h_\circ(\psi, \chi, A, B) = \{(\psi \circ \chi)\} \cup A \cup B$.
:::

::: solution exr:plf-consequence-both
1. If $\Gamma$ is unsatisfiable, both claims hold because there is no assignment to check. If $v$ satisfies $\Gamma$, the two claims give $\overline{v}(\varphi) = 1$ and $\overline{v}(\neg \varphi) = 1$, which cannot both hold.
2. An assignment that satisfies $\Delta$ satisfies $\Gamma$, so it satisfies $\varphi$.
3. Let $v$ satisfy $\Gamma$. Then $\overline{v}(\varphi) = 1$, so $v$ satisfies $\Gamma \cup \{\varphi\}$, and $\overline{v}(\psi) = 1$.
4. $\overline{v}(\varphi \wedge \psi) = \min(\overline{v}(\varphi), \overline{v}(\psi))$ is 1 exactly when both values are 1. For the example take $\Gamma = \varnothing$, $\varphi = p$ and $\psi = \neg p$: $\models p \vee \neg p$, but neither $p$ nor $\neg p$ is a tautology.
:::

::: solution exr:plf-depth
1. By induction on $\varphi$. For atomic $\varphi$, $\ell = 1 = 2^{2} - 3$. For $\neg \psi$, $d(\psi) = d - 1$, so $\ell = 1 + \ell(\psi) \leq 1 + 2^{d+1} - 3 \leq 2^{d+2} - 3$. For $(\psi \circ \chi)$, both parts have depth at most $d - 1$, and the bound grows with the depth, so $\ell \leq 3 + 2(2^{d+1} - 3) = 2^{d+2} - 3$.
2. For atomic $\varphi$, $0 \leq 0$. For $\neg \psi$, $d = d(\psi) + 1 \leq \ell(\psi) = \ell - 1$. For $(\psi \circ \chi)$, $d = \max(d(\psi), d(\chi)) + 1 \leq \max(\ell(\psi), \ell(\chi)) \leq \ell - 1$, since $\ell = \ell(\psi) + \ell(\chi) + 3$.
3. Equality in part 1: $\varphi_0 = p$ and $\varphi_{d+1} = (\varphi_d \wedge \varphi_d)$, with length $2^{d+2} - 3$ by the same computation. Equality in part 2: $p$ with $d$ symbols $\neg$ in front.
:::

::: solution exr:plf-equivalences
1. Both sides are 1 exactly when $p$ and $q$ have the same value.
2. Both sides are 1 exactly when $p$ and $q$ have different values.
3. Modulo 2, $a \leftrightarrow b = 1 + a + b$. So both sides are $p + q + r \pmod 2$.
4. At $p = 0$, $r = 0$ the left side is 1, and the right side is $(0 \to q) \to 0 = 1 \to 0 = 0$.
:::

::: solution exr:plf-count-neg-and
A formula with no connective is $p$ or $q$. By @thm:plf-unique-readability, a formula with $k \geq 1$ connectives is either $\neg \psi$ with $\psi$ of $k - 1$ connectives, or $(\psi \wedge \chi)$ with $i$ and $k - 1 - i$ connectives for one $i$, and these cases do not overlap. This gives the recursion, and $N_1 = 6$, $N_2 = 30$, $N_3 = 186$, $N_4 = 1290$. The Go test of the package checks these numbers by listing the formulas.
:::

::: solution exr:plf-readability-by-count
1. The part before $\circ$ is $(\psi$, with count $1 + c(\psi) = 1$. A binary connective inside $\psi$ follows $(\tau$, where $\tau$ is a nonempty proper initial segment of $\psi$. In a formula, $\neg$ is never followed by a binary connective, so $\tau$ is not made only of $\neg$. So $c(\tau) \geq 1$ by @lem:plf-parenthesis-count, and the count is at least 2. A binary connective inside $\chi$ follows $(\psi \circ \tau'$, with count $1 + c(\tau') \geq 2$ in the same way.
2. Let $(\psi \circ \chi) = (\psi' \circ' \chi')$. By part 1 for the first reading, its main connective is the only binary connective of count 1. By part 1 for the second reading, $\circ'$ has count 1. So $\circ'$ is the same occurrence as $\circ$, and then $\psi = \psi'$ and $\chi = \chi'$.
3. Read the formula from the left and keep the count. If the first symbol is $\neg$, the main connective is that $\neg$. Otherwise the main connective is the first binary connective met while the count is 1.
:::

::: solution exr:plf-replacement-direct
Fix $v$ with $\overline{v}(\psi) = \overline{v}(\psi')$, and prove $\overline{v}(\chi[\psi/p]) = \overline{v}(\chi[\psi'/p])$ by induction on $\chi$. For $\chi = p$ this is the assumption. For another atomic $\chi$, both sides are $\overline{v}(\chi)$. The steps follow from the recursion for $\overline{v}$. If $\psi \equiv \psi'$, each $v$ has $\overline{v}(\psi) = \overline{v}(\psi')$, which gives @prop:plf-replacement. If $\Gamma \models \psi \leftrightarrow \psi'$, each $v$ that satisfies $\Gamma$ has $\overline{v}(\psi) = \overline{v}(\psi')$, so it satisfies $\chi[\psi/p] \leftrightarrow \chi[\psi'/p]$.
:::

::: solution exr:plf-polish
1. By induction on formulas. An atomic formula has weight 1 and no nonempty proper initial segment. For $\neg \psi$ the weight is $0 + 1$, and a nonempty proper initial segment is $\neg$, of weight 0, or $\neg \tau$ with $w(\tau) \leq 0$. For $\circ \psi \chi$ the weight is $-1 + 1 + 1 = 1$, and the nonempty proper initial segments are $\circ$ (weight $-1$), $\circ \tau$ (weight at most $-1$), $\circ \psi$ (weight 0) and $\circ \psi \tau'$ (weight at most 0).
2. A proper initial segment of a Polish form has weight at most 0, so it is not a Polish form, which has weight 1. Then the proof of @thm:plf-unique-readability goes through: the first symbol decides the form, and in $\circ \psi \chi = \circ \psi' \chi'$ one of $\psi$, $\psi'$ is an initial segment of the other, so $\psi = \psi'$ and $\chi = \chi'$.
3. By strong induction on the length of $\sigma$. A string of one symbol with weight 1 is a variable or $\bot$. Otherwise the first symbol $s$ has weight at most 0. If $s = \neg$, the rest has weight 1 and the same property, so it is a Polish form by the hypothesis. If $s$ is a binary connective, the weights of the initial segments of the rest start at 0, grow by at most 1 at each symbol and end at 2. Write the rest as $\tau \rho$, where $\tau$ is the shortest initial segment of weight 1. Then $\tau$ and $\rho$ both have weight 1 and the property, so they are Polish forms, and so is $s \tau \rho$.
:::

::: solution exr:plf-catalan
1. By @exr:plf-polish, the strings with this property are the Polish forms, and by unique readability each comes from exactly one formula. A formula in $p$ and $\wedge$ with $n$ connectives has $n + 1$ occurrences of $p$ by @ex:plf-length.
2. Reverse the strings: a string of weight 1 is good exactly when its reverse has all nonempty initial segments of positive weight. So it is enough to show that a sequence $y_1, \dots, y_N$ of numbers $\pm 1$ with sum 1 has exactly one rotation with all partial sums positive. Let $P_k = y_1 + \dots + y_k$, with the $y_k$ repeated with period $N$, so that $P_{k+N} = P_k + 1$. The rotation that starts after position $i$, for $0 \leq i < N$, has the partial sums $P_k - P_i$ for $i < k \leq i + N$. They are all positive exactly when $P_i < P_k$ for $i < k < N$ and $P_i \leq P_j$ for $0 \leq j \leq i$. So $i$ must be the last index in $\{0, \dots, N - 1\}$ where $P$ takes its least value, and there is exactly one such index.
3. Since $n$ and $n + 1$ have no common factor, a string of $n$ symbols $\wedge$ and $n + 1$ symbols $p$ has $2n + 1$ different rotations. So the $\binom{2n+1}{n}$ strings fall into groups of $2n + 1$, each with one good string, and $T_n = \frac{1}{2n+1} \binom{2n+1}{n} = \frac{(2n)!}{n! \, (n+1)!} = \frac{1}{n+1} \binom{2n}{n}$.
:::

::: solution exr:plf-iff-parity
1. Modulo 2, $1 - a \equiv 1 + a$ and $(a \leftrightarrow b) \equiv 1 + a + b$. For a variable the formula holds with $c = 0$. For $\neg \psi$ and $(\psi \leftrightarrow \chi)$, the constant grows by 1 and the counts $n_p$ add, so the formula carries over.
2. With no $\bot$, @ex:plf-length shows that $\leftrightarrow$ occurs $\sum_p n_p - 1$ times. If each $n_p$ is even, the value is $c$ for each $v$, and $c \equiv 1 + (\text{number of } \neg)$, which is 1 exactly when $\neg$ occurs an even number of times. Conversely, let $\varphi$ be a tautology. The assignment with all values 0 gives $c \equiv 1$, and changing the value of one variable $p$ changes the value by $n_p$, so each $n_p$ is even. Then $\neg$ occurs an even number of times, as before.
3. The first is a tautology: $p$ and $q$ occur twice each, and $\neg$ never. The second is not, since $q$ occurs once.
:::

::: solution exr:plf-post
1. $(p \vee p) \to p$ is $\neg (p \vee p) \vee p$, which is 1 for $p = 1$ and for $p = 0$. The second, third and fourth axioms hold because a disjunction is 1 when one of its parts is, in any order. For the fifth, the value 0 needs $q \to r = 1$, $p \vee q = 1$ and $p \vee r = 0$. Then $p = r = 0$, so $q = 1$, and $q \to r = 0$, a contradiction.
2. Substitution keeps tautologies by @prop:plf-substitution. If $\varphi$ and $\varphi \to \psi$ are tautologies, then each $v$ has $\overline{v}(\varphi) = 1$ and $\overline{v}(\varphi \to \psi) = 1$, so $\overline{v}(\psi) = 1$. By induction on the length of a derivation, each theorem is a tautology.
3. If $\varphi$ and $\neg \varphi$ were both theorems, both would be tautologies, but $\overline{v}(\neg \varphi) = 1 - \overline{v}(\varphi)$. The formula $p$ is not a tautology, so it is not a theorem.
:::

::: solution exr:plf-frege
1. For $a \to (b \to a)$, the value 0 needs $a = 1$ and $b \to a = 0$, so $a = 0$. For the second, the value 0 needs $c = 1$ and $a = 0$ from $c \to a = 0$; then $c \to b = 1$ gives $b = 1$, so $c \to (b \to a) = 1 \to 0 = 0$, against the first premise. For the third, the value 0 needs $b = 1$, $d = 1$ and $a = 0$, and then $d \to (b \to a)$ is 0. The fourth is the contrapositive (@prop:contrapositive), and the last two are double negation.
2. Each conditional puts its consequent and its antecedent on two lines joined by a stroke, so the drawing is the formation tree, and the position on the page does the work of the parentheses.
3. $\varphi \wedge \psi \equiv \neg (\varphi \to \neg \psi)$, $\varphi \vee \psi \equiv \neg \varphi \to \psi$, $\varphi \leftrightarrow \psi \equiv \neg ((\varphi \to \psi) \to \neg (\psi \to \varphi))$, and $\bot \equiv \neg (p \to p)$. By induction on formulas, with @prop:plf-replacement at each step, each formula is equivalent to one in $\neg$ and $\to$.
:::

::: solution exr:plf-compute-table
1. The tables agree with @exr:plf-tautologies.
2. The count is $2^{n-1}$ for each $n$. By @exr:plf-iff-parity, $\overline{v}(\varphi_n) \equiv (n - 1) + v(p_1) + \dots + v(p_n) \pmod 2$, and exactly half of the $2^n$ assignments give each parity.
3. The time grows like $n 2^n$: each step of 2 in $n$ multiplies it by about 4. From $n = 20$ to $n = 40$ the factor is about $2 \cdot 2^{20}$, two million. A table that takes a second at $n = 20$ takes about 24 days at $n = 40$.
:::
