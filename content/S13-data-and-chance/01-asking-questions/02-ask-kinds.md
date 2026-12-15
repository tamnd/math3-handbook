---
title: Words and numbers
---

Mai makes a table about six pupils of her class, in @fig:ask-kinds. For each pupil she writes the way to school, the minutes to school, the number of brothers and sisters, the month of birth and the shoe size. Some answers are words, such as "bus" or "May". The others are numbers. Mai can find the mean of the minutes, but she cannot find the mean of the ways to school. What is the mean of "walk" and "bus"? The kind of data decides what we can do with them.

::: figure fig:ask-kinds {fig=s13-ask-kinds width=1}
Data about six pupils. Each row is one pupil, and each column is one question. The two shaded columns, the way to school and the month of birth, hold categorical data. The other columns hold numerical data.
:::

## Two kinds of data

::: definition def:ask-kinds (Categorical data and numerical data) {lean="none: the school names for data whose values are names of groups and for data whose values are counts or measurements"}
Data are **categorical data** when each data value puts the member of the group into one of a few categories, such as a colour, a month or a way to school. Data are **numerical data** when each data value is a number that counts or measures something, such as the number of pets, a time or a length.
:::

In Mai's table, the way to school and the month of birth are categorical data. The minutes to school, the number of brothers and sisters, and the shoe size are numerical data. The names of the pupils are not data about a question. They only tell the rows apart.

With numerical data we can calculate. We can add the minutes, find their mean, or say that Leo needs 13 minutes more than Mai. With categorical data we can only count. We can say that two of the six pupils come by bus, and that "walk" is as common as "bus" in this table. We cannot add two ways to school.

Numerical data come in two forms. A count, such as the number of brothers and sisters of a pupil, is always a whole number. A measurement, such as a time or a length, can be any number in a range, and we round it to a unit that we choose, such as a minute or a centimetre.

::: example ex:ask-sort-data (Sorting data)
Say whether each set of data is categorical or numerical.

1. The favourite fruit of each pupil of a class.
2. The mass of each apple in a box, in grams.
3. The number of goals in each match of a football season.
4. The colour of each car in a car park.

The data of 1 and 4 are categorical, because each value is a name of a group. The data of 2 and 3 are numerical. The masses are measurements, and the goals are counts.
:::

::: example ex:ask-numbers-names (A non-example: numbers that are names)
Each player of a football team has a number on the shirt, such as 7 or 10. These numbers are categorical data, even though they are written with digits. The number names the player and does not count or measure anything. The mean of the shirt numbers of a team means nothing: two teams can have the same players and different numbers. Telephone numbers, bus routes and house numbers are names of this kind too.
:::

## Choosing the kind

The same question can give data of either kind, by the way that we ask it. "How do you get to school?" gives categorical data. "How many minutes do you need to get to school?" gives numerical data. Sometimes we turn numerical data into categories on purpose, for example "less than 10 minutes", "10 to 19 minutes" and "20 minutes or more". In Chapter 2 we do this to draw a histogram.

::: example ex:ask-plan-kind (What kind of data, and what can we do?)
Sam asks each pupil of his class three questions: "In which month were you born?", "How many books did you read last month?" and "How tall are you, in centimetres?". Say what kind of data each question gives, and one thing that Sam can do with the data.

Step 1. The month of birth is categorical. Sam can count the pupils born in each month, and find the most common month.

Step 2. The number of books is numerical, and it is a count. Sam can find the total number of books and the mean for each pupil.

Step 3. The height is numerical, and it is a measurement. Sam can find the tallest and the shortest pupil, and the difference between their heights.
:::

::: pitfall pit:ask-mean-of-names (A mean of categories)
Minh writes the months of birth of his friends as numbers: January is 1, February is 2, and so on. His friends were born in January, February and December, so he gets the numbers 1, 2 and 12, with the mean 5. He says: "On average, my friends were born in May." But no friend was born near May, and December is next to January. The numbers 1 to 12 only name the months, so the mean of the numbers tells us nothing. Count categorical data, and do not calculate with them.
:::

::: check chk:ask-kinds
1. Is the shoe size of a pupil categorical or numerical? Is the brand of the shoes categorical or numerical?
2. Name one statistical question that gives categorical data and one that gives numerical data, both about pets.
3. Leo adds the house numbers of the pupils of his class and divides by the number of pupils. Why does his answer mean nothing?
4. Is "the number of the bus that each pupil takes" categorical or numerical?
:::
