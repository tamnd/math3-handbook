---
title: Bảng đầu vào và đầu ra
source: content/S8-patterns-rules-and-data/04-input-rule-output/02-iro-tables.md
source_hash: "6b16f31a"
translator: agent
reviewed_by: ""
---

Khi bạn cho nhiều số vào một cỗ máy, một cái bảng giúp bạn ghi lại cho khỏi lẫn. Một bảng có các đầu vào ở một hàng và các đầu ra của chúng ở hàng ngay dưới là một **bảng đầu vào và đầu ra**. @fig:iro-table cho thấy cỗ máy “$\times 3$, rồi $+ 1$” cùng bảng của nó.

::: figure fig:iro-table {fig=s8-iro-table width=1}
Cỗ máy “$\times 3$, rồi $+ 1$” và bảng đầu vào và đầu ra của nó. Mỗi đầu vào ở hàng trên có đầu ra của nó ở ngay dưới.
:::

Các đầu ra 4, 7, 10, 13, 16 là số que của các hàng hình vuông ở Chương 2. Đầu vào là số thứ tự của bước, và đầu ra là số que. Vì vậy bảng của một mẫu tăng dần chính là bảng của một cỗ máy.

::: example ex:iro-fill (Điền một bảng)
Cỗ máy “$\times 5$” có bảng sau:

| đầu vào | 1 | 2 | 3 | 4 | 9 |
|---|---|---|---|---|---|
| đầu ra | 5 | 10 | 15 | 20 | 45 |

Các đầu vào không nhất thiết phải theo thứ tự, và không nhất thiết phải tăng mỗi lần 1. Với đầu vào 9, đầu ra là $9 \times 5 = 45$.
:::

::: example ex:iro-shop (Một cái bảng ở cửa hàng)
Mỗi cái bút chì giá 2 nghìn đồng. Cỗ máy là “$\times 2$”: đầu vào là số bút chì, và đầu ra là giá tiền. Đầu vào 3 cho đầu ra 6, và đầu vào 8 cho đầu ra 16.
:::

::: pitfall pit:iro-rows (Nhầm hai hàng)
Ben cho 4 vào cỗ máy “$\times 3$, rồi $+ 1$” và viết 13 vào hàng trên. Hàng trên dành cho các đầu vào. Đầu ra 13 phải viết ở hàng dưới, ngay dưới đầu vào 4.
:::

::: check chk:iro-tables
1. Điền bảng của cỗ máy “$\times 2$, rồi $+ 5$” với các đầu vào 1, 2, 3, 4 và 10.
2. Một bảng có các đầu vào 1, 2, 3 và các đầu ra 10, 20, 30. Một quy tắc phù hợp là gì?
3. Mỗi vé xe buýt giá 3 nghìn đồng. Hãy lập một bảng cho 1 đến 5 vé.
:::
