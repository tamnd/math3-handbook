---
title: The PCP theorem
---

All parts are ready. One round makes the graph regular and expanding, amplifies the gap by walks, and brings the alphabet back.

## One round

::: theorem thm:pcpg-round (One round doubles the gap) {lean="none: rests on constraint graphs and expanders, which are not in Mathlib"}
Let $\Sigma_0 = \{0, 1\}^{10}$. There are constants $0 < \gamma < 1$ and $K \geq 1$ and an algorithm in polynomial time with the following properties. The algorithm turns each constraint graph $G$ over $\Sigma_0$ with at least one edge and without loops into a constraint graph $G'$ of the same kind.

1. $|E'| \leq K |E|$.
2. If $\mathrm{UNSAT}(G) = 0$, then $\mathrm{UNSAT}(G') = 0$.
3. $\mathrm{UNSAT}(G') \geq \min \bigl( 2 \, \mathrm{UNSAT}(G), \, \gamma \bigr)$.
:::

::: proof
Apply @lem:pcpg-degree and @lem:pcpg-expanderize to $G$. The result $G_1$ is $d$-regular with $d = 130$, it has $\ell = 65$ loops at each vertex, all of them satisfied by each letter, and $\lambda(G_1) \leq \lambda = 122 + 5\sqrt 2$. Its alphabet is $\Sigma_0$ with $1024$ letters, and
$$ |E_1| \leq 455 \, |E| , \qquad \mathrm{UNSAT}(G_1) \geq \frac{1}{4200} \mathrm{UNSAT}(G) . $$
@thm:pcpg-powering with these four numbers $d, \ell, 1024, \lambda$ gives a constant $\beta > 0$. Now choose $t$ as the least integer with
$$ \beta \sqrt t \geq 2 \cdot 1600 \cdot 4200 = 13\,440\,000 . $$ {#eq:pcpg-t}
The graph $G_1^t$ has at most $2 \cdot 130^{t-1} |E_1|$ edges, and
$$ \mathrm{UNSAT}(G_1^t) \geq \beta \sqrt t \, \min \Bigl( \frac{\mathrm{UNSAT}(G)}{4200} , \frac1t \Bigr) \geq 2 \cdot 1600 \, \min \Bigl( \mathrm{UNSAT}(G), \frac1t \Bigr) . $$
Its alphabet is $\Sigma_0^b$ with $b = 1 + 130 + \dots + 130^t$, so it has $2^h$ letters for $h = 10 b$. Since $t$ is a constant, $G_1^t$ is computed in polynomial time. The composition of @thm:pcpg-composition with this $h$ gives $G'$ over $\Sigma_0$ without loops, and
$$ \mathrm{UNSAT}(G') \geq \frac{1}{1600} \mathrm{UNSAT}(G_1^t) \geq \min \Bigl( 2 \, \mathrm{UNSAT}(G), \frac2t \Bigr) . $$
This is Part 3 with $\gamma = \frac2t$, and $\gamma < 1$ since $\beta < 1$ and so $t$ is large. Part 1 holds with $K = 455 \cdot 2 \cdot 130^{t-1} \cdot K_h$. Each of the four steps keeps the unsat value $0$.
:::

The order of the choices matters, since each constant may depend only on the ones before it.

| step | constant | value | depends on |
| --- | --- | --- | --- |
| 1 | alphabet $\Sigma_0$, tester with $10$ bits, loss $1600$ | $1024$ letters | nothing |
| 2 | $d$, $\ell$, $\lambda$, loss $4200$ | $130$, $65$, $122 + 5 \sqrt 2$ | the expander |
| 3 | $\kappa$ and $\beta$ of @eq:pcpg-beta | about $10^{-46.1}$ and $10^{-187.1}$ | steps 1, 2 |
| 4 | $t$ of @eq:pcpg-t | a number with $389$ digits | steps 1 to 3 |
| 5 | $\gamma = \frac2t$ and $h = 10 (1 + d + \dots + d^t)$ | | steps 1, 2, 4 |
| 6 | $K_h$ and $K$ | | steps 1, 2, 4, 5 |

The loss in step 1 does not depend on $t$. If it did, the choice of $t$ in step 4 would run in a circle. One line on their size: $h$ is a number with more than $10^{388}$ digits, and $K > 2^{2^h}$. So this proof shows that the constants exist, and no real input can be treated with it.

## The main theorem

::: theorem thm:pcpg-main (PCP theorem) {lean="none: rests on constraint graphs and probabilistic verifiers, which are not in Mathlib"}
The following statements hold.

1. $\mathrm{NP} = \mathrm{PCP}(O(\log n), O(1))$.
2. Let $\gamma$ be the constant of @thm:pcpg-round. For each $A \in \mathrm{NP}$ there is a function $x \mapsto G_x$, computed in polynomial time, whose values are constraint graphs over $\Sigma_0$ without loops, with $\mathrm{UNSAT}(G_x) = 0$ for $x \in A$ and $\mathrm{UNSAT}(G_x) \geq \gamma$ for $x \notin A$.
:::

The proof has four steps.

1. Reduce $A$ to the colouring of graphs. A false claim then gives at least one violated edge.
2. Apply the round of @thm:pcpg-round a logarithmic number of times. The gap at least doubles until it reaches $\gamma$.
3. Each round multiplies the size by at most $K$, so the size stays polynomial.
4. Translate the gap into a verifier with @thm:pcpg-equivalence.

::: proof
*Step 1.* By @thm:ckl-colouring there is a reduction in polynomial time from $A$ to 3-COLOURING. Let $x$ be mapped to the graph $H$. If $H$ has no edges, let $G_x$ be one edge with the constraint $\Sigma_0 \times \Sigma_0$. Otherwise take three letters of $\Sigma_0$ as colours, and let $G_0$ be the constraint graph on $H$ whose edges demand two different letters among these three. As in @ex:pcpg-colouring, $\mathrm{UNSAT}(G_0) = 0$ if $x \in A$, and $\mathrm{UNSAT}(G_0) \geq \frac{1}{|E_0|}$ if $x \notin A$.

*Step 2.* Let $G_{i+1}$ be the result of the round for $G_i$, and let $r = \lceil \log_2 |E_0| \rceil$. Put $G_x = G_r$. If $x \in A$, all unsat values are $0$. If $x \notin A$, then by induction
$$ \mathrm{UNSAT}(G_i) \geq \min \Bigl( \frac{2^i}{|E_0|}, \, \gamma \Bigr) , $$
because $\min(2 \min(a, \gamma), \gamma) = \min(2a, \gamma)$. For $i = r$ this is at least $\gamma$.

*Step 3.* For each $i \leq r$
$$ |E_i| \leq K^r |E_0| \leq K \cdot K^{\log_2 |E_0|} \, |E_0| = K |E_0|^{1 + \log_2 K} . $$ {#eq:pcpg-size}
This is a polynomial in $|E_0|$, since $K$ is a constant. In each graph after a composition every vertex has an edge, so there are at most $2|E_i|$ vertices. Each of the $r$ rounds takes a time polynomial in the size of its graph, and all graphs have polynomial size. So the whole function is computed in polynomial time. This proves Statement 2.

*Step 4.* Write each letter of $\Sigma_0$ as ten bits. Then $G_x$ is an instance $I_x$ with $20$ bits in each constraint, and $\mathrm{val}(I_x) = 1 - \mathrm{UNSAT}(G_x)$. So the gap problem with $20$ bits and the gap $\gamma$ is $\mathrm{NP}$-hard, and @thm:pcpg-equivalence gives $\mathrm{NP} \subseteq \mathrm{PCP}(O(\log n), O(1))$. The other inclusion is @prop:pcpg-in-np.
:::

@fig:pcpg-rounds follows the three quantities. The alphabet and the size grow inside a round. At the end of the round the alphabet has its old size, and the size of the graph has grown by at most a constant factor. The gap has at least doubled, or it has reached $\gamma$.

::: figure fig:pcpg-rounds {fig=d14-pcpg-rounds width=0.95}
Gap, size and alphabet over the rounds. The gap starts at one in a million and at least doubles in each round until it reaches $\gamma$. The size grows by at most the factor $K$ in each round. The alphabet is large only inside a round.
:::

For a graph with a million edges and one violated edge, ten doublings lead past one in a thousand, as we counted in @sec:pcpg-opening. The proof uses $\lceil \log_2 10^6 \rceil = 20$ rounds, and then $\gamma$ is reached in any case.

## Satisfiable, or far from it

The last form of the theorem speaks about formulas. It is the start of the next chapter.

::: corollary cor:pcpg-max-three-sat (A gap for $3$-CNF formulas) {lean="none: rests on the PCP theorem, which is not in Mathlib"}
There is an $\varepsilon$ with $0 < \varepsilon < 1$ such that for each $A \in \mathrm{NP}$ there is a function $x \mapsto \varphi_x$, computed in polynomial time, with these properties. Each $\varphi_x$ is a $3$-CNF formula with at least one clause, and each clause has exactly three literals on three different variables.

1. If $x \in A$, then $\varphi_x$ is satisfiable.
2. If $x \notin A$, then each assignment violates at least the part $\varepsilon$ of the clauses of $\varphi_x$.

One can take $\varepsilon = \dfrac{\gamma}{18 \cdot 2^{20}}$ with the $\gamma$ of @thm:pcpg-round.
:::

::: proof
Take $G_x$ from @thm:pcpg-main. For each vertex use ten Boolean variables, the bits of its letter. No edge $e$ of $G_x$ is a loop, so its constraint is about $20$ different variables. It rejects some of the $2^{20}$ words. For each rejected word there is exactly one clause with $20$ literals on these variables that this word violates and all other words satisfy.

Replace each such clause $\lambda_1 \vee \dots \vee \lambda_{20}$ by the $18$ clauses
$$ \lambda_1 \vee \lambda_2 \vee y_1 , \quad \neg y_1 \vee \lambda_3 \vee y_2 , \quad \dots , \quad \neg y_{16} \vee \lambda_{18} \vee y_{17} , \quad \neg y_{17} \vee \lambda_{19} \vee \lambda_{20} $$
with $17$ new variables. If some $\lambda_j$ is true, all $18$ clauses can be satisfied: let $y_i$ be true exactly if $\lambda_1, \dots, \lambda_{i+1}$ are all false. If all $\lambda_j$ are false, then one of the $18$ clauses is violated. For the first $17$ clauses force $y_1, y_2, \dots, y_{17}$ to be true one after the other, and then the last clause fails. The formula $\varphi_x$ has all these clauses. If there are none, since no constraint rejects a word, put $\varphi_x = x_1 \vee x_2 \vee x_3$.

*Part 1.* An assignment of $G_x$ without a violated edge satisfies all clauses with $20$ literals, and the new variables can be chosen.

*Part 2.* Now $\mathrm{UNSAT}(G_x) \geq \gamma > 0$, so $\varphi_x$ has clauses from $G_x$. An assignment of all variables gives a letter to each vertex. At least $\gamma |E|$ edges are violated, and each of them has a clause with $20$ literals that is violated, and so a violated clause of $\varphi_x$. In total there are at most $18 \cdot 2^{20} |E|$ clauses.
:::

So the promise problem "satisfiable against at most the part $1 - \varepsilon$ of the clauses" is $\mathrm{NP}$-hard for formulas of this form. This is a statement about approximation. Suppose that a polynomial-time algorithm finds for each satisfiable formula with three different variables in each clause an assignment that satisfies more than the part $1 - \varepsilon$ of the clauses. Run it on $\varphi_x$ and count. Then we can decide $A$, and $\mathrm{P} = \mathrm{NP}$. On the other hand, @thm:drnd-max-sat finds an assignment that satisfies at least the part $\frac78$ of the clauses, satisfiable or not. Our $\varepsilon$ is far below $\frac18$.

::: check chk:pcpg-proof
1. How many rounds does the proof use for a graph with $|E_0| = 1000$ edges?
2. Why must $K$ not depend on the graph?
3. How many clauses with three literals come from an edge whose constraint is "the two letters are equal"?
:::
