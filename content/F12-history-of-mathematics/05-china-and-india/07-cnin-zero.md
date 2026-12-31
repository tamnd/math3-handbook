---
title: Zero, negative numbers and the Bakhshali manuscript
---

Brahmagupta composed the *Brahmasphutasiddhanta* in 628, which is 129 years after the *Aryabhatiya* if we accept the date 499 [@clark1930, p. xi]. Its chapter XVIII is on algebra, and Colebrooke translated it in 1817. In stanzas 31 to 36 Brahmagupta gives rules for "affirmative" and "negative" quantities and for "cipher", our zero [@colebrooke1817, pp. 339-340]. Here is his rule for products (p. 339):

> The product of a negative quantity and an affirmative is negative; of two negative, is positive; of two affirmative, is affirmative. The product of cipher and negative, or of cipher and affirmative, is nought; of two ciphers, is cipher.

The rules for sums and differences are of the same kind. For example, "Negative, taken from cipher, becomes positive" (p. 339). This is the move of @sec:cnin-fangcheng that takes a number from nothing. The rules for division then say "Cipher, divided by cipher, is nought" (p. 339). A positive or negative number divided by cipher "is a fraction with that for denominator" (p. 340).

## Which rules a field keeps

In modern terms the quantities are the elements of a field, such as $\mathbb{Q}$ or $\mathbb{R}$, and cipher is its zero. A field keeps all of Brahmagupta's rules for sums, differences and products. It keeps none of his rules for division by zero.

::: proposition prop:cnin-zero-rules (Brahmagupta's rules in a field) {lean="none: three one-line consequences of the field axioms, and a counterexample with the numbers 0 and 1"}
Let $F$ be a field.

1. For all $a, b \in F$, $0 \cdot a = 0$ and $(-a)(-b) = ab$.
2. No $z \in F$ satisfies $0 \cdot z = 1$, so $a/0$ has no value in $F$.
3. Extend division by the rule $0/0 = 0$. Then $a/a = 1$ fails at $a = 0$, and the rule $a/b + c/d = (ad + bc)/(bd)$ fails at $a = b = 0$, $c = d = 1$.
:::

::: proof
For 1, $0 \cdot a = (0 + 0)a = 0 \cdot a + 0 \cdot a$, and we subtract $0 \cdot a$ from both sides. Then $(-a)b + ab = (-a + a)b = 0$, so $(-a)b = -(ab)$. Used twice, this gives $(-a)(-b) = -(a(-b)) = -(-(ab)) = ab$. For 2, by 1, $0 \cdot z = 0$, and $0 \ne 1$ is an axiom of a field. For 3, $0/0 = 0 \ne 1$. Also $0/0 + 1/1 = 0 + 1 = 1$, but the rule gives $(0 \cdot 1 + 1 \cdot 0)/(0 \cdot 1) = 0/0 = 0$.
:::

So the rule "Cipher, divided by cipher, is nought" breaks the laws of fractions. Modern algebra leaves $a/0$ without a value. Some proof assistants, the library Mathlib of Lean among them, do set $a/0 = 0$ by convention, so that division is defined everywhere. They pay for it with the hypothesis $a \ne 0$ in laws such as $a/a = 1$.

*What the restatement loses.* The words "affirmative", "negative" and "cipher" are Colebrooke's. The proposition puts the quantities in a field that Brahmagupta did not have. His rules are a list of cases, one for each pair of signs, and the field gives them from a few axioms. The phrase "a fraction with that for denominator" keeps $a/0$ as a written form, and a field has no such form.

## The Bakhshali manuscript

The Bakhshali manuscript is a mathematical text on birch bark, found in 1881. Its radiocarbon ages and their test are in @sec:srcm-dating. Here we follow the claims about its date, and the evidence for each, in the order of publication. @fig:cnin-bakhshali shows them as ranges of years.

1. Before 2017. On 14 September 2017 the Bodleian Libraries recalled that a study by Hayashi had given the probable date "between the 8th and the 12th century" [@bodleian2017].
2. 14 September 2017. The same press release said that radiocarbon dating showed that it "dates from as early as the 3rd or 4th century". It called the manuscript "the world's oldest recorded origin of the zero symbol that we use today" [@bodleian2017]. In 2017 the laboratory had dated folios 16, 17 and 33 [@chivall2024, p. 3]. The press release was not a report, and the report came in 2024.
3. October 2017. Wujastyk, Hayashi, Keller, Montelle and Plofker replied, and noted that the claim came "without peer-review" [@wujastyk2017]. On the logic of dating they wrote:

   > we argue that the earliest dated folio of this manuscript is unlikely to be the date of the whole text. Rather, the latest dateable folio is logically the date of the scribal activity.

4. 2024. The report of the laboratory appeared. A second sample of folio 16 "demonstrated that the initial determination was inaccurate" (p. 3). The five ages fail the test of @ex:srcm-bakhshali-five, and the four without folio 16 pass it (@ex:srcm-bakhshali-four). For these four the calibrated range is 889 to 979 CE (p. 7). This dates the bark, so it is a date after which the writing was done.

::: figure fig:cnin-bakhshali {fig=f12-cnin-bakhshali width=0.85}
Claims about the date of the Bakhshali manuscript. At the top are the earlier view and the date of the press release of 2017 [@bodleian2017]. Below them are the calibrated ranges of five folios (95.4 percent) [@chivall2024, p. 4]. The last bar is the range of the four folios without folio 16 (p. 7). A century is drawn as its hundred years.
:::

The reply of 2017 states a rule of evidence: a text copied over time is dated by its latest folio, not its earliest. We did not open the later study of Houben (2018), so this section does not use it. The case shows how the order of publication matters. The early date reached the news first, and the evidence that corrected it came seven years later.

::: check chk:cnin-zero

1. Prove from the field axioms that $(-1) \cdot (-1) = 1$, and name the rule of Brahmagupta that it matches.
2. Suppose that a field had an element $\infty$ with $1/0 = \infty$, so that $\infty \cdot 0 = 1$. Which part of @prop:cnin-zero-rules does this contradict?
3. In @fig:cnin-bakhshali, does the date of the press release meet any of the five calibrated ranges? Which folio has the latest range?

:::
