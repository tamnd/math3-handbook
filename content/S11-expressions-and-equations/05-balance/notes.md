---
title: Notes
---

## History

For a long time people wrote equations in words. The word "algebra" comes from a book by Muhammad ibn Musa al-Khwarizmi, who worked in Baghdad at the House of Wisdom in the early 800s. His book on solving equations has the title *Hisab al-jabr w'al-muqabala*, and the word al-jabr in this title gives us the word algebra [@oconnor1999a]. Al-jabr means "completion": it removes a subtracted term from an equation. Al-muqabala removes terms of the same kind that occur on both sides [@oconnor1999a]. In the language of this chapter, both are moves that keep the solution set. From $2x - 3 = x + 5$, al-jabr adds $3$ to both sides and gives $2x = x + 8$. Then al-muqabala takes $x$ from both sides and gives $x = 8$.

The Welsh doctor and mathematician Robert Recorde introduced the sign "$=$" in his book *The Whetstone of Witte* of 1557 [@oconnor2002]. He chose two parallel lines of the same length "bicause noe 2 thynges can be moare equalle" [@oconnor2002].

::: note {for=history}
Did you know? Recorde wrote all his books in English, not in Latin or Greek, so that more readers could use them. With them he brought algebra into England. *The Whetstone of Witte* is his book on algebra [@oconnor2002].
:::

The sign "$=$" was not popular at once. Some writers used the sign $\|$, and many used the letters ae, from the Latin word aequalis, into the 1700s [@oconnor2002]. Cajori traces the history of the sign of equality and of its rivals [@cajori1928, Volume 1].

## Where this leads

In Chapter 6 you solve equations with one or two moves, and in Chapter 7 equations with the unknown on both sides, as in the puzzle of the market seller. Chapter 8 adds fractions and brackets. In each chapter the moves are the two moves of @thm:bal-moves, so every solution there is a chain of equivalent equations. Chapter 10 asks the same question for inequalities, where the move by a negative number needs care. Chapter 12 returns to the three kinds of solution set: one number, no number and every number.

In the Lean library Mathlib, the two parts of the theorem have names. The fact that $b + a = c + a$ holds exactly when $b = c$ is called `add_left_inj`. The fact that $a \cdot c = b \cdot c$ holds exactly when $a = b$, for $c \ne 0$, is called `mul_left_inj'` [@mathlib2026].

## Other books

Wu [@wu2020] writes for teachers. He defines an equation as a question about which numbers make a sentence true, and he explains why each move of a solution is allowed. Gelfand and Shen [@gelfand1993] teach algebra with many short problems, and their problems on equations are a good next step after this chapter.
