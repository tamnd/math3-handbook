---
title: Read the problem
---

Many failed attempts at a problem fail in the first five minutes. The solver reads the problem once, starts to compute, and an hour later finds that the work answers another question. The cure is slow reading. G. Pólya splits the work on a problem into four phases: understand the problem, make a plan, carry out the plan, and look back [@polya2014]. @fig:atk-polya-loop draws them as a loop, since a plan that fails sends you back to the problem.

::: figure fig:atk-polya-loop {fig=d11-atk-polya-loop}
The four phases of work on a problem, after Pólya. The work goes round the loop, and the dashed arrow is the plan that fails and must be made again. Most of this chapter is about the first two boxes.
:::

To understand a problem, ask three questions and write down the answers.

1. What is given? List the objects, the numbers and the conditions. Name each object with a letter.
2. What is asked? A number, a proof that something is true, all objects with a property, a strategy in a game?
3. What form does the answer take? A number, a formula in $n$, a set of values of $n$, a yes or a no with a reason?

Writing the answers down takes a minute, and that minute pays for itself. In this section we read one problem slowly and solve it, with the false starts left in.

## A party of five couples

::: example ex:atk-handshake (The handshake puzzle)
Mr and Mrs Smith invite four couples to a party, so ten people are present. Some of them shake hands. Nobody shakes their own hand or the hand of their own partner, and no two people shake hands twice. At the end Mr Smith asks each of the other nine people how many hands they shook, and he gets nine different answers. How many hands did Mrs Smith shake?
:::

This is an old puzzle, told in many books. A first reaction is that the problem gives too little: we do not know who shook whose hand. This reaction is a sign to read again.

**What is given.** There are ten people: five couples, among them the Smiths. A handshake joins two people who are not partners. Nine people, all except Mr Smith, gave nine different numbers. Mr Smith himself gave no answer, so his own count is unknown.

**What is asked.** One number: how many hands Mrs Smith shook. The question takes for granted that this number is the same in every party that fits the conditions. So the answer is a single number, and the proof must show that every possible party gives that number.

**What form the answer takes.** The count of handshakes of one person. Each person can shake the hands of at most 8 others: the 10 people, less the person and the partner. So the answer lies in $\{0, 1, \dots, 8\}$.

The last remark is the first real step. Nine different answers, each in a set of nine numbers, must be the numbers $0, 1, 2, \dots, 8$, each said once. This is the pigeonhole principle of D1 Chapter 4 used in reverse: nine objects in nine boxes with no box used twice fill every box.

## False starts

**A guess.** The answers are $0$ to $8$ and $4$ is in the middle, so perhaps Mrs Smith shook 4 hands. This may be right, but it is not a reason. A middle value is the answer to many questions and the wrong answer to many more.

**The question we can answer.** The person who said 8 shook hands with everyone except that person and the partner. That is strong information. The person who said 0 shook no hands at all. These two facts can meet: if the 8 and the 0 were not partners, the 8 shook the hand of the 0, which is impossible. So **the person who said 8 and the person who said 0 are partners.**

This is the turning point. The extreme answers, 8 and 0, tell us the most, and we have found how they fit together. Chapter 4 makes this into a method, the extremal principle: look first at the largest or the smallest object.

## Solve a smaller party first

Before we go on with ten people, we solve the same problem for a smaller party. Mr and Mrs Smith invite one couple, Ann and Bob, and the three people other than Mr Smith give three different answers. Each person can shake at most $4 - 2 = 2$ hands, so the answers are $0$, $1$ and $2$.

By the argument above, the person who said 2 and the person who said 0 are partners. Mrs Smith's partner is Mr Smith, who gave no answer, so Mrs Smith is neither the 2 nor the 0. So Ann and Bob said 2 and 0, and Mrs Smith said 1. Check that such a party exists: let Ann shake the hands of Mr and Mrs Smith. Then Ann has 2, Bob has 0, Mrs Smith has 1 and Mr Smith has 1.

With two invited couples the answers are $0, 1, 2, 3, 4$. The 4 and the 0 are partners, and they are not Mrs Smith. Now comes the second idea. The person who said 4 shook the hand of everyone except the partner, the 0. So if we send this couple home, everyone who stays loses exactly one handshake: the one with the 4. No one who stays had shaken hands with the 0. The answers of the three people who stay and were asked were $1, 2, 3$, and they become $0, 1, 2$. This is the party with one invited couple, which we have solved: Mrs Smith shook 1 hand in the smaller party, so 2 hands in the party with two couples.

## The solution

The two small cases contain the whole proof. We state it for any number of invited couples.

::: proposition prop:atk-handshake (Couples at a party)
Mr and Mrs Smith invite $n \ge 0$ couples. Nobody shakes the hand of their own partner or their own hand, and no two people shake hands twice. If the $2n + 1$ people other than Mr Smith give $2n + 1$ different numbers when asked how many hands they shook, then Mrs Smith shook exactly $n$ hands.
:::

::: proof
We use [[proof-by-induction|induction]] on $n$. For $n = 0$ only the Smiths are present, and Mrs Smith may not shake her partner's hand, so she shook $0 = n$ hands.

Let $n \ge 1$, and assume the statement for $n - 1$ invited couples. There are $2n + 2$ people, and each can shake at most $2n$ hands, since a person shakes neither their own hand nor the partner's. So the $2n + 1$ different answers are $0, 1, \dots, 2n$, each given once. Let $P$ be the person who said $2n$ and $Q$ the person who said $0$.

The person $P$ shook the hand of every person except $P$ and the partner of $P$. If $Q$ were not the partner of $P$, then $P$ would have shaken the hand of $Q$, and $Q$ would not have said 0. So $P$ and $Q$ are partners. Neither of them is Mrs Smith, because her partner is Mr Smith, who was not asked. So $P$ and $Q$ form one of the invited couples.

Send $P$ and $Q$ home and look at the $2n$ people who stay. Each of them shook the hand of $P$, since only $Q$ did not, and none of them shook the hand of $Q$. So each count drops by exactly 1. The $2n - 1$ people who stay, other than Mr Smith, said $1, 2, \dots, 2n - 1$ before, so now they say $0, 1, \dots, 2n - 2$, which are different. The smaller party has $n - 1$ invited couples and satisfies the conditions, so by the induction hypothesis Mrs Smith shook $n - 1$ hands in it. In the full party she shook one more, the hand of $P$. So she shook $n$ hands.
:::

For the party of the puzzle, $n = 4$, and Mrs Smith shook 4 hands. The guess was right, but only the proof tells us why. The proof tells even more: the induction sends home the couples $8$ and $0$, then $7$ and $1$, then $6$ and $2$, then $5$ and $3$. It also fixes who shook whose hand, as @fig:atk-handshake shows.

::: figure fig:atk-handshake {fig=d11-atk-handshake}
The only party that fits the puzzle. Each person is marked with the number of hands that person shook, and Mr Smith with S. Partners sit side by side, joined by a dashed line. The couples are $8$ and $0$, $7$ and $1$, $6$ and $2$, $5$ and $3$, and Mrs Smith, marked 4, with Mr Smith. Two people shook hands exactly when they are not partners and their numbers add up to at least 9, with S counted as 4.
:::

Look back at the steps. Each came from a question about the text. The form of the answer gave the list $0, 1, \dots, 8$, and the extreme answers gave the couple $8$ and $0$. The missing answer of Mr Smith kept Mrs Smith out of that couple, and the smaller case gave the induction.

::: pitfall pit:atk-wrong-question
A common slip in this puzzle is to count Mr Smith among the people asked. Then there would be ten different answers in $\{0, \dots, 8\}$, which is impossible, and the solver concludes that the problem is wrong. The problem is right; the reading was wrong. Before you decide that a problem has no solution, read it once more, word by word.
:::

::: remark rem:atk-answer-exists
The puzzle promises that the number does not depend on the party. A complete solution should also show that some party fits the conditions; otherwise the statement "Mrs Smith shook 4 hands" is true of no party at all. @fig:atk-handshake is such a party. A problem that asks "find" or "how many" expects both parts, and Section 6 comes back to this.
:::

::: check chk:atk-read
1. In the puzzle, why can no one shake 9 hands?
2. Suppose the Smiths invite three couples and the seven people asked give seven different answers. How many hands did Mrs Smith shake, and who are the partners of the people who said 6 and 5?
3. Suppose the puzzle said that Mr Smith asked all the other nine people and got the answers $0, 1, \dots, 8$, but did not say that nobody shakes the partner's hand. Is the answer still determined? Try the case of one invited couple.
:::
