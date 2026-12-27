---
title: Finite multisets
---

The proof that the free game ends used ordinals. The levels were numbers. What if the levels are other things, for example the inputs of a program that waits for the results of its calls? Two inputs may be incomparable, and then there is no code for a state. But the rule of the game still makes sense, and the game still ends. This section proves it with no ordinals at all, and then it finds the ordinal in the case where the levels have one.

## The order

Let $A$ be a set with a relation $<$. We read $y < x$ as "$y$ is simpler than $x$". A state of the game is a finite multiset $M$ on $A$: a finite collection in which an element can occur more than once. Let $M + K$ be the multiset with all elements of $M$ and of $K$, counted together.

::: definition def:onot-multiset-order (Multiset order) {lean="none: planned in math3-lean, from the relation for one move in Mathlib"}
Let $<$ be a relation on $A$. A *move* takes one element $x$ out of a finite multiset and puts in finitely many elements $y_1, \dots, y_r$ with $y_i < x$ for each $i$, where $r \ge 0$. So it goes from $K + \{x\}$ to $K + \{y_1, \dots, y_r\}$. The **multiset order** on the finite multisets on $A$ is the relation $N <_{\mathrm{m}} M$ that holds if one comes from $M$ to $N$ by one or more moves.
:::

::: example ex:onot-moves (Moves without a linear order)
Let $A$ be the set of the numbers $1, 2, 3, \dots$, and let $y < x$ mean that $y$ divides $x$ and $y \ne x$. From $\{12\}$ a move goes to $\{4, 4, 6\}$, and the next move goes to $\{4, 6, 2, 1, 1\}$. No game leads from $\{12\}$ to $\{5\}$, although $5$ is a smaller number. The multisets $\{4\}$ and $\{6\}$ cannot be compared.
:::

## Each game ends

::: theorem thm:onot-multiset (Multisets over a well-founded relation) {lean="none: planned in math3-lean, from the lemma on one move in Mathlib"}
Let $<$ be a [[well-founded-relation|well-founded]] relation on $A$. Then the multiset order on the finite multisets on $A$ is well-founded. In particular there is no infinite sequence of moves.
:::

The relation need not be linear, and it need not be transitive. The plan of the proof has three steps. We collect the multisets from which all games end into a set $W$. We show that $W$ is closed under adding one element. Then we build each multiset from the empty one.

::: proof
A *result* of $M$ is a multiset to which one move leads from $M$. Call a set $X$ of finite multisets *closed* if it contains each $M$ whose results are all in $X$. Let $W$ be the intersection of all closed sets. $W$ is closed too: if all results of $M$ are in $W$, then they are in each closed set $X$, so $M$ is in each closed $X$, and $M \in W$.

*Step 1: if $a \in A$ and $M \in W$, then $M + \{a\} \in W$.* We use well-founded induction on $a$ (@prop:tfr-well-founded-induction). Suppose that the claim holds for all $b < a$ and all multisets in $W$. Let
$$ X = \{ M \in W : M + \{a\} \in W \} . $$
We show that $X$ is closed. Let $M$ be a multiset whose results are all in $X$. Then they are in $W$, and $M \in W$ since $W$ is closed. We must show $M + \{a\} \in W$, and for this it is enough that all results of $M + \{a\}$ are in $W$. A move from $M + \{a\}$ has one of two forms.

- It takes an element of $M$ out. Then the result is $M' + \{a\}$ with a result $M'$ of $M$. We have $M' \in X$, so $M' + \{a\} \in W$ by the definition of $X$.
- It takes the new element $a$ out. Then the result is $M + \{b_1, \dots, b_r\}$ with $b_i < a$. We know $M \in W$. By the hypothesis of the induction $M + \{b_1\} \in W$, then $M + \{b_1, b_2\} \in W$, and so on. After $r$ steps the result is in $W$.

So $M \in X$, and $X$ is closed. Then $W \subseteq X$, since $W$ is contained in each closed set. This is the claim for $a$.

*Step 2: each finite multiset is in $W$.* The empty multiset has no results, so it is in each closed set. Each other finite multiset comes from the empty one by adding elements one at a time. By step 1 all of them are in $W$.

*Step 3: the multiset order is well-founded.* Let $S$ be a set of finite multisets without a minimal element for $<_{\mathrm{m}}$. We show that $S$ is empty. Let $X$ be the set of all $M$ such that $M \notin S$ and no $N <_{\mathrm{m}} M$ is in $S$. We show that $X$ is closed. Let all results of $M$ be in $X$. If $N <_{\mathrm{m}} M$, then the first of the moves from $M$ to $N$ gives a result $M'$ of $M$, and $N = M'$ or $N <_{\mathrm{m}} M'$. So $N \notin S$. If $M$ were in $S$, it would be a minimal element of $S$. So $M \notin S$, and $M \in X$. Therefore $X$ is closed, and it contains $W$, which is the set of all finite multisets by step 2. So $S$ is empty.

An infinite sequence of moves $M_0, M_1, M_2, \dots$ would give a nonempty set $\{M_0, M_1, \dots\}$ without a minimal element.
:::

Step 1 is the center of the proof. The player can answer one element $a$ with a million elements, but each of them is simpler than $a$, and for simpler elements the claim is known.

## The type over an ordinal

If the levels are ordinals, the multisets are linearly ordered, and we can name the type. The levels $0, 1, 2, \dots$ of @sec:onot-opening gave the ordinals below $\omega^\omega$. Here is the general rule.

::: proposition prop:onot-multiset-type (The type of the multiset order) {lean="none: planned in math3-lean with an own type of codes"}
Let $\alpha$ be an ordinal, and take the set $A = \alpha$ of the ordinals below $\alpha$ with its order. For a finite multiset $M = \{\xi_1, \dots, \xi_k\}$ on $\alpha$ let
$$ h(M) = \omega^{\xi_1} \oplus \dots \oplus \omega^{\xi_k} . $$
Then $h$ is a one-to-one map from the finite multisets on $\alpha$ onto the ordinals below $\omega^\alpha$, and $N <_{\mathrm{m}} M$ if and only if $h(N) < h(M)$. So the multiset order on $\alpha$ is a well-order of the type $\omega^\alpha$.
:::

::: proof
By @def:onot-natural-sum, $h(M)$ is the normal form whose exponents are the elements of $M$ in falling order. An ordinal is below $\omega^\alpha$ if and only if all exponents of its normal form are below $\alpha$, as in part 4 of @prop:onot-natural-sum. By @thm:oar-cantor-normal-form each ordinal has exactly one normal form. So $h$ is one-to-one, and its values are all ordinals below $\omega^\alpha$.

*A move makes $h$ smaller.* Let the move go from $K + \{\xi\}$ to $K + \{\eta_1, \dots, \eta_r\}$ with $\eta_i < \xi$. By part 4 of @prop:onot-natural-sum, $\omega^{\eta_1} \oplus \dots \oplus \omega^{\eta_r} < \omega^\xi$. By part 2 the order stays when $h(K)$ is added on both sides. So $h$ falls in each move, and $N <_{\mathrm{m}} M$ implies $h(N) < h(M)$.

*The converse.* Let $h(N) < h(M)$. Let $\xi$ be the largest element that does not occur equally often in $M$ and $N$. By @lem:onot-count it occurs more often in $M$, say $c$ times in $M$ and $d$ times in $N$ with $d < c$. Start from $M$. Take out all elements below $\xi$, one in each move, with nothing in their place. Take out $c - d - 1$ copies of $\xi$ in the same way. Then take out one more copy of $\xi$ and put in all elements of $N$ that are below $\xi$. The result is $N$. There was at least one move, so $N <_{\mathrm{m}} M$.
:::

The smallest cases are a test. For $\alpha = 0$ there is only the empty multiset, and $\omega^0 = 1$. For $\alpha = 1$ all boxes have the level $0$, a state is a number, and the type is $\omega^1$. For $\alpha = 2$ there are $c_1$ boxes of level 1 and $c_0$ of level 0, and the type is $\omega^2$. If the levels are all codes below $\varepsilon_0$, the type is $\omega^{\varepsilon_0} = \varepsilon_0$: the states have the same type as the levels.

## Programs that stop

::: example ex:onot-ackermann (The Ackermann function stops)
The function of @def:prec-ackermann has the equations $A(0, n) = n + 1$, $A(m + 1, 0) = A(m, 1)$ and $A(m + 1, n + 1) = A(m, A(m + 1, n))$. Why does the computation end?

*By pairs.* Order the pairs $(m, n)$ by the first number, and by the second one if the first ones agree. This is a well-order of the type $\omega^2$, with $(m, n)$ at the place $\omega \cdot m + n$. In each equation the calls on the right have smaller pairs: $(m, 1)$ and $(m + 1, n)$ and $(m, \text{any number})$. So by well-founded induction $A(m, n)$ has a value for each pair.

*By multisets.* A machine keeps a stack of numbers $s_1, \dots, s_k, n$. The last number $n$ is an argument that is ready, and the others wait for their second argument. @alg:prec-ackermann works on the two last numbers. Give the stack this multiset of pairs:
$$ \{ (s_1 + 1, 0), \; \dots, \; (s_{k - 1} + 1, 0), \; (s_k, n) \} . $$ {#eq:onot-stack}
We claim that each step of the machine is one or two moves in the multiset order over the order of pairs.

- If the end of the stack is $m + 1, n + 1$, the new end is $m, m + 1, n$. The pair $(m + 1, n + 1)$ goes out, and $(m + 1, 0)$ and $(m + 1, n)$ come in. Both are smaller.
- If the end is $m + 1, 0$, the new end is $m, 1$. The pair $(m + 1, 0)$ goes out, and $(m, 1)$ comes in.
- If the end is $0, n$, the new end is $n + 1$. The pair $(0, n)$ goes out with nothing in its place. If a number $s$ waits before it, then $(s + 1, 0)$ goes out too, and $(s, n + 1)$ comes in.

By @thm:onot-multiset the machine stops for each input. By @prop:onot-multiset-type the states have ordinals below $\omega^{\omega^2}$. For the stack $1, 1$ they are $\omega^{\omega + 1}$, $\omega^\omega \cdot 2$, $\omega^\omega + \omega$, $\omega^2$ and $0$, and the last number is $A(1, 1) = 3$. For $A(2, 1) = 5$ the machine needs 14 steps, and the test of the program checks that the ordinal falls in each of them.
:::

The first proof uses a smaller ordinal, and it speaks about values. The second proof speaks about states of the machine. It needs no knowledge of the value that a call will return. This is the use that Dershowitz and Manna had in mind for the multiset order [@dershowitzmanna1979]: a program that replaces a waiting call by finitely many simpler calls stops.

::: check chk:onot-multisets

1. Take the order of @ex:onot-moves. Give a game from $\{6\}$ with as many moves as possible, if each move puts in at most two elements.
2. What fails in the theorem if $A$ is the set of the integers with the usual order?
3. Where does the proof use that a move puts in only finitely many elements?
:::
