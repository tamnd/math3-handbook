---
title: Một đường xu hướng tốt đến đâu?
source: content/S14-linear-functions/09-trend-lines/03-trd-errors.md
source_hash: "8da3dc32"
translator: agent
reviewed_by: ""
---

Không có đường xu hướng nào đi qua tất cả các điểm của dữ liệu thật. Mỗi điểm nằm hơi cao hơn hoặc hơi thấp hơn đường thẳng. Để đánh giá một đường thẳng, ta đo khoảng cách từ mỗi điểm đến nó, theo phương của $y$. Trong mục này, ta cộng các khoảng cách đó cùng với dấu của chúng, và ta tìm xem những đường thẳng nào cho tổng bằng 0.

## Sai số của một điểm

Cho $y = mx + b$ là một đường xu hướng, và $(x_i, y_i)$ là một điểm của dữ liệu. Tại $x_i$, đường thẳng cho ước lượng $mx_i + b$. Sai số của điểm là giá trị dữ liệu trừ đi ước lượng:
$$e_i = y_i - (mx_i + b).$$
Sai số dương khi điểm nằm phía trên đường thẳng, và âm khi điểm nằm phía dưới. Độ lớn của nó là khoảng cách theo phương thẳng đứng từ điểm đến đường thẳng. @fig:trd-errors cho thấy các sai số của tám học sinh với đường thẳng $y = x$.

::: figure fig:trd-errors {fig=s14-trd-errors width=0.6}
Đường xu hướng $y = x$ và tám học sinh. Một đoạn thẳng đứng nối mỗi điểm với đường thẳng. Độ dài của nó là độ lớn của sai số. Các sai số là $2, 0, 2, -4, -1, 4, -2, -1$, và tổng của chúng bằng 0.
:::

::: example ex:trd-errors (Các sai số của y = x)
Với đường thẳng $y = x$, ước lượng tại mỗi sải tay chính là sải tay đó. Học sinh có sải tay 150 cm và chiều cao 152 cm có sai số $152 - 150 = 2$. Học sinh có sải tay 162 cm và chiều cao 158 cm có sai số $158 - 162 = -4$. Cả tám sai số là
$$2, \quad 0, \quad 2, \quad -4, \quad -1, \quad 4, \quad -2, \quad -1.$$
Tổng của chúng là $8 - 8 = 0$. Các sai số dương cân bằng với các sai số âm.
:::

## Khi nào các sai số có tổng bằng 0

Tổng bằng 0 trong ví dụ trên không phải là may mắn. Mệnh đề tiếp theo nói chính xác khi nào điều đó xảy ra.

::: proposition prop:trd-means (Các sai số có tổng bằng 0)
Cho $(x_1, y_1), \dots, (x_n, y_n)$ là các điểm có điểm trung bình $(p, q)$. Với đường thẳng $y = mx + b$, tổng các sai số là
$$e_1 + e_2 + \dots + e_n = n \times (q - (mp + b)).$$
Vậy các sai số có tổng bằng 0 khi và chỉ khi đường thẳng đi qua điểm trung bình.
:::

::: proof
Tổng các sai số là $(y_1 + \dots + y_n) - m(x_1 + \dots + x_n) - nb$. Theo định nghĩa của trung bình cộng, tổng các $y_i$ là $nq$, và tổng các $x_i$ là $np$. Vậy tổng các sai số là $nq - mnp - nb = n(q - (mp + b))$. Vì $n$ khác 0, tổng này bằng 0 khi và chỉ khi $q = mp + b$, tức là khi $(p, q)$ nằm trên đường thẳng.
:::

Cùng với @prop:trd-groups, điều này cho thấy đường thẳng của hai nhóm luôn có các sai số với tổng bằng 0. Một đường thẳng khác qua $(162, 162)$, chẳng hạn $y = \frac{1}{2}x + 81$, cũng có tính chất này. Một đường thẳng không đi qua điểm trung bình thì không có. Với đường thẳng $y = x + 2$, mỗi sai số nhỏ hơn 2 so với sai số tương ứng của $y = x$, nên tổng là $-16$. Điều này khớp với mệnh đề: $8 \times (162 - 164) = -16$.

::: example ex:trd-flat (Một phản ví dụ: tổng bằng 0 là chưa đủ)
Bao lấy đường thẳng nằm ngang $y = 162$ qua điểm trung bình. Các sai số của nó là
$$-10, \quad -8, \quad -2, \quad -4, \quad 1, \quad 8, \quad 4, \quad 11,$$
và tổng của chúng cũng bằng 0. Nhưng đường thẳng của Bao bỏ qua quy luật: nó nói rằng mọi học sinh đều cao khoảng 162 cm, bất kể sải tay là bao nhiêu. Tổng các độ lớn của các sai số của nó là 48, trong khi của $y = x$ là 16. Một đường xu hướng tốt đi qua điểm trung bình và cũng có các sai số nhỏ.
:::

::: pitfall pit:trd-sign (Dấu của một sai số)
Tuan tính sai số của điểm $(162, 158)$ với đường thẳng $y = x$ là $162 - 158 = 4$. Nhưng sai số là giá trị dữ liệu trừ đi ước lượng, $158 - 162 = -4$. Điểm nằm phía dưới đường thẳng, nên sai số âm. Với dấu sai, tổng các sai số không còn bằng 0 nữa, và phép kiểm tra của @prop:trd-means không đạt.
:::

::: check chk:trd-errors
1. Tìm các sai số của các điểm $(1, 4)$, $(2, 4)$ và $(3, 7)$ với đường thẳng $y = 2x + 1$. Tổng của chúng là bao nhiêu?
2. Các điểm $(1, 3)$, $(3, 4)$ và $(5, 8)$ có điểm trung bình $(3, 5)$. Không tính từng sai số, hãy tìm tổng các sai số với đường thẳng $y = x + 1$.
3. Một tập dữ liệu có điểm trung bình $(4, 10)$. Với $b$ nào thì các sai số của đường thẳng $y = 2x + b$ có tổng bằng 0?
4. Với các điểm $(1, 1)$, $(2, 5)$ và $(3, 9)$, hãy so sánh hai đường thẳng $y = 5$ và $y = 4x - 3$. Đường nào là đường xu hướng tốt hơn?
:::
