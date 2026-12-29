---
title: Editions and translations
---

Few readers of this book will read cuneiform or medieval Greek. They read an edition, and usually a translation of it. Both stand between the reader and the source, and both make choices.

## Critical editions

::: definition def:srcm-critical-edition (Critical edition) {lean="none: a term of textual scholarship, not a mathematical object"}
A **critical edition** of a text is a printed text that an editor builds from the surviving copies. The editor compares the copies, decides at each place which reading is the oldest, and prints it. The other readings go into a list, the *apparatus*, usually at the foot of the page, so that a reader can check each decision.
:::

The standard edition of the Elements is that of Johan Ludvig Heiberg, published from 1883 to 1888 [@heath1908, vol. I, preface]. It rests on P and the Theonine manuscripts of @sec:srcm-kinds. Since P comes from a text older than Theon's edition, Heiberg could see many of Theon's changes by comparing P with the others. Thomas Heath translated Heiberg's text into English, and he took his account of the manuscripts from Heiberg's introduction [@heath1908, vol. I, p. 46].

An edition is a hypothesis about a lost text, and a good edition shows its evidence. Before Heiberg, editors had only the Theonine text and had to guess where Theon changed it. With P they had a document to compare [@heath1908, vol. I, p. 46].

## Three ways to translate

A translation of a mathematical text can aim at three different things.

1. A *literal* translation follows the words of the original, one by one, as far as the target language allows.
2. A *free* translation gives the sense in the words and the symbols of the reader. It may write an equation where the original has a sentence.
3. A *conformal* translation keeps the structure of the original and fixes one word for each word.

::: definition def:srcm-conformal-translation (Conformal translation) {lean="none: a term of translation practice, not a mathematical object"}
A **conformal translation** renders each word of the original by one fixed word of the target language, renders different words by different words, and keeps the order and the structure of the sentences.
:::

The term is Jens Høyrup's. He describes his translations of Old Babylonian texts as follows [@hoyrup2017, p. 24]:

> they are faithful to the original, in the structure of phrases as well as by using always distinct translations for words that are different in the original and the same translation for the same word every time it occurs

His book is under the licence CC BY-NC-SA 4.0. He also admits the cost: "the conformal translations are far from elegant" [@hoyrup2017, p. 25].

## One problem in two languages

The Old Babylonian tablet BM 13901 holds a series of problems. Høyrup opens his chapter on the basic techniques of the second degree with its first problem, which reads as follows in his conformal translation [@hoyrup2017, p. 39].

> The surface and my confrontation I have heaped: 45′ is it. 1, the projection, you posit. The moiety of 1 you break, 30′ and 30′ you make hold. 15′ to 45′ you join: by 1, 1 is equal. 30′ which you have made hold from the inside of 1 you tear out: 30′ the confrontation.

Here 45′ means $45/60 = 3/4$, and 30′ and 15′ mean $1/2$ and $1/4$. Høyrup reads the "confrontation" as the square configuration parametrized by its side, and the "surface" as the area of that square [@hoyrup2017, p. 39]. The table below puts each step beside its free translation into modern algebra, with $x$ for the side.

| Step | Conformal translation | Modern algebra |
| --- | --- | --- |
| 1 | The surface and my confrontation I have heaped: 45′ is it. | $x^2 + x = \frac{3}{4}$ |
| 2 | 1, the projection, you posit. | the coefficient of $x$ is $1$ |
| 3 | The moiety of 1 you break, 30′ and 30′ you make hold. | $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$ |
| 4 | 15′ to 45′ you join: by 1, 1 is equal. | $\frac{1}{4} + \frac{3}{4} = 1$ and $\sqrt{1} = 1$ |
| 5 | 30′ which you have made hold from the inside of 1 you tear out: 30′ the confrontation. | $x = 1 - \frac{1}{2} = \frac{1}{2}$ |

The right column is the formula for a root of $x^2 + bx = c$, namely $x = \sqrt{(b/2)^2 + c} - b/2$, with $b = 1$ and $c = 3/4$ (@thm:qf-formula). It is correct, and it is shorter. But it loses five things that the left column shows.

1. The words are words of a figure. To "heap" is the addition that the texts use for magnitudes of different kinds, here an area and a side [@hoyrup2017, p. 39]. The "projection" of 1 puts a rectangle of width 1 beside the square, so that the sum becomes an area (p. 40).
2. To "break" the moiety and to "make hold" are moves of cutting a rectangle in two and placing the halves to make a square. @sec:meso-cut-and-paste shows the figure.
3. There is one number in each step and no letter. The text solves this problem, not a class of problems.
4. Only one answer appears, as a length. The negative root $-\frac{3}{2}$ of the modern equation has no place in the text, and Høyrup notes that a negative solution makes no sense in this concrete setting [@hoyrup2017, p. 42].
5. The place value floats. The sign 45 could mean $45/60$ or 45 or $45 \cdot 60$, and the tablet does not say which [@hoyrup2017, p. 14]. Høyrup marks the order of magnitude with a prime, as in 45′. The mark is a convention of the translator, not a sign of the tablet (p. 14).

A free translation is the right tool to check the mathematics, and a conformal translation is the right tool to see how it was done. This book prints both where the difference matters.

::: check chk:srcm-editions

1. An editor finds the reading "9 01" in one copy of a table and "8 01" in another, and only "8 01" is right. Which does the editor print, and where does the other reading go?
2. Solve $x^2 + x = 3/4$ with the formula below the table, and find the second root. Why does the text not give it?
3. A translation renders the same Akkadian verb once by "add" and once by "join". Is it conformal?
:::
