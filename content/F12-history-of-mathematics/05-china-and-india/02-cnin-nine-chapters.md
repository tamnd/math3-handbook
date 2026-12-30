---
title: The Nine Chapters and their commentaries
---

The Chinese title is *Jiuzhang suanshu*, in Mikami's spelling *Chiu-chang Suan-shu*, and Mikami translates it as "Arithmetic in Nine Sections". He puts it next in age to the *Zhoubi* (his *Chou-pei*), which he does not count as a work on arithmetic. So for him it is the oldest true arithmetical treatise that remains [@mikami1913, pp. 8-9].

## The nine chapters

Mikami describes the chapters in order on pp. 10-22. The table gives each title in pinyin, then in Mikami's Wade-Giles, with his account of its subject.

| | Title | Mikami | Subject, after Mikami | Page |
| --- | --- | --- | --- | --- |
| 1 | fangtian | fang-t'ien | field mensuration: fields that are triangles, quadrangles, circles, segments, sectors, rings | 10 |
| 2 | sumi | su-mi | simple percentage and proportion | 11 |
| 3 | shuaifen | shuai-fen | distribution of property among partners at given rates | 12 |
| 4 | shaoguang | shao-kuang | a side of a rectangle from its area and the other side; square and cube roots | 12 |
| 5 | shanggong | shang-kung | volumes of solids, such as castle walls, dikes, canals and moats | 15 |
| 6 | junshu | chün-shu | "alligation", with problems of pursuit | 16 |
| 7 | yingbuzu | ying-pu-tsu | surplus and deficiency | 16 |
| 8 | fangcheng | fang-ch'eng | systems of linear equations in three or more unknowns | 18 |
| 9 | gougu | kou-ku | the right triangle; twenty-four problems, most of them by the theorem of Pythagoras | 21 |

Each chapter is a list of problems. A problem gives numbers, the answer, and a rule that makes the answer from the numbers. The rule is general in its words, and the problems that Mikami quotes give no proof of it.

## Who wrote it

Mikami takes the story from the preface of Liu Hui [@mikami1913, pp. 9-10]. In it the book is a remnant of old writings. Zhang Cang (Mikami's Chang T'sang) revised it early in the Han dynasty, and Geng Shouchang (Mikami's Ching Ch'ou-ch'ang) revised it again. Zhang Cang died in 152 BCE, and Geng Shouchang was a minister under the Emperor Xuan, who reigned from 73 to 49 BCE (p. 10). Liu Hui wrote his commentary in 263, and Li Chunfeng (Mikami's Li Ch'un-fêng) wrote another in the seventh century (p. 9). How much of the book is due to each editor, and how much is older? Mikami answers that "we have no means of making any decision whatever" (p. 10).

So the text that we read has layers:

1. problems and rules of unknown age, older than the Han editors;
2. the revisions of Zhang Cang and Geng Shouchang, in the second and first centuries BCE;
3. the commentary of Liu Hui, dated 263;
4. the commentary of Li Chunfeng, in the seventh century;
5. the editions and translations through which a modern reader meets all of these.

The layers do not carry labels, so a date for a single problem is a range. The upper end is firm: a problem that Liu Hui comments on is older than 263, because his commentary is dated. The lower end is weak, since for the Han editors we have only Liu Hui's account, written three centuries later.

This is the logic of the terminus post quem in @sec:srcm-dating, turned around. There a carbon date gives the earliest time at which a scribe could write on a leaf. Here a dated commentary gives the latest time at which a problem could enter the text.

## A rule from the seventh chapter

Mikami gives two problems of surplus and deficiency [@mikami1913, p. 16]. In the first, a group of people buy things together. If each person pays 8 pieces, there are 3 too many, and if each pays 7, there are 4 too few. In the second, the people buy hens: at 9 each there are 11 too many, and at 6 each there are 16 too few. Each problem asks for the number of persons and the price. Mikami translates the rule (p. 16):

> Arrange the rates (a and a′) forwarded by the partners in buying things. What surpasses (b), or is deficient (b′), be each arranged below these rates, and then cross multiply with them.

The rule goes on. The sum of the two products is the *shih*, and the sum of surplus and deficiency is the *fa*. Each is divided by the difference of the rates. The quotients are the price and the number of persons. Mikami writes the problem as $y = ax - b$ and $y = a^{\prime}x + b^{\prime}$, with $y$ the price and $x$ the number of persons.

::: proposition prop:cnin-surplus (Surplus and deficiency) {lean="none: a two-line identity about rational numbers that the text proves by hand"}
Let $a > a^{\prime}$, and let $b$ and $b^{\prime}$ be numbers. Suppose that $x$ persons buy a thing at price $y$, and that
$$ ax - y = b, \qquad y - a^{\prime}x = b^{\prime}. $$ {#eq:cnin-surplus}
Then
$$ x = \frac{b + b^{\prime}}{a - a^{\prime}}, \qquad y = \frac{ab^{\prime} + a^{\prime}b}{a - a^{\prime}}. $$
Conversely, these values of $x$ and $y$ satisfy @eq:cnin-surplus.
:::

::: proof
Add the two equations of @eq:cnin-surplus. The price cancels, and $(a - a^{\prime})x = b + b^{\prime}$. Since $a - a^{\prime} \ne 0$, this gives $x$. Then
$$ y = ax - b = \frac{a(b + b^{\prime}) - b(a - a^{\prime})}{a - a^{\prime}} = \frac{ab^{\prime} + a^{\prime}b}{a - a^{\prime}}. $$
For the converse, put these values into @eq:cnin-surplus. The first equation gives $ax - y = (ab + ab^{\prime} - ab^{\prime} - a^{\prime}b)/(a - a^{\prime}) = b$, and the second follows in the same way.
:::

The numerator $ab^{\prime} + a^{\prime}b$ is the rule's cross multiplication: each rate times the number written below the *other* rate. The sum $b + b^{\prime}$ is its *fa*. In the first problem, $a = 8$, $b = 3$, $a^{\prime} = 7$ and $b^{\prime} = 4$. So $x = 7/1 = 7$ persons, and $y = (8 \cdot 4 + 7 \cdot 3)/1 = 53$ pieces. Check: $8 \cdot 7 - 53 = 3$ and $53 - 7 \cdot 7 = 4$.

::: example ex:cnin-hens (The hens)
At 9 each there are 11 too many, and at 6 each there are 16 too few. So $a = 9$, $b = 11$, $a^{\prime} = 6$ and $b^{\prime} = 16$. The *fa* is $11 + 16 = 27$, and the cross products give $9 \cdot 16 + 6 \cdot 11 = 210$. Divide by $9 - 6 = 3$: there are 9 persons, and the hens cost 70. Check: $9 \cdot 9 - 70 = 11$ and $70 - 6 \cdot 9 = 16$.
:::

Mikami's own display has slips: it prints the sum as $ab + a^{\prime}b$, and the numerator of the price as $ab^{\prime} + ab^{\prime}$ (p. 16). The quoted rule and the numbers of both problems agree with $ab^{\prime} + a^{\prime}b$. A translation is one more layer, with its own errors.

*What the restatement loses.* The rule speaks of rates, a surplus and a deficiency, and keeps the two kinds of excess apart. In @prop:cnin-surplus, $b$ and $b^{\prime}$ are any numbers. So two surpluses are the same case with one sign changed, which the rule's words do not show. The proposition says nothing about whole numbers, but the text chooses its numbers so that $x$ is a positive integer.

::: check chk:cnin-nine-chapters

1. Which layer of the text gives the firm upper end of the date of a problem, and why is the lower end weak?
2. Solve the first problem of surplus and deficiency with @prop:cnin-surplus, and check the answer.
3. If each person pays 10, there are 12 too many, and if each pays 8, there are 2 too many. Use @prop:cnin-surplus with a sign to find the persons and the price.

:::
