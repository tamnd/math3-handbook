---
title: The Liquid Tensor Experiment
---

The first large project in Lean did not check an old theorem. It checked a new one, whose author was not sure of it.

## The challenge

Dustin Clausen and Peter Scholze built condensed mathematics, a new foundation for the parts of mathematics that mix algebra with topology. One of its central theorems is about liquid real vector spaces. Its proof was long and delicate, and few people had read it in full. On 5 December 2020 Scholze posted a challenge on the blog of Kevin Buzzard: check this theorem in a proof assistant [@scholze2022]. He wrote that nobody else had dared to look at the details, and that he still had some small doubts. He wanted a machine to remove them. He called the challenge the Liquid Tensor Experiment.

The community of Lean took it up. Johan Commelin led the work, with Adam Topaz as the second main author. They wrote a blueprint of the proof, from the lecture notes of Scholze, and cut it into nodes. The project had two halves. The first goal was Theorem 9.4 of the notes, a technical statement about other objects than the main theorem, which Scholze saw as a strong enough stepping stone. The second half had to show that Theorem 9.4 implies the main theorem. The team proved Theorem 9.4 on 28 May 2021 [@leanliquid2022].

## What the proof taught

On 5 June 2021 Scholze wrote about the first half year [@scholze2021]. The hardest part was now checked, and he had learned from the formal work. The proof on paper used an object that it did not construct, a resolution of Breen and Deligne. Commelin found a way to avoid it, and this made the rest of the argument more explicit and more elementary. Scholze also said that Lean had worked as an assistant: it kept track of the details, so that the people could think about the ideas.

The second half built condensed abelian groups and their homological algebra, so that the whole theorem could be stated and proved. On 14 July 2022 the project was complete, a year and a half after the challenge [@commelin2022]. @fig:blue-lte-growth shows the size of the repository during the work.

::: figure fig:blue-lte-growth {fig=f4-blue-lte-growth width=1.0}
The lines of the Lean files of the Liquid Tensor Experiment at the end of each month, from December 2020 to August 2022, in thousands. The marks show the proof of Theorem 9.4 on 28 May 2021 and the end of the project on 14 July 2022. The data come from the history of the repository.
:::

The curve does not only go up. In June 2021, after the first goal, the files lost about 4000 lines. Then the size grew to almost 100 000 lines, for a theorem whose proof on paper has a few dozen pages. Most of these lines are general theory that the proof needed and that Mathlib did not have yet.

## What it changed

Commelin and Topaz later described their method [@commelin2024]. They stated the main theorem in Lean early, and they stated each large part before its proof. A part with an exact formal statement is an abstraction boundary: people can prove it without knowing how it is used, and others can use it before it is proved. The statement fixes what a part must give, like the specification of a program, and the people on the two sides of it can work at the same time. The blueprint made these boundaries visible.

The project also changed the view of many mathematicians. Before it, few of them thought that a proof assistant could handle research at the front of a field. The news reports of June 2021 made the project known far outside the community of Lean, and the later projects of this chapter built on its methods.

::: check chk:blue-lte
1. Why did Scholze want a formal proof of his own theorem?
2. Why was Theorem 9.4 a good first goal?
3. What is an abstraction boundary, in the words of this section?
:::
