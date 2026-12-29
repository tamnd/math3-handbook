---
title: Incommensurability
---

Book X of the Elements opens with the word that this section studies. In Heath's translation, Definition 1 reads [@heath1908, vol. III, p. 10]:

> Those magnitudes are said to be commensurable which are measured by the same measure, and those incommensurable which cannot have any common measure.

So two magnitudes of one kind are commensurable if some third magnitude measures both, that is, fits a whole number of times into each. Two magnitudes are **incommensurable** if no magnitude measures both. The word speaks of a pair, not of one length. A line is commensurable with one line and incommensurable with another. Euclid's word "rational" in Definition 3 also differs from ours, because it includes lines whose squares are commensurable with the square on a given line (p. 10). This chapter uses "incommensurable" and avoids "rational" for lines.

## The side and the diagonal by descent

The proof of @sec:eucl-opening counted the units in the side and in the diagonal and asked whether the counts are odd or even. A second proof works on the figure. Heath gives it in his note on X.2 [@heath1908, vol. III, pp. 19-20]. @fig:eucl-descent shows its first step.

::: theorem thm:eucl-side-diagonal (The side and the diagonal) {lean="none: Mathlib has irrational_sqrt_two for the modern form, and magnitudes are no Mathlib structure"}
The side and the diagonal of a square are incommensurable.
:::

::: proof
Let $ABCD$ be a square with side $s = AB$ and diagonal $d = AC$. Mark $E$ on $AC$ with $AE = AB$, and draw the line through $E$ at right angles to $AC$. It meets $BC$ at a point $F$.

The triangles $ABF$ and $AEF$ have right angles at $B$ and at $E$. They have the common side $AF$, and $AB = AE$. So they are congruent, and $BF = EF$. The triangle $CEF$ has a right angle at $E$ and an angle at $C$ of half a right angle, because the diagonal halves the right angle of the square. So its angle at $F$ is also half a right angle, and $EF = EC$. Complete the square $CEFG$ on $CE$. Its diagonal is $CF$, and
$$ CE = AC - AE = d - s, \qquad CF = CB - BF = s - (d - s) = 2s - d. $$ {#eq:eucl-descent}

Now suppose that a magnitude $u$ measures both $s$ and $d$, with $d = mu$ and $s = nu$ for whole numbers $m$ and $n$. By @eq:eucl-descent the new square has the side $(m - n)u$ and the diagonal $(2n - m)u$. These numbers are whole numbers, and they are positive, because $d > s$ and $d < 2s$ by the triangle $ABC$. So $u$ measures the side and the diagonal of the new square. Its side count is $m - n$, and $m - n < n$ because $d - s < s$.

Apply the same step to the new square, and again to the next one. Each step gives a square whose side and diagonal $u$ measures, and the side counts form a strictly decreasing sequence of positive whole numbers $n > m - n > \cdots$. Such a sequence cannot go on forever, but the step can always be made. This is a contradiction, so no $u$ measures both $s$ and $d$.
:::

The proof never uses $d^2 = 2s^2$. It uses only congruent triangles, the angles of the square and the fact that a decreasing sequence of positive whole numbers ends. Heath ends the argument in another way. In each step the side falls by more than half, since $d - s < s/2$. So by X.1 (@lem:eucl-x1) there comes "a square as small as we please, the side and diagonal of which are integral multiples of a finite unit: which is absurd" [@heath1908, vol. III, p. 20]. That version needs the axiom of Archimedes; the version with whole numbers does not.

The step reverses. From a square with side $a$ and diagonal $d$, the square with side $a + d$ has diagonal $2a + d$. Apply this rule to the numbers $a = d = 1$, and you get the pairs $(2, 3)$, $(5, 7)$, $(12, 17)$ of @sec:eucl-opening. Heath remarks that this is the link between the proof and the side and diagonal numbers (p. 20). @sec:eucl-anthyphairesis follows this link.

## Theodorus and the roots up to 17

The oldest text that gives incommensurable lines beyond the diagonal is Plato's dialogue Theaetetus, from the fourth century BCE. The young Theaetetus speaks of his teacher, the geometer Theodorus of Cyrene. In Fowler's translation, at 147d [@plato1921, p. 25]:

> Theodorus here was drawing some figures for us in illustration of roots, showing that squares containing three square feet and five square feet are not commensurable in length with the unit of the foot, and so, selecting each one in its turn up to the square containing seventeen square feet; and at that he stopped.

In modern words, the side of a square of area $n$ is incommensurable with the unit for $n = 3, 5, 6, 7, 8, 10, \ldots, 17$, the numbers that are not squares. The passage does not give a proof, and it does not say why Theodorus stopped at 17. Heath reports several attempts to fill the gap [@heath1921v1, pp. 202-209]. One attempt adapts the proof by odd and even to each case. Heath reports two objections: the adaptation is too easy to count as a new discovery, and there is no need to repeat it for each case up to 17. He finds the second objection strong. Zeuthen proposed in 1915 that Theodorus used alternating subtraction, the process of X.2. Heath calls this hypothesis ingenious and notes that Zeuthen himself admits it must remain a hypothesis. @exr:eucl-theodorus asks you to test such a hypothesis.

With @thm:reals-nth-root from N1 we would say that $\sqrt n$ exists for every $n$, and is irrational when $n$ is not a square. Theodorus had lines, not numbers, and he proved each case in turn.

## Hippasus, a legend

@sec:srcm-legends gave the oldest stories about Hippasus. They come from Iamblichus, about 800 years after the events, in versions that disagree on the crime and on the end. A scholium to Book X, which Heath reports, tells the story without a name [@heath1908, vol. III, p. 1]. It says that "the first of the Pythagoreans who made public the investigation of these matters perished in a shipwreck". The writer of the scholium already doubts the story, and conjectures that its authors "perhaps spoke allegorically". This book keeps the story as a legend. The sources show that later readers tied incommensurability to the Pythagoreans. They do not show who found it, or when, or what happened to him.

::: check chk:eucl-incommensurable

1. In the proof, the square of side 5 and diagonal 7 would give a square of side 2 and diagonal 3. Check this, and say why the proof of @thm:eucl-side-diagonal does not apply to the pair 5 and 7.
2. Why are the numbers $m - n$ and $2n - m$ positive?
3. Are 2 and $\sqrt 8$ commensurable? Are $\sqrt 2$ and $\sqrt 8$ commensurable?
:::
