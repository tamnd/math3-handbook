---
title: The proof of the container lemma
---

## One step with triples

We begin with an example. Its hypergraph belongs to the equation $x + y = z$.

::: example ex:hcon-link (From triples to pairs)
Let $V = [7]$, and let the edges of $\mathcal{H}$ be the nine triples $\{x, y, x + y\}$ with $x < y$ and $x + y \le 7$:
$$ 123, \ 134, \ 145, \ 156, \ 167, \ 235, \ 246, \ 257, \ 347 . $$
The number 1 lies in five of them, and each other number lies in at most four. Let $I$ be an independent set. We ask: is $1 \in I$?

If the answer is "no", we exclude 1 and look at the other triples.

If the answer is "yes", then $I$ does not contain both 2 and 3, since $123$ is an edge. In the same way it does not contain $34$, $45$, $56$ or $67$. So $I$ is an independent set in the graph with these five edges. This graph is a path (@fig:hcon-link). The question on triples has become a question on pairs, and one more step of this kind leads to single elements, which are excluded.
:::

::: figure fig:hcon-link {fig=d7-hcon-link width=1}
One step from triples to pairs, for the triples $\{x, y, x + y\}$ in $[7]$. Left: the five triples that contain 1, drawn as triangles. Right: if $1 \in I$, then $I$ contains no two neighbors on the path $2, 3, \dots, 7$.
:::

One answer "yes" gives few pairs, in general. So one step of the proof asks many questions, until there are $b$ answers "yes", and it collects all pairs that come from them. There is a danger. The pairs may be concentrated: a vertex $u$ may lie in many of them. Then the next step excludes $u$ and little else. So we must watch the degrees in the new hypergraph. When a set $T$ has a large degree there, we make no more edges that contain $T$.

## One round

Let $\mathcal{H}$, $V$, $N$, $b$ and $r$ be as in @lem:hcon-container. If $b > N$, we replace $b$ by $N$. Then @eq:hcon-condition still holds, because $\Delta_\ell(\mathcal{H}) \le \Delta_1(\mathcal{H}) \le e(\mathcal{H})/r$ by @eq:hcon-delta-falls. The bound $(k-1)b$ for the fingerprint becomes smaller. So let $b \le N$ from now on. We fix an order of $V$.

In the course of the proof the same pair can come from two different triples. We must count it twice, or the count of edges goes wrong. For $1 \le i \le k$ an *$i$-family* is a finite list of $i$-element subsets of $V$, in which a set can occur several times. We write $e(\mathcal{G})$ for the length of the list, and $d_{\mathcal{G}}(T)$ for the number of members of the list that contain $T$. So a member that occurs three times counts three times. We define $\Delta_\ell(\mathcal{G})$ as before. The hypergraph $\mathcal{H}$ is a $k$-family. A set is independent in $\mathcal{G}$ if it contains no member of $\mathcal{G}$.

The proof makes families $\mathcal{G}_k = \mathcal{H}, \mathcal{G}_{k-1}, \dots, \mathcal{G}_1$, where $\mathcal{G}_i$ is an $i$-family. The bounds for their degrees are
$$ D_\ell^{(i)} = 2^{k-i} \Big( \frac bN \Big)^{k - i + \ell - 1} \frac{e(\mathcal{H})}{r} \qquad (1 \le \ell \le i \le k) . $$ {#eq:hcon-degree-bounds}
For $i = k$ these are the bounds in @eq:hcon-condition. Two relations follow at once from the definition:
$$ D_{\ell+1}^{(i)} = \tfrac12 D_\ell^{(i-1)} , \qquad D_\ell^{(i)} = \frac{N}{2b}\, D_\ell^{(i-1)} \qquad (1 \le \ell \le i - 1) . $$ {#eq:hcon-bounds-relations}

::: algorithm alg:hcon-round (One round of the container lemma)
Input: a number $i$ with $1 \le i \le k$, an $i$-family $\mathcal{G}$ and a set $I \subseteq V$.

1. Start with $\mathcal{A} = \mathcal{G}$, an empty $(i-1)$-family $\mathcal{G}^*$, and $S_i = W_i = \emptyset$.
2. If $\mathcal{A}$ has no member, stop. If $i \ge 2$ and $\lvert S_i \rvert = b$, stop. The output is $S_i$, $W_i$ and $\mathcal{G}^*$.
3. Let $v$ be a vertex of largest degree in $\mathcal{A}$. If there are several, take the first one in the order of $V$.
4. If $v \in I$, put $v$ into $S_i$, and for each member $E$ of $\mathcal{A}$ with $v \in E$ add $E \setminus \{v\}$ to $\mathcal{G}^*$. If $v \notin I$, put $v$ into $W_i$.
5. Delete from $\mathcal{A}$ all members that contain $v$. Then delete from $\mathcal{A}$ all members that contain a *full* set. A set $T$ with $1 \le \lvert T \rvert \le i - 1$ is full if $d_{\mathcal{G}^*}(T) > \frac12 D_{\lvert T \rvert}^{(i-1)}$. Go to step 2.
:::

In step 3 the family $\mathcal{A}$ has a member, so $v$ has positive degree. After step 5 its degree in $\mathcal{A}$ is zero. So no vertex is asked twice in one round, and the round ends. The set $W_i$ is the set of the vertices that the round excludes.

::: lemma lem:hcon-round (What one round does)
Let $1 \le i \le k$, let $\mathcal{G}$ be an $i$-family with $\Delta_\ell(\mathcal{G}) \le D_\ell^{(i)}$ for $1 \le \ell \le i$, and let $I$ be independent in $\mathcal{G}$. Let $S_i$, $W_i$ and $\mathcal{G}^*$ be the output of @alg:hcon-round.

1. $I$ is independent in $\mathcal{G}^*$. If $i = 1$, then $S_1 = \emptyset$ and $\mathcal{G}^*$ has no member.
2. If $i \ge 2$, then $\Delta_\ell(\mathcal{G}^*) \le D_\ell^{(i-1)}$ for $1 \le \ell \le i - 1$.
3. If $i \ge 2$, then
$$ e(\mathcal{G}) \le 2^i\, \frac Nb\, e(\mathcal{G}^*) + \lvert W_i \rvert \, D_1^{(i)} . $$ {#eq:hcon-edge-count}
If $i = 1$, then $e(\mathcal{G}) \le \lvert W_1 \rvert \, D_1^{(1)}$.
:::

::: proof
*Part 1.* A member of $\mathcal{G}^*$ has the form $E \setminus \{v\}$ with $v \in I$ and $E$ in $\mathcal{G}$. If it were a subset of $I$, then $E \subseteq I$, which is not possible. If $i = 1$ and $v$ is asked, then $\{v\}$ is a member of $\mathcal{G}$, so $v \notin I$. Hence there is no answer "yes".

*Part 2.* Let $1 \le \lvert T \rvert = \ell \le i - 1$. How does $d_{\mathcal{G}^*}(T)$ grow? In one use of step 4 the new members that contain $T$ are sets $E \setminus \{v\}$ with $T \subseteq E \setminus \{v\}$. So $E$ contains the set $T \cup \{v\}$ with $\ell + 1$ elements. There are at most $\Delta_{\ell+1}(\mathcal{G}) \le D_{\ell+1}^{(i)} = \frac12 D_\ell^{(i-1)}$ such members. When $T$ becomes full, step 5 deletes all members of $\mathcal{A}$ that contain $T$. After that no new member of $\mathcal{G}^*$ contains $T$. So before the last growth the degree of $T$ was at most $\frac12 D_\ell^{(i-1)}$, and it is at most $D_\ell^{(i-1)}$ at the end.

*Part 3.* Let $i \ge 2$. We sort the members $E$ of $\mathcal{G}$ by their fate.

*(a)* $E$ is deleted since it contains the vertex $v$ of step 3, and $v \in I$. Each such $E$ gives one member of $\mathcal{G}^*$. So there are $e(\mathcal{G}^*)$ of them.

*(b)* $E$ is deleted since it contains $v$, and $v \notin I$. There are at most $\lvert W_i \rvert \, \Delta_1(\mathcal{G}) \le \lvert W_i \rvert \, D_1^{(i)}$ of them.

*(c)* $E$ is deleted since it contains a full set. Let $M_\ell$ be the number of sets with $\ell$ elements that are full at the end. A full set stays full, because degrees in $\mathcal{G}^*$ do not fall. Each member of $\mathcal{G}^*$ has $\binom{i-1}{\ell}$ subsets with $\ell$ elements, so
$$ M_\ell \cdot \tfrac12 D_\ell^{(i-1)} \le \sum_{\lvert T \rvert = \ell} d_{\mathcal{G}^*}(T) = \binom{i-1}{\ell} e(\mathcal{G}^*) . $$
A full set $T$ with $\ell$ elements lies in at most $D_\ell^{(i)} = \frac{N}{2b} D_\ell^{(i-1)}$ members of $\mathcal{G}$. So the number of deleted members is at most
$$ \sum_{\ell=1}^{i-1} M_\ell\, D_\ell^{(i)} \le \sum_{\ell=1}^{i-1} \binom{i-1}{\ell} \frac Nb \, e(\mathcal{G}^*) = (2^{i-1} - 1) \frac Nb \, e(\mathcal{G}^*) . $$

*(d)* $E$ is still in $\mathcal{A}$ at the end. Let $\mathcal{A}'$ be this last family. If it is not empty, there were $b$ answers "yes". Each time the vertex $v$ had the largest degree in the family $\mathcal{A}$ of that moment, and $\mathcal{A}$ only becomes smaller. So each of these $b$ vertices gave at least $\Delta_1(\mathcal{A}')$ members of $\mathcal{G}^*$, and $e(\mathcal{G}^*) \ge b\, \Delta_1(\mathcal{A}')$. The sum of the degrees in $\mathcal{A}'$ is $i\, e(\mathcal{A}') \le N \Delta_1(\mathcal{A}')$. Hence
$$ e(\mathcal{A}') \le \frac{N}{i\, b} \, e(\mathcal{G}^*) . $$

We add the four numbers and use $1 \le N/b$ in (a). The factor of $\frac Nb e(\mathcal{G}^*)$ is at most $1 + (2^{i-1} - 1) + \frac1i \le 2^i$. This is @eq:hcon-edge-count.

Now let $i = 1$. There are no sets $T$ in step 5 and no answers "yes", and the round ends with an empty family $\mathcal{A}$. So only (b) occurs.
:::

The inequality @eq:hcon-edge-count is the heart of the proof. It says that a round succeeds in one of two ways. Either $\mathcal{G}^*$ has many members, at least a fixed part of $\frac bN e(\mathcal{G})$. Or the round excludes many vertices.

## The whole run

The whole algorithm for the set $I$ is as follows. Start with $\mathcal{G}_k = \mathcal{H}$. For $i = k, k-1, \dots, 1$ do one round with $\mathcal{G}_i$ and $I$. If $\lvert W_i \rvert \ge \delta r$, the run ends after this round. If not, let $\mathcal{G}_{i-1}$ be the family $\mathcal{G}^*$ of the round, and go on. Let $S(I)$ be the union of the sets $S_i$, and $W(I)$ the union of the sets $W_i$, over all rounds of the run.

::: proof {of=lem:hcon-container}
Let $I$ be an independent set of $\mathcal{H}$. We have $b \le N$, as explained above. By parts 1 and 2 of @lem:hcon-round and induction, the set $I$ is independent in each family $\mathcal{G}_i$ of the run, and $\Delta_\ell(\mathcal{G}_i) \le D_\ell^{(i)}$ for all $\ell$. So the lemma holds for each round.

*The run excludes many vertices.* We claim that the run ends after a round with $\lvert W_i \rvert \ge \delta r$. Put $\alpha_k = 1$ and $\alpha_{i-1} = 2^{-(i+1)} \alpha_i$ for $i = k, \dots, 2$. We show: if round $i$ takes place, then
$$ e(\mathcal{G}_i) \ge \alpha_i \Big( \frac bN \Big)^{k-i} e(\mathcal{H}) . $$ {#eq:hcon-many-edges}
This is true for $i = k$. Suppose that it is true for some $i$. If $i \ge 2$, then by @eq:hcon-edge-count at least one of the two terms on the right side is at least $\frac12 e(\mathcal{G}_i)$.

If it is the first one, then the new family has
$$ e(\mathcal{G}^*) \ge 2^{-(i+1)}\, \frac bN \, e(\mathcal{G}_i) \ge \alpha_{i-1} \Big( \frac bN \Big)^{k - i + 1} e(\mathcal{H}) $$
members. So @eq:hcon-many-edges holds for $i - 1$ if there is a next round.

If it is the second one, or if $i = 1$, then $\lvert W_i \rvert \ge \frac12 e(\mathcal{G}_i)/D_1^{(i)}$. We insert @eq:hcon-many-edges and $D_1^{(i)} = 2^{k-i} (b/N)^{k-i} e(\mathcal{H})/r$. The powers of $b/N$ cancel, and
$$ \lvert W_i \rvert \ge \alpha_i\, 2^{-(k-i+1)}\, r . $$
Now $\alpha_i = 2^{-c}$ with $c = \sum_{j=i+1}^{k} (j+1)$. So the right side is $2^{-c'} r$ with $c' = c + k - i + 1$, and $c'$ is largest for $i = 1$. There
$$ c' = \sum_{j=2}^{k} (j+1) + k = \frac{k^2 + 5k - 4}{2} \le k(k+1) , $$
because $2k(k+1) - (k^2 + 5k - 4) = k^2 - 3k + 4 > 0$. So $\lvert W_i \rvert \ge \delta r$, and the run ends here. In the round $i = 1$ this case always occurs. This proves the claim.

*Property 1.* Only members of $I$ are put into the sets $S_i$. Each of the rounds $k, \dots, 2$ puts in at most $b$ of them, and round 1 puts in none. So $\lvert S(I) \rvert \le (k-1) b$.

*The fingerprint decides the run.* Let $v$ be a vertex that is asked in some round of the run for $I$. If $v \in I$, then $v \in S(I)$. If $v \notin I$, then $v \notin S(I)$. Now let $J$ be any independent set of $\mathcal{H}$ with the property that
$$ v \in J \iff v \in S(I) \quad \text{for each vertex } v \text{ that is asked in the run for } I . $$ {#eq:hcon-same-answers}
We compare the runs for $I$ and $J$. They start with the same family. As long as the families $\mathcal{A}$ and $\mathcal{G}^*$ and the sets $S_i$ and $W_i$ agree, step 3 takes the same vertex in both runs, and by @eq:hcon-same-answers the answers agree. So all sets and families agree after the step too. The rules for the end of a round and for the end of the run use only these sets. Hence the two runs are equal. In particular $S(J) = S(I)$ and $W(J) = W(I)$.

*The function $f$.* Let $I$ and $J$ be independent sets with $S(I) = S(J)$. A vertex $v$ that is asked in the run for $I$ need not be asked in the run for $J$, so we compare the runs once more. As long as they agree, the next vertex $v$ is the same. It is asked in both runs, so $v \in I$ if and only if $v \in S(I) = S(J)$, and this holds if and only if $v \in J$. So the runs are equal, and $W(I) = W(J)$. Therefore
$$ f(S(I)) = V \setminus W(I) $$
is a good definition. For a set $S$ that is not a fingerprint we put $f(S) = V$.

*Property 2.* The set $W(I)$ contains only vertices outside $I$. So $S(I) \subseteq I \subseteq f(S(I))$. By the claim $\lvert W(I) \rvert \ge \delta r$.

*Property 3.* Let $S(I) \subseteq I' \subseteq I$, and let $v$ be asked in the run for $I$. If $v \in S(I)$, then $v \in I'$. If $v \notin S(I)$, then $v \notin I$, so $v \notin I'$. So @eq:hcon-same-answers holds with $J = I'$, and $S(I') = S(I)$.
:::

The program of this chapter also has this algorithm. It runs it on random hypergraphs with at most 8 vertices for $k = 2$ and $k = 3$, for each $b$ and the largest possible $r$, and for each independent set. All claims of @lem:hcon-round and @lem:hcon-container hold in these 527 cases.

::: remark rem:hcon-order
A vertex can be asked in several rounds. This does no harm, since its answers agree. A vertex outside $f(S)$ was asked and is not in $I$. But a vertex in $f(S)$ may be asked too: these are the members of $S$. All the other members of $f(S)$ were never asked in the run.
:::

::: check chk:hcon-proof
1. In @ex:hcon-link let the answer on 1 be "no". Which triples remain, and which vertex is asked next?
2. In which step of the proof is the rule of the full sets used, and what goes wrong without it?
3. For $k = 2$, how many rounds are there, and what does the second one do?
:::
