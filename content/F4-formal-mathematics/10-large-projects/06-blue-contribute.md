---
title: Taking part in a project
---

The projects of this chapter took work from people who were new to Lean. A blueprint makes this possible: it cuts the work into nodes that a newcomer can take one at a time. This section shows the path of one node, from its choice to its merge. @fig:blue-contribute shows the path.

## From a node to a merge

First read the blueprint, not the Lean code. Find a node that is ready and that nobody works on. Read its statement, the nodes that it uses and its proof on paper. If you do not understand the proof on paper, you will not understand it in Lean, so choose another node or ask.

Then claim the node. Each project says where: on its Zulip stream, in an issue of its repository, or in a list of tasks. A claim tells the others that you work on the node, so that two people do not do the same work. Many projects remove a claim after some weeks without news.

::: figure fig:blue-contribute {fig=f4-blue-contribute width=1.0}
The path of one node from its claim to its merge. The steps in blue are yours. The steps in grey are done by others: the maintainers of the project and its automatic checks. An arrow back from review means that you change the code and push again.
:::

Now do the work on a branch of your own copy of the repository:

1. Fork the repository, clone your fork, and make a branch for the node.
2. Get the compiled Mathlib with `lake exe cache get`, as in Chapter 1, so that you do not compile Mathlib yourself.
3. Find the statement of the node. In most projects it is already in Lean, with `sorry` as its proof. If it is not, write the statement first.
4. Replace the `sorry` by a proof. Use the names that the blueprint gives for the nodes that you use.
5. Run `lake build`. It must give no errors and no warning that a declaration uses `sorry` in your node. Check your node with `#print axioms`, as in @def:ide-sorry: `sorryAx` must not be in the list.
6. Push the branch and open a pull request. Say which node it proves.

The project then runs its checks on your pull request, and a maintainer reads it. The review often asks for changes: a better name, a shorter proof, or a lemma that should go to Mathlib. Make the changes and push again. When the pull request is merged, the blueprint gets the mark `\leanok` in the proof of your node. Some projects add the mark by hand, and some do it automatically.

## How to work with others

A project of many people works only when each of them makes the work of the others easier. A few rules help.

- Take one node at a time. Claim the next one when the first one is merged.
- If you stop, say so, and remove your claim. Push the work that you did, because a part of a proof can help the next person.
- Do not change a statement that others use without asking first. A changed statement can break the proofs of all the nodes that use it.
- Keep each pull request small. One node, or a few small lemmas for one node, is easy to review. A large pull request waits for a long time.
- Follow the names and the style of Mathlib. Most projects want their lemmas to go to Mathlib in the end.
- If a step of the proof on paper is wrong or too large, say it on the Zulip stream. The blueprint changes. In the PFR project, the work in Lean found a sign error in the paper in this way.

Mathlib itself works in the same way, without a blueprint. Its maintainers review each pull request, and its rules for names and style are written down. A first contribution to a project is a good way to learn these rules before you contribute to Mathlib.

::: check chk:blue-contribute
1. Why should you read the blueprint before the Lean code?
2. Your node compiles with no error, but `lake build` warns that it uses `sorry`. What do you check next?
3. Why is it better to open two small pull requests than one large one?
:::
