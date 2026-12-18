---
title: Write the solution
---

At a competition, a judge gives points for what is written on your paper, not for what you know. The judge does not see your tables or your false starts, and a friend or a study group who reads your solution has only the page too. So a solved problem is not finished until another person can check the solution line by line. This section says what such a solution contains, and shows a weak write-up and a good one of the same problem.

## What a solution contains

A problem that asks "find all $n$ such that ..." or "how many ..." has an answer, and a complete solution has three parts.

1. **The answer**, stated at the start, in a form that leaves no doubt: "the numbers $n$ with $n \equiv 0$ or $3 \pmod 4$", not "multiples of 4 and some others".
2. **The proof that the answer works.** For each claimed value, show that it has the property, usually by a construction that the reader can check.
3. **The proof that nothing else works.** Show that every value with the property is in the answer. This part is often the harder one, and the part that weak solutions leave out.

A problem that asks "prove that ..." has no answer to state, but the other rules are the same. Every step has a reason, and the reason is written down. Every letter is defined before it is used. A case split names all its cases and treats each of them. A fact that is standard (the pigeonhole principle, the handshake lemma, a formula of D1) may be quoted by name; a fact that you found yourself must be proved.

## A problem and two write-ups

::: example ex:atk-equal-split-problem (Two sets with equal sums)
Find all positive integers $n$ such that the set $\{1, 2, \dots, n\}$ can be split into two sets with the same sum.
:::

Small cases first. For $n = 1, 2$ it fails. For $n = 3$: $\{1, 2\}$ and $\{3\}$. For $n = 4$: $\{1, 4\}$ and $\{2, 3\}$. For $n = 5, 6$ it fails, since the total $15$ or $21$ is odd. For $n = 7$: $\{1, 2, 4, 7\}$ and $\{3, 5, 6\}$, both with sum 14. For $n = 8$: $\{1, 4, 5, 8\}$ and $\{2, 3, 6, 7\}$. The table suggests that $n$ works when $n$ leaves the remainder 0 or 3 on division by 4.

Here is a weak write-up of this solution, of the kind that judges see often.

::: example ex:atk-bad-solution (A weak write-up)
"The sum is $n(n+1)/2$, which has to be even. We try small cases: 3 works ($1 + 2 = 3$), 4 works ($1 + 4 = 2 + 3$), 7 and 8 work. 5 and 6 don't work. So the answer is $n = 4k$ or $4k + 3$. For the other ones the sum is odd, so it is impossible."
:::

It has the right answer, and every sentence in it is true. A judge would still give it few points.

- The answer comes last and is written as "$n = 4k$ or $4k + 3$" with no range for $k$. Is $n = 0$ included? Is $k = 0$ allowed in $4k + 3$?
- The proof that the values work consists of four examples. Four examples do not show that $n = 100$ or $n = 1003$ works. This is the pitfall of Section 2 again: a table is not a proof.
- The proof that nothing else works says "the sum is odd" without showing why $n(n + 1)/2$ is odd exactly when $n \equiv 1$ or $2 \pmod 4$.
- The reason "the sum has to be even" is stated without its own reason: the total is twice the sum of one set.

Here is a complete write-up. It keeps the order of the three parts.

::: proposition prop:atk-equal-split (Equal sums)
The set $\{1, 2, \dots, n\}$ can be split into two sets with the same sum if and only if $n \equiv 0 \pmod 4$ or $n \equiv 3 \pmod 4$.
:::

::: proof
**The answer.** The integers $n \ge 1$ that leave the remainder 0 or 3 on division by 4.

**Nothing else works.** Suppose $\{1, \dots, n\} = A \cup B$ with $A \cap B = \emptyset$ and the same sum $s$ in $A$ and in $B$. Then $2s = 1 + 2 + \dots + n = n(n+1)/2$, so $n(n+1)/2$ is even, that is, $4$ divides $n(n+1)$. Of the two consecutive numbers $n$ and $n + 1$ one is odd, so 4 divides the other one. If $4 \mid n$, then $n \equiv 0 \pmod 4$. If $4 \mid n + 1$, then $n \equiv 3 \pmod 4$.

**These values work.** First let $n = 4q$ with $q \ge 1$. Cut $\{1, \dots, n\}$ into the $q$ blocks $\{a, a + 1, a + 2, a + 3\}$ with $a = 1, 5, 9, \dots, n - 3$. In each block, put $a$ and $a + 3$ into $A$ and $a + 1$ and $a + 2$ into $B$. Both pairs have the sum $2a + 3$, so each block adds the same amount to $A$ and to $B$, and the sums of $A$ and $B$ are equal.

Now let $n = 4q + 3$ with $q \ge 0$. Put 1 and 2 into $A$ and 3 into $B$; both get the sum 3. Cut the rest, $\{4, \dots, n\}$, into the $q$ blocks $\{a, \dots, a + 3\}$ with $a = 4, 8, \dots, n - 3$, and split each block as before. Again the sums of $A$ and $B$ are equal.
:::

::: lean prop:atk-equal-split
:::

@fig:atk-split shows the construction for $n = 8$ and $n = 11$.

::: figure fig:atk-split {fig=d11-atk-split}
The splits of the proof of @prop:atk-equal-split for $n = 8$ and $n = 11$. The tinted cells form one set and the white cells the other. In each block of four, the outer two numbers go to one set and the inner two to the other. For $n = 11$ the first three numbers form the start $1 + 2 = 3$.
:::

The good write-up is not much longer than the weak one. It differs in that each claim is backed: the answer has a clear range, each case of the construction is described for every $n$, and the parity argument has its reason.

## Habits for the write-up

- **Draft and final copy are different texts.** The order in which you found the solution is rarely the best order to present it. In the write-up the general construction comes first, and the small cases disappear.
- **Name the cases.** "Case 1: $n$ even. Case 2: $n$ odd." A reader should never have to guess whether a case is missing.
- **Check the edges.** Small $n$, $n = 0$ if allowed, empty sets, equality in an inequality. The construction for $n = 4q + 3$ above must work for $q = 0$, where there are no blocks, and it does.
- **Read it as the reader.** When you finish, read the write-up as if you had never seen the problem, and mark each place where you had to think back to your draft. Each mark is a missing sentence.

The last habit is the "look back" of @fig:atk-polya-loop. Pólya also asks, when you look back, whether you can see the result at a glance, use it for another problem, or get it in a different way [@polya2014]. For the equal sums, a different way is to build the sets greedily: go down from $n$ and put each number into the set with the smaller sum. The exercises ask whether this always works.

::: check chk:atk-write
1. In the proof of @prop:atk-equal-split, give the sets $A$ and $B$ for $n = 12$.
2. A solution says: "For $n \ge 3$ the inequality holds, since it holds for $n = 3, 4, 5$, and the left side grows faster than the right side." What is missing?
3. Write the answer to @ex:atk-handshake in the form of @prop:atk-equal-split's proof: the answer first, then the reasons.
:::
