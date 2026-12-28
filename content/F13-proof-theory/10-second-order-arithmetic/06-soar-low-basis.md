---
title: Paths that know little
---

Kleene's tree has no computable path. Then how much does a path have to know? The proof of König's lemma finds a path if we can ask which nodes have infinitely many nodes above them. With the halting problem $\emptyset'$ as oracle we can do that. We look for a path that knows less.

## Low sets

For each set $X$ we have $\emptyset' \le_T X'$, since $\emptyset \le_T X$ and the jump is monotone (@prop:ahier-jump-monotone). So $\emptyset'$ is the smallest value that a jump can have.

::: definition def:soar-low (Low sets) {lean="none: the jump of a set as an oracle has no name in Mathlib"}
A **low set** is a set $X$ of natural numbers with $X' \le_T \emptyset'$. We also say that $X$ is low.
:::

F5 has this word in @exr:ahier-low. Each computable set is low. A low set may be not computable, but questions of the form "does this program halt, if it can ask about $X$?" are not harder than the same questions without $X$. For us one fact is important.

If $\emptyset' \le_T X$, then $X$ is not low. For then $\emptyset'' \le_T X'$. If $X$ were low, then $\emptyset'' \le_T \emptyset'$ would follow, and this contradicts @thm:ahier-jump.

## Deciding the jump on the way

C. Jockusch and R. Soare proved the **low basis theorem** in 1972: each infinite computable 0-1 tree has a low path [@jockuschsoare1972]. We need a form that can be used again and again, so we start from a low set $X$ in place of a computable one.

::: theorem thm:soar-low-basis (Low basis theorem) {lean="none: the jump of a set as an oracle has no name in Mathlib"}
Let $X$ be low, and let $T$ be an infinite 0-1 tree with $T \le_T X$. Then $T$ has a path $P$ such that $X \oplus P$ is low.
:::

So $P$ is low too, because $P \le_T X \oplus P$. The statement for computable trees is the case $X = \emptyset$. "Basis" is an old word: each tree of this kind has a path in the family of the low sets.

The idea is to decide the jump *before* we know the path. Take a program $e$ that asks about $X$ and about the path. Will it halt on $e$? This depends on the path. So we try to keep only nodes on which it does not halt. Either infinitely many nodes are left, and we go on with these. Or only finitely many are left, and then the program halts on each path. In both cases the question for $e$ is answered for all paths that we can still take.

::: example ex:soar-three-questions (Three questions for one program)
Take the tree $T$ of @ex:soar-level-five, and suppose that no program after number 7 halts. Let $e$ be the program that reads the digits number 3, 4, 5, ... of a path, one digit in each step, and halts as soon as it finds a 1. There are three questions.

1. *For one node $\sigma$: does $e$ halt within $|\sigma|$ steps, if $\sigma$ gives the answers?* A finite test decides this. On the node 00101 it halts after 2 steps, since the digit number 4 is 1. On 00100 it does not halt: it asks for the digit number 5, and the node is too short.
2. *Is the tree of all nodes on which $e$ does not halt still infinite?* Such nodes have only zeros from place 3 on. The levels 0 to 7 of this tree have 1, 2, 4, 2, 2, 2, 2 and 0 nodes. It is finite, because program 3 forces the digit number 3 to be 1.
3. *Does $e$ halt on the path $P$ that we shall take in the end?* Yes, whatever path we take. We keep the whole tree and have the answer.

Now let $e$ start at the digit number 4. Then the levels 0 to 10 of the smaller tree have 1, 2, 4, 2, 4, 4, 4, 2, 2, 2 and 2 nodes, and it goes on with 2. It is infinite. We go on with this smaller tree. On each of its paths the program never halts, and this answers question 3 again.
:::

Question 2 is the important one. "The tree is finite" is a $\Sigma^0_1$ statement: some level is empty. So the oracle $X'$ answers it. @fig:soar-low-basis shows both answers.

::: figure fig:soar-low-basis {fig=f13-soar-low-basis width=0.95}
Two steps of the proof. For the first program the nodes on which it does not halt (dark) end at a finite level. We keep the whole tree. For the second program they go on for ever, and we go on with them only. Above level 7 the light nodes are left out.
:::

::: proof {of=thm:soar-low-basis}
We argue about $\mathbb{N}$, outside the theories, in four steps. For a string $\sigma$ of zeros and ones let $X \oplus \sigma$ be the oracle that answers questions about $2i$ by $X$ and questions about $2i + 1$ by the digit $\sigma(i)$. If a run asks for a digit beyond the end of $\sigma$, we say that it has not halted.

*Step 1: the trees.* For each oracle program $e$ let
$$ U_e = \{ \sigma : \text{program } e \text{ with the oracle } X \oplus \sigma \text{ does not halt on } e \text{ within } |\sigma| \text{ steps} \} . $$
If $\sigma \in U_e$, then each initial segment $\rho$ is in $U_e$. For a run that halts within $|\rho|$ steps with the answers of $\rho$ does the same with the answers of $\sigma$. Now let $T_0 = T$ and
$$ T_{e + 1} = \begin{cases} T_e \cap U_e & \text{if this set is infinite,} \\ T_e & \text{if not.} \end{cases} $$ {#eq:soar-thinner-trees}
By induction, all $T_e$ are infinite trees, and $T_0 \supseteq T_1 \supseteq T_2 \supseteq \dots$.

*Step 2: the path.* Let $T_\infty$ be the set of all nodes that lie in every $T_e$. It is a tree. It has a node on each level $n$: each $T_e$ has at least one of the at most $2^n$ strings of length $n$, and the sets of these strings only get smaller with $e$. So from some $e$ on they do not change, and what stays is not empty. By König's lemma (@thm:psc-konig) $T_\infty$ has a path $P$. It is a path of each $T_e$, and so of $T$.

*Step 3: the jump of $X \oplus P$.* We claim:
$$ e \in (X \oplus P)' \iff T_e \cap U_e \text{ is finite} . $$ {#eq:soar-forced-jump}
Suppose that $T_e \cap U_e$ is infinite. Then $T_{e + 1} \subseteq U_e$, so all initial segments of $P$ are in $U_e$. If program $e$ halted on $e$ with the oracle $X \oplus P$, it would do so after $t$ steps, and it would ask finitely many questions (@prop:ahier-use). An initial segment of $P$ that is long enough, and has length at least $t$, would not be in $U_e$. So $e \notin (X \oplus P)'$. Now suppose that $T_e \cap U_e$ is finite. All initial segments of $P$ are in $T_e$. So one of them, $\sigma$, is not in $U_e$. Then program $e$ halts on $e$ with the oracle $X \oplus \sigma$, and it does the same with $X \oplus P$.

*Step 4: the oracle $\emptyset'$ is enough.* We compute with the oracle $\emptyset'$ one by one for $e = 0, 1, 2, \dots$ whether $T_e \cap U_e$ is finite. We carry along a program that decides $T_e$ with the oracle $X$. From this program and $e$ we can write down two others, by a rule that does not need any oracle. One decides $T_e \cap U_e$ with the oracle $X$. The other one uses it to look for an empty level of $T_e \cap U_e$, and it halts if it finds one. To ask if the second one halts is a question to $X'$ (@thm:ahier-jump), and $X' \le_T \emptyset'$ since $X$ is low. The answer tells us which program decides $T_{e + 1}$, the one for $T_e$ or the one for $T_e \cap U_e$, and we go on.

By @eq:soar-forced-jump these answers decide $(X \oplus P)'$. So $(X \oplus P)' \le_T \emptyset'$, and $X \oplus P$ is low.
:::

Kleene's tree has a low path by this theorem, and the path is not computable. So there are low sets that no program decides.

## WKL₀ is weaker than ACA₀

Now we use the theorem again and again. In each step we add a path through one tree.

::: corollary cor:soar-wkl-not-aca (Weak König's lemma does not give the jump) {lean="none: the proof rests on the low basis theorem, which this library has not stated yet"}
There is an ω-model of $\mathsf{WKL}_0$ in which all sets are low. It does not contain $\emptyset'$. So $\mathsf{WKL}_0$ does not prove $\mathsf{ACA}_0$.
:::

::: proof
The argument is about ω-models.

*The chain.* We build low sets $X_0 \le_T X_1 \le_T X_2 \le_T \dots$. Let $X_0 = \emptyset$. In step $s$ let $s$ be the code of the pair $(i, e)$. The code of a pair is at least as large as its two members, so $i \le s$, and $X_i$ is there already. If the oracle program $e$ with the oracle $X_i$ decides an infinite 0-1 tree $T$, then $T \le_T X_i \le_T X_s$. By @thm:soar-low-basis there is a path $P$ of $T$ such that $X_{s + 1} = X_s \oplus P$ is low. In all other cases let $X_{s + 1} = X_s$.

*The model.* Let $\mathcal{S}$ be the family of all $Y$ with $Y \le_T X_s$ for some $s$. It is a Turing ideal. The first property holds since $\le_T$ is transitive. If $Y \le_T X_s$ and $Z \le_T X_r$ with $s \le r$, then $Y \oplus Z \le_T X_r$. So $\mathcal{S}$ is a model of $\mathsf{RCA}_0$ by @thm:soar-turing-ideals. Let $T \in \mathcal{S}$ be an infinite 0-1 tree. Some program $e$ decides it with some oracle $X_i$. Take the code $s$ of $(i, e)$. In step $s$ we added a path of $T$, so $\mathcal{S}$ contains one. Hence weak König's lemma is true in $\mathcal{S}$.

*No jump.* Each $Y \in \mathcal{S}$ is low, since $Y' \le_T X_s' \le_T \emptyset'$. We saw that $\emptyset'$ is not low. So $\emptyset' \notin \mathcal{S}$. But each ω-model of $\mathsf{ACA}_0$ contains $\emptyset'$ (@sec:soar-aca). So $\mathcal{S}$ is a model of $\mathsf{WKL}_0$ and not of $\mathsf{ACA}_0$.
:::

Together with the last section we have two gaps. The family $\mathrm{REC}$ is a model of $\mathsf{RCA}_0$ and not of $\mathsf{WKL}_0$. The family $\mathcal{S}$ is a model of $\mathsf{WKL}_0$ and not of $\mathsf{ACA}_0$. In particular, the theorem on bounded rising sequences is not provable from the theorem of Heine and Borel over $\mathsf{RCA}_0$.

::: check chk:soar-low-basis

1. In @ex:soar-three-questions, let the program look for a digit 0 from place 3 on. Is the smaller tree finite?
2. Where does the proof of @thm:soar-low-basis use that $X$ is low?
3. Why is it not enough for the corollary to know that each infinite *computable* 0-1 tree has a low path?
:::
