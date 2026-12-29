---
title: Now, later, never
---

A club keeps a book of names. Today the book has four names: Ann, Bo, Cy and Dee. Ann and Bo are members of the club, and Cy and Dee are not. Tomorrow two things happen. Cy joins the club, and the club finds out that Ann and Bo are two names of one person. So tomorrow the book has three entries: the person with the names Ann and Bo, Cy, and Dee. @fig:pshf-opening, on the first page of this chapter, shows the two days.

Ask today: "Is Cy a member?" In the world of sets, the answer is yes or no. But this world changes. Today Cy is not a member. Tomorrow Cy is. So the honest answer is "not now, but tomorrow". For Ann the answer is "now", and a member stays a member. For Dee the answer is "never", at least in these two days. A question that we ask today has three answers: now, tomorrow, never.

Look at what we used. We have two sets, one for each day. We have a map from the set of today to the set of tomorrow. It is not injective, since Ann and Bo go to one entry. We also have a part of each set, the members, and the map takes members to members. That is all.

The answer for Cy comes from one question for each later day. On that day, is the entry of Cy a member? The days on which the answer is yes form a set of days, and a later day stays in it. With two days, there are three such sets: both days, only tomorrow, and no day. These are the three answers.

## Three questions

This small example has the three questions of this book in it.

1. What are the truth values of a world that changes? Here there are three at the first day and two at the second. In Section 1.4 we find them for each world of this kind.
2. Which proofs stay correct in such a world? Today "Cy is a member or Cy is not a member" is not true in the strong sense "now". Cy is not a member now, but we cannot say "never". So the law of excluded middle fails, and each proof that uses it needs a second look. Section 1.7 finds the logic that remains.
3. When do two descriptions give the same world? A book of names over two days and a set with one map to a second set are the same data. Later chapters ask this question for worlds that do not look alike.

## Sets that vary

The book of names is a set that varies. Its stages are the two days, and each day has its own set. The sections of a sheaf on a space vary in the same way with the open set (F6, Section 12.2). In each case some stages are later or smaller than others, and an element at one stage gives an element at the next stage.

F6 has a word for this structure: a [[presheaf]] on a small category $\mathcal{C}$ (@def:yon-presheaf). The objects of $\mathcal{C}$ are the stages, and an arrow $f \colon d \to c$ says how to pass from $c$ to $d$. Section 1.2 recalls the definition and fixes the language of stages.

Much of the world of sets survives in the presheaves on $\mathcal{C}$. Each subpresheaf has a map to one fixed presheaf $\Omega$ that classifies it, as each subset $A \subseteq X$ has its map $X \to \{0, 1\}$. But $\Omega$ is not $\{0, 1\}$. For the two days it has three elements at the first day. For graphs it has five values for an edge. The logic of these truth values is not classical, and this is what makes the subject useful.

::: check chk:pshf-opening
1. A third day comes, and on it Dee joins the club. Extend the two sets and the map to three days. What are the possible answers to "is this name a member?", asked on the first day?
2. On the second day we ask "Is Ann the same person as Bo?" What is the answer, asked on the first day?
3. Why must a member of today be a member tomorrow in this model? What changes if people can leave the club?
:::
