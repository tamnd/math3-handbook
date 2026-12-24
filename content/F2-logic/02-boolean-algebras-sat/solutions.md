---
title: Solutions
---

## Check yourself

::: answer chk:bool-normal-forms
1. $p \wedge \neg q$ is in both forms (one clause per literal, or one conjunction). $(p \vee q) \wedge \neg r$ is in CNF. $\neg (p \vee q)$ is in neither form, since $\neg$ stands before a disjunction. $(p \wedge q) \vee r$ is in DNF.
2. The rows with value 1 give the DNF $(p \wedge q) \vee (\neg p \wedge \neg q)$. The rows with value 0 are $p = 1, q = 0$ and $p = 0, q = 1$, and they give the CNF $(\neg p \vee q) \wedge (p \vee \neg q)$.
3. $3 \cdot 4 = 12$ clauses.
:::

::: answer chk:bool-complete-sets
1. $p \to q \equiv \neg p \vee q \equiv \neg (p \wedge \neg q) = p \uparrow (q \uparrow q)$.
2. No. By induction, each formula in $\vee$ and $\bot$ has the value 0 when each variable has the value 0, so $\neg p$ has no such formula.
3. No: $0 \to 0 = 1$ but $1 \to 0 = 0$, although $(0, 0) \leq (1, 0)$.
:::

::: answer chk:bool-algebras
1. $\{1, 2\} \cap \{1\} = \{1\}$, and $\{1\} \oplus \{1, 2\} = \{2\}$.
2. $a \wedge (a' \vee b) = (a \wedge a') \vee (a \wedge b) = 0 \vee (a \wedge b) = a \wedge b$.
3. Yes, since $p \wedge q \models p \vee q$. No, since the assignment $p = 1$, $q = 0$ satisfies $p$ and not $q$.
:::

::: answer chk:bool-atoms
1. Only 8 and 16, by @thm:bool-finite-representation: the number is a power of 2.
2. $\{a, c\} = \{a\} \vee \{c\}$.
3. Yes. It keeps $\cap$, since $a \in A \cap C$ exactly when $a \in A$ and $a \in C$, and it keeps complements, since $a \in A'$ exactly when $a \notin A$.
:::

::: answer chk:bool-ultrafilters
1. Three: the sets that contain $a$, those that contain $b$, and those that contain $c$.
2. It is the principal filter of $\{a, b\}$, so it is a filter. It is not an ultrafilter: it contains neither $\{a\}$ nor $\{b, c\}$.
3. The classes of the formulas that the assignment satisfies. It contains the atom $[p \wedge \neg q]$.
:::

::: answer chk:bool-sat
1. $\neg p \vee q$, $\neg p \vee \neg q$ and $r$ are Horn. $p \vee q$ has two positive literals.
2. Mark $p$, then $q$. The rule for $s$ needs $r$, which is never marked. The goal $\neg p \vee \neg q$ has both variables marked, so the answer is "unsatisfiable".
3. $\neg x \vee a \vee b$, $x \vee \neg a$ and $x \vee \neg b$.
:::

::: answer chk:bool-dpll
1. $\{r, \ \neg q \vee \neg r\}$.
2. Only $p$: it occurs only positively, and $q$ and $r$ occur with both signs.
3. There are 3 clauses of the first kind, one for each pigeon, and 3 pairs of pigeons for each of the 2 holes, so $3 + 6 = 9$ clauses.
:::

## Exercises

::: solution exr:bool-normal-forms
1. The table has value 0 exactly when $p = 1$ and $q \wedge r = 0$. DNF: $\neg p \vee (q \wedge r)$. CNF by rewriting: $\neg p \vee (q \wedge r)$ distributes to $(\neg p \vee q) \wedge (\neg p \vee r)$.
2. $\neg (p \to q)$ rewrites to $p \wedge \neg q$, so a DNF is $(p \wedge \neg q) \vee r$ and a CNF is $(p \vee r) \wedge (\neg q \vee r)$.
3. A CNF is $(\neg p \vee q) \wedge (p \vee \neg q) \wedge \neg r$, and a DNF is $(p \wedge q \wedge \neg r) \vee (\neg p \wedge \neg q \wedge \neg r)$. The table method gives the same DNF; it gives the CNF with 6 clauses, one for each row with value 0, which the laws reduce to these 3.
:::

::: solution exr:bool-complete-sets
1. $\{\neg, \to\}$ is complete, since $\psi \vee \chi \equiv \neg \psi \to \chi$ and $\{\neg, \vee\}$ is complete. $\{\vee, \to\}$ is not, by @prop:bool-monotone-incomplete. $\{\wedge, \bot, \neg\}$ is complete, since it contains $\{\neg, \wedge\}$. $\{\leftrightarrow, \bot\}$ is not: its formulas have affine functions by @exr:bool-iff-incomplete.
2. Since $f$ is not constant 1 and monotone, $f(0, \dots, 0) = 0$. For each $a$ with $f(a) = 1$, let $\nu_a$ be the conjunction of the $p_i$ with $a_i = 1$; it is not empty, since $a \neq (0, \dots, 0)$. Let $\delta$ be the disjunction of the $\nu_a$. If $f(b) = 1$, then $b$ satisfies $\nu_b$. If $b$ satisfies $\nu_a$, then $b \geq a$, so $f(b) \geq f(a) = 1$. So $\delta$ has the function $f$.
:::

::: solution exr:bool-small-atoms
1. The atoms are $\{1\}$, $\{2\}$, $\{3\}$, $\{4\}$, and $\{1, 3, 4\} = \{1\} \vee \{3\} \vee \{4\}$.
2. The order is divisibility, so the atoms are the divisors with no divisor other than 1 and themselves: 2, 3 and 5. The isomorphism sends a divisor $d$ to the set of the primes in $\{2, 3, 5\}$ that divide $d$.
3. The element 2 has no complement: $\gcd(2, b) = 1$ and $\operatorname{lcm}(2, b) = 12$ would need $4 \mid b$ and $b$ odd. Also 12 has 6 divisors, which is not a power of 2.
:::

::: solution exr:bool-cnf-blowup
1. By induction on $n$. For $n = 1$, `product` is not used, and $p_1 \wedge q_1$ gives 2 clauses. The CNF of $\varphi_n$ is the product of the CNF of $\varphi_{n-1}$, with $2^{n-1}$ clauses, and the 2 clauses $p_n$ and $q_n$, so it has $2^n$ clauses.
2. $\neg \psi_n$ is equivalent to $(\neg p_1 \wedge \neg q_1) \vee \dots \vee (\neg p_n \wedge \neg q_n)$, which is $\varphi_n$ with each variable replaced by its negation. If $\delta$ is a DNF for $\psi_n$ with $k$ conjunctions, De Morgan's laws turn $\neg \delta$ into a CNF for $\neg \psi_n$ with $k$ clauses. Substituting $\neg p_i$ for $p_i$ and $\neg q_i$ for $q_i$ and deleting double negations gives a CNF for $\varphi_n$ with $k$ clauses (@prop:plf-substitution). So $k \geq 2^n$.
:::

::: solution exr:bool-iff-incomplete
1. $\neg a = 1 + a$, $(a \leftrightarrow b) = 1 + a + b$ and $\bot = 0$, modulo 2.
2. Variables are affine. If $\psi$ and $\chi$ have affine functions $g$ and $h$, then $\neg \psi$ has $1 + g$ and $\psi \leftrightarrow \chi$ has $1 + g + h$, both affine.
3. If $ab = c_0 + c_1 a + c_2 b$ modulo 2 for all $a, b$, then $a = b = 0$ gives $c_0 = 0$, then $a = 1, b = 0$ gives $c_1 = 0$, and $a = 0, b = 1$ gives $c_2 = 0$; but $a = b = 1$ gives $1 = 0$.
:::

::: solution exr:bool-finite-cofinite
1. If $A$ and $C$ are finite, $A \cup C$ is finite. If $A$ is cofinite, $A \cup C \supseteq A$ is cofinite. The complement swaps finite and cofinite. Intersections follow by De Morgan's laws.
2. A set $\{n\}$ has only $\varnothing$ and itself below it. A nonzero $A$ contains some $n$, and then $\{n\} \leq A$; so each nonzero element lies above an atom, and a set with two elements is not an atom.
3. The finite subsets of $\mathbb{N}$ form a countable set (F1, Chapter 10), and so do their complements. $B$ is infinite. If $X$ is finite, $\mathcal{P}(X)$ is finite. If $X$ is infinite, it contains a countably infinite subset $N$, and $\mathcal{P}(X) \supseteq \mathcal{P}(N)$ is uncountable by @thm:cantor-power-set.
:::

::: solution exr:bool-ring
$a \oplus 0 = (a \wedge 1) \vee (a' \wedge 0) = a$, and $a \oplus a = (a \wedge a') \vee (a' \wedge a) = 0$. Also $(a \vee b) \wedge (a \wedge b)' = (a \vee b) \wedge (a' \vee b') = (a \wedge b') \vee (b \wedge a')$ after distributing and deleting $a \wedge a'$ and $b \wedge b'$. The sum is commutative by its form, $\cdot$ is commutative and associative, $1 \cdot a = a$, and $aa = a$ is @prop:bool-laws. For the associativity of $\oplus$ and the distributive law $a(b \oplus c) = ab \oplus ac$, compute in a power set. An element lies in $A \oplus (C \oplus D)$ exactly when it lies in an odd number of the three sets, and the same holds for $(A \oplus C) \oplus D$. Also $A \cap (C \oplus D)$ and $(A \cap C) \oplus (A \cap D)$ both contain the elements of $A$ that lie in exactly one of $C$ and $D$. The negative of $a$ is $a$ itself.

Conversely, in a ring with $aa = a$, $1 + 1 = (1 + 1)^2 = 1 + 1 + 1 + 1$ gives $1 + 1 = 0$, and $(a + b)^2 = a + b$ gives $ab + ba = 0$, so $ab = ba$. Then each axiom is a computation; for example $a \vee a' = a + (1 + a) + a(1 + a) = 1 + a + a = 1$, and $a \wedge a' = a(1 + a) = a + a = 0$.
:::

::: solution exr:bool-dpll-hand
No clause is a unit and no literal is pure. Split on $p$. With $p$ true: the clauses become $q$, $\neg q \vee r$ and $\neg q \vee \neg r$; unit propagation sets $q$, then $r$ and $\neg r$ are units, and the branch closes. With $p$ false: the clauses become $q \vee r$, $\neg q \vee r$ and $\neg r$; unit propagation sets $r$ false, then $q$ and $\neg q$ are units, and the branch closes. The tree has a root and two leaves, both closed, so the clauses are unsatisfiable. The reason: the rules $p \to q \to r \to p$ make the three values equal, the first clause rules out all 0 and the last rules out all 1.
:::

::: solution exr:bool-ultrafilter-char
1. Assume 2, and let $a \vee b \in U$ with $a \notin U$. Then $a' \in U$, so $a' \wedge (a \vee b) = a' \wedge b \in U$, and $b \geq a' \wedge b$ lies in $U$. Assume 3. Since $a \vee a' = 1 \in U$, $a \in U$ or $a' \in U$.
2. Let $U$ be an ultrafilter of a finite $B$ and $u$ the meet of all elements of $U$. Then $u \in U$, so $u \neq 0$, and $U$ is the principal filter of $u$. If $0 \neq b < u$, then $b \notin U$, so $b' \in U$ and $u \leq b'$, so $b \leq u \wedge b' = 0$. So $u$ is an atom.
3. Each ultrafilter that contains $F$ contains $F$, so $F$ lies in the intersection. If $b \notin F$, the filter generated by $F$ and $b'$ is proper: otherwise $u \wedge b' = 0$ for some $u \in F$, so $u \leq b$ and $b \in F$. It lies in an ultrafilter $U$, and $b \notin U$ since $b' \in U$.
:::

::: solution exr:bool-tseitin
Each node gives at most 4 clauses of at most 3 literals, and the root adds one, so there are at most $4m + 1$ clauses. Let $v$ be an assignment on $\operatorname{var}(\varphi)$. The clauses of a node $\psi$ say $x_\psi \leftrightarrow \psi$ with the parts replaced by their variables. So a $w$ that extends $v$ satisfies them exactly when $w(x_\psi)$ is the truth function of the connective applied to the values of the parts. By induction on subformulas, from the leaves up, $w$ satisfies all clauses of the nodes exactly when $w(x_\psi) = \overline{v}(\psi)$ for each $\psi$. So there is exactly one such $w$, and it satisfies the unit clause $x_\varphi$ exactly when $\overline{v}(\varphi) = 1$. Hence a $v$ that satisfies $\varphi$ extends in one way to an assignment that satisfies $T(\varphi)$, and such an assignment restricts to a $v$ with $\overline{v}(\varphi) = w(x_\varphi) = 1$.
:::

::: solution exr:bool-atomless
Let $[\varphi] \neq 0$, so some $v$ satisfies $\varphi$, and let $p$ be a variable not in $\varphi$. Change $v$ at $p$ to get $v_1$ with $v_1(p) = 1$ and $v_0$ with $v_0(p) = 0$; both satisfy $\varphi$ by @prop:plf-coincidence. Then $[\varphi \wedge p] \leq [\varphi]$, it is not 0 since $v_1$ satisfies $\varphi \wedge p$, and it is not $[\varphi]$ since $v_0$ satisfies $\varphi$ and not $\varphi \wedge p$. So $[\varphi]$ is not an atom.
:::

::: solution exr:bool-2sat
1. An edge $\overline{\ell_1} \to \ell_2$ comes from the clause $\ell_1 \vee \ell_2$: an assignment that satisfies the clause and makes $\overline{\ell_1}$ true makes $\ell_2$ true. Follow the path edge by edge.
2. A satisfying assignment makes $p$ or $\neg p$ true, and by part 1 then also the other one, which is impossible.
3. The graph has a symmetry: an edge $\ell \to m$ comes with the edge $\overline{m} \to \overline{\ell}$, so a path from $\ell$ to $m$ gives a path from $\overline{m}$ to $\overline{\ell}$. If for each $p$ at least one of $p \leadsto \neg p$ and $\neg p \leadsto p$ fails, choose a literal $\ell$ with no path to $\overline{\ell}$. The set $R$ of the literals reachable from $\ell$ does not contain a pair $m, \overline{m}$: paths $\ell \leadsto m$ and $\ell \leadsto \overline{m}$ give $m \leadsto \overline{\ell}$ by symmetry, so $\ell \leadsto \overline{\ell}$. Make the literals of $R$ true. A clause $m_1 \vee m_2$ with $m_1$ made false has $\overline{m_1} \in R$ and the edge $\overline{m_1} \to m_2$, so $m_2 \in R$ is true. Delete the satisfied clauses and the set variables; the remaining graph is a subgraph with the same property, and we repeat.
4. The edges include $\neg p \to q$, $q \to p$ (from $p \vee \neg q$), $p \to \neg q$ (from $\neg p \vee \neg q$) and $\neg q \to \neg p$ (from $\neg p \vee q$). So $p \to \neg q \to \neg p$ and $\neg p \to q \to p$: unsatisfiable.
:::

::: solution exr:bool-huntington
1. $x = x \wedge (a \vee a') = (x \wedge a) \vee (x \wedge a') = (y \wedge a) \vee (y \wedge a') = y$.
2. $a \wedge x = a \wedge (a \vee (b \vee c)) = a$ by the absorption law 3 of @prop:bool-laws. And $a \wedge y = (a \wedge (a \vee b)) \vee (a \wedge c) = a \vee (a \wedge c) = a$.
3. $a' \wedge x = (a' \wedge a) \vee (a' \wedge (b \vee c)) = a' \wedge (b \vee c)$. And $a' \wedge (a \vee b) = (a' \wedge a) \vee (a' \wedge b) = a' \wedge b$, so $a' \wedge y = (a' \wedge b) \vee (a' \wedge c) = a' \wedge (b \vee c)$. By part 1, $x = y$. The dual proof gives $a \wedge (b \wedge c) = (a \wedge b) \wedge c$.
:::

::: solution exr:bool-stone-ideals
1. In a ring with $aa = a$, $a \vee b = a \oplus b \oplus ab$, and $b \leq a$ means $b = ab$. So an ideal contains $a \vee b$ for $a, b \in I$, and $b = ba$ for $b \leq a \in I$. Conversely, a set with the three properties contains $ab \leq a$, and $a \oplus b \leq a \vee b$, and $-a = a$.
2. Complement reverses $\leq$ and swaps $\vee$ and $\wedge$ (@prop:bool-laws), so the three properties of $I$ become the three properties of a filter for $\{a' : a \in I\}$, and $I \neq B$ exactly when the filter is proper. The map keeps $\subseteq$, so maximal proper ideals match maximal proper filters.
3. The map $a \mapsto$ the set of maximal ideals that do not contain $a$ is an injective homomorphism into the power set of the set of maximal ideals.
:::

::: solution exr:bool-shannon
1. Series passes when both switches are closed: $1$ exactly when both are 1, the table of $\wedge$. Parallel passes when one of them is closed: the table of $\vee$.
2. For $x = 1$ the right side is $f(1, y) \vee 0 = f(1, y)$, and for $x = 0$ it is $0 \vee f(0, y)$.
3. $(x \wedge y) \vee (x \wedge y') = x \wedge (y \vee y') = x$, and $x \vee (x' \wedge y) = (x \vee x') \wedge (x \vee y) = x \vee y$: two switches in parallel.
:::

::: solution exr:bool-quine
1. If a conjunction $\mu$ in a shortest DNF is not prime, replace it by a shorter implicant $\nu$ made of some of its literals. The new disjunction still implies $f$, and it is implied by the old one since $\mu \models \nu$, so it is a DNF of $f$ with fewer literals, a contradiction.
2. The prime implicants are $p \wedge q$, $p \wedge r$ and $q \wedge r$: each forces two 1s, and no single literal implies the majority. A shortest DNF is $(p \wedge q) \vee (p \wedge r) \vee (q \wedge r)$, and none of the three can be left out.
3. The prime implicants are $p \wedge q$, $\neg p \wedge r$ and $q \wedge r$. The last one implies the function, since $q = r = 1$ gives $q$ for $p = 1$ and $r$ for $p = 0$, and neither $q$ nor $r$ by itself does. It is not needed: $(p \wedge q) \vee (\neg p \wedge r)$ is already a DNF of the function.
:::

::: solution exr:bool-davis-putnam
1. If $w$ satisfies $S$, it satisfies $R$, and for a resolvent of $C$ and $D$, either $w(p) = 1$ and $w$ satisfies $D \setminus \{\neg p\}$, or $w(p) = 0$ and $w$ satisfies $C \setminus \{p\}$. Conversely, let $w$ satisfy $R$ and the resolvents. If $w$ satisfies $C \setminus \{p\}$ for each $C \in S_p$, set $p$ false; then each $D \in S_{\neg p}$ is satisfied. Otherwise some $C \setminus \{p\}$ is false, and each resolvent with it forces $D \setminus \{\neg p\}$ true for each $D \in S_{\neg p}$; set $p$ true.
2. $S_p = \{p \vee q\}$ and $S_{\neg p} = \{\neg p \vee r, \ \neg p \vee \neg r\}$. The resolvents are $q \vee r$ and $q \vee \neg r$, and with $R$ we get five clauses in $q, r, s$. Continue with $q$, and so on; the set stays satisfiable.
3. With $k$ clauses in $S_p$ and $k$ in $S_{\neg p}$, the rule makes $k^2$ resolvents from $2k$ clauses. Splitting keeps only the current branch: each $S|_\ell$ is no larger than $S$, and the depth of the recursion is at most the number of variables.
:::

::: solution exr:bool-compute-dpll
1. The test `TestDPLLAgreesWithTable` of examples/F2/sat does this; it passes.
2. The counts are 1, 3, 11, 47, 239, 1439, 10079 and 80639, as in @fig:bool-pigeonhole.
3. On $P_n$ each order of the splits gives exponential time, by the result of Haken quoted in @sec:bool-dpll. On random CNFs with 213 clauses in 50 variables, the choice of the literal changes the number of calls. A common rule takes a literal that occurs most often in the shortest clauses. The numbers depend on the random inputs.
:::
