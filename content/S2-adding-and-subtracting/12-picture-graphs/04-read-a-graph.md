---
title: Ask the graph
---

A picture graph can answer many questions. Ben's class puts one book picture in a row for each book that the class reads. @fig:pic-books shows one week. Each book picture stands for 1 book.

::: figure fig:pic-books {fig=s2-graph-books width=0.9}
The books that Ben's class reads in one week. Each picture stands for 1 book.
:::

On Thursday the class reads the most books: 7. On Wednesday it reads the fewest: 3. But you can ask more than "most" and "fewest". You can ask "How many in all?" and "How many more?"

::: proposition prop:pic-all-or-more (In all, or how many more)
To find how many in all, add the numbers of the rows. To find how many more one row has than another row, subtract the smaller number from the bigger number.
:::

::: proof (Why it works)
"In all" puts the parts together into one whole, so it is an addition. "How many more" asks for the pictures of the longer row that have no partner in the shorter row. That is the difference of the two numbers, so it is a subtraction.
:::

::: example ex:pic-books-week (How many books in the week?)
Add the five days: $4 + 6 + 3 + 7 + 5$. Look for pairs that make ten: $4 + 6 = 10$ and $3 + 7 = 10$. Then $10 + 10 + 5 = 25$. The class reads 25 books in the week. On Thursday it reads $7 - 3 = 4$ more books than on Wednesday.
:::

::: pitfall pit:pic-add-or-subtract (Read the question to the end)
Kim reads the question "How many more books on Tuesday than on Monday?" She sees the word "more" and adds: $6 + 4 = 10$. But "how many more" asks for the difference, so the answer is $6 - 4 = 2$. Ask yourself: do I put the rows together, or do I compare them?
:::

::: check chk:pic-read
1. In @fig:pic-books, how many books does the class read on Monday and Tuesday together?
2. How many more books on Friday than on Wednesday?
3. On which two days together does the class read 10 books? Find two answers.
:::
