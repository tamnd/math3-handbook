---
title: Các đường thẳng qua một điểm
source: content/S14-linear-functions/05-parallel-perpendicular/03-ppl-through.md
source_hash: "da80b13e"
translator: agent
reviewed_by: ""
---

Một bác nông dân có một con kênh thẳng và một ngôi nhà ở cạnh kênh. Bác ấy muốn đào con mương ngắn nhất từ ngôi nhà đến con kênh. S12 cho ta biết rằng đường ngắn nhất từ một điểm đến một đường thẳng là đường vuông góc. Vậy bác ấy cần đường thẳng qua ngôi nhà vuông góc với con kênh, và điểm mà nó gặp con kênh. Trong mục này, ta viết phương trình của các đường thẳng qua một điểm cho trước, song song hoặc vuông góc với một đường thẳng cho trước. Sau đó ta dùng chúng để tìm đường ngắn nhất đến một đường thẳng và đường trung trực của một đoạn thẳng.

## Đường thẳng vuông góc qua một điểm

Mục 1 đã tìm đường thẳng song song qua một điểm. Đường thẳng vuông góc cũng dễ viết như vậy, khi ta đã biết hệ số góc của nó.

::: proposition prop:ppl-perp-through (Đường thẳng vuông góc qua một điểm)
Cho $L$ là đường thẳng $y = mx + b$, và cho $P = (x_1, y_1)$ là một điểm bất kỳ.

1. Nếu $m \neq 0$, đường thẳng qua $P$ vuông góc với $L$ là $y - y_1 = -\tfrac{1}{m}(x - x_1)$.
2. Nếu $m = 0$, tức là $L$ nằm ngang, đường thẳng qua $P$ vuông góc với $L$ là đường thẳng đứng $x = x_1$.
:::

::: proof
1. Cho $K$ là đường thẳng $y - y_1 = -\tfrac{1}{m}(x - x_1)$. Nó đi qua $P$, và theo Chương 4, hệ số góc của nó là $-\tfrac{1}{m}$. Vì $m \times (-\tfrac{1}{m}) = -1$, đường thẳng $K$ vuông góc với $L$ theo @thm:ppl-perp. Qua $P$ chỉ có một đường thẳng vuông góc với $L$, theo S12, nên đó là $K$.

2. Đường thẳng $L$ nằm ngang, và đường thẳng đứng $x = x_1$ đi qua $P$. Một đường thẳng nằm ngang và một đường thẳng đứng thì vuông góc, như hai trục tọa độ. Một lần nữa, qua $P$ chỉ có một đường thẳng vuông góc.
:::

@fig:ppl-through cho thấy đường thẳng $y = 2x - 1$, một điểm $P = (7, 3)$, và hai đường thẳng qua $P$: đường thẳng song song và đường thẳng vuông góc.

::: figure fig:ppl-through {fig=s14-ppl-through width=0.6}
Đường thẳng $y = 2x - 1$ và điểm $P = (7, 3)$. Đường nét đứt qua $P$ song song với nó, $y = 2x - 11$. Đường thẳng còn lại qua $P$ vuông góc với nó và gặp nó tại $(3, 5)$, điểm của đường thẳng gần $P$ nhất.
:::

::: example ex:ppl-shortest (Đường ngắn nhất đến một đường thẳng)
Con kênh là đường thẳng $y = 2x - 1$, và ngôi nhà ở $P = (7, 3)$, với đơn vị là 10 m. Tìm điểm của con kênh gần ngôi nhà nhất, và chiều dài của con mương.

Bước 1. Con kênh có hệ số góc 2. Con mương có hệ số góc là số đối của nghịch đảo, $-\tfrac{1}{2}$.

Bước 2. Con mương nằm trên đường thẳng $y - 3 = -\tfrac{1}{2}(x - 7)$, tức là $y = -\tfrac{1}{2}x + \tfrac{13}{2}$.

Bước 3. Con mương gặp con kênh khi $2x - 1 = -\tfrac{1}{2}x + \tfrac{13}{2}$. Cộng $\tfrac{1}{2}x + 1$ vào hai vế: $\tfrac{5}{2}x = \tfrac{15}{2}$, nên $x = 3$. Khi đó $y = 2 \times 3 - 1 = 5$. Điểm gần nhất là $(3, 5)$.

Bước 4. Từ $(7, 3)$ đến $(3, 5)$, độ dời ngang là $-4$ và độ dời dọc là 2. Theo khoảng cách trong mặt phẳng tọa độ của S12, chiều dài là $\sqrt{4^{2} + 2^{2}} = \sqrt{20}$ đơn vị. Với 10 m cho mỗi đơn vị, đó là $\sqrt{20} \times 10 = \sqrt{2000}$ m. Vì $44^{2} = 1936$ và $45^{2} = 2025$, chiều dài này nằm giữa 44 m và 45 m.
:::

Đường thẳng song song qua $P$ dễ hơn: nó có cùng hệ số góc 2, nên nó là $y - 3 = 2(x - 7)$, tức là $y = 2x - 11$.

::: example ex:ppl-vertical-case (Một phản ví dụ)
Tìm đường thẳng qua $(3, -2)$ vuông góc với đường thẳng $x = 5$. Quy tắc “lấy số đối của nghịch đảo của hệ số góc” không áp dụng được, vì đường thẳng đứng $x = 5$ không có hệ số góc. Một đường thẳng vuông góc với một đường thẳng đứng thì nằm ngang. Vậy câu trả lời là $y = -2$. Công thức của @prop:ppl-perp-through cần một đường thẳng có hệ số góc khác 0.
:::

## Trung điểm của một đoạn thẳng

Để tìm đường trung trực của một đoạn thẳng, ta cần điểm ở giữa của nó.

::: proposition prop:ppl-midpoint (Trung điểm)
Cho $A = (x_1, y_1)$ và $B = (x_2, y_2)$ là hai điểm. Điểm
$$M = \left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$$
nằm trên đoạn thẳng $AB$, và nó cách $A$ một khoảng bằng khoảng cách từ nó đến $B$.
:::

::: proof
Từ $A$ đến $M$, quãng đi là $\frac{x_1 + x_2}{2} - x_1 = \frac{x_2 - x_1}{2}$ theo chiều ngang và $\frac{y_2 - y_1}{2}$ lên trên. Từ $M$ đến $B$, quãng đi là $x_2 - \frac{x_1 + x_2}{2} = \frac{x_2 - x_1}{2}$ theo chiều ngang và $\frac{y_2 - y_1}{2}$ lên trên, như nhau. Vậy quãng đi từ $A$ đến $B$ là quãng đi từ $A$ đến $M$ được đi hai lần, và $M$ nằm trên đoạn thẳng $AB$, giữa $A$ và $B$.

Nếu quãng đi không có phần theo chiều ngang hoặc không có phần lên trên, thì $AM$ và $MB$ là hai nửa của một đoạn thẳng nằm ngang hoặc thẳng đứng, và chúng có cùng độ dài. Trong trường hợp còn lại, $AM$ và $MB$ là các cạnh dài của hai tam giác vuông có cùng hai cạnh góc vuông, $\left|\frac{x_2 - x_1}{2}\right|$ và $\left|\frac{y_2 - y_1}{2}\right|$. Theo S12, các tam giác như vậy bằng nhau, nên $AM = MB$.
:::

Trung điểm có tọa độ thứ nhất là trung bình cộng của các tọa độ thứ nhất, và tọa độ thứ hai là trung bình cộng của các tọa độ thứ hai. Ví dụ, trung điểm của $(1, 2)$ và $(5, 4)$ là $\left(\frac{1 + 5}{2}, \frac{2 + 4}{2}\right) = (3, 3)$.

## Đường trung trực

Nhắc lại từ S12 rằng đường trung trực của một đoạn thẳng là đường thẳng qua trung điểm của đoạn thẳng đó và vuông góc với nó. Mỗi điểm của đường thẳng này cách một đầu của đoạn thẳng một khoảng bằng khoảng cách đến đầu kia.

::: example ex:ppl-bisector (Một đường trung trực)
Tìm đường trung trực của đoạn thẳng từ $A = (1, 2)$ đến $B = (5, 4)$. @fig:ppl-bisector cho thấy đường này.

Bước 1. Trung điểm là $M = (3, 3)$.

Bước 2. Hệ số góc của $AB$ là $\frac{4 - 2}{5 - 1} = \tfrac{1}{2}$, nên hệ số góc vuông góc là $-2$.

Bước 3. Đường thẳng qua $M$ với hệ số góc $-2$ là $y - 3 = -2(x - 3)$, tức là $y = -2x + 9$.

Bước 4. Kiểm tra bằng một điểm của đường thẳng, chẳng hạn $C = (4, 1)$. Với khoảng cách của S12, $CA^{2} = 3^{2} + 1^{2} = 10$ và $CB^{2} = 1^{2} + 3^{2} = 10$. Vậy $C$ cách $A$ một khoảng bằng khoảng cách đến $B$.
:::

::: figure fig:ppl-bisector {fig=s14-ppl-bisector width=0.55}
Đoạn thẳng từ $A = (1, 2)$ đến $B = (5, 4)$, trung điểm $M = (3, 3)$ của nó, và đường trung trực $y = -2x + 9$ của nó. Điểm $C = (4, 1)$ của đường trung trực cách $A$ một khoảng bằng khoảng cách đến $B$.
:::

::: pitfall pit:ppl-old-intercept (Tung độ gốc cũ)
Hoa muốn tìm đường thẳng qua $(2, 5)$ vuông góc với $y = 2x + 3$. Bạn ấy viết $y = -\tfrac{1}{2}x + 3$. Bạn ấy đã tìm đúng hệ số góc, nhưng lại giữ tung độ gốc 3 của đường thẳng cũ. Đường thẳng của bạn ấy không đi qua $(2, 5)$, vì $-\tfrac{1}{2} \times 2 + 3 = 2$. Đường thẳng mới có tung độ gốc riêng của nó. Hãy tìm nó từ điểm đã cho bằng dạng điểm và hệ số góc: $y - 5 = -\tfrac{1}{2}(x - 2)$, nên $y = -\tfrac{1}{2}x + 6$.
:::

::: check chk:ppl-through
1. Viết phương trình đường thẳng qua $(2, -1)$ vuông góc với $y = -4x + 3$.
2. Viết phương trình đường thẳng qua $(-3, 4)$ song song với $2x - y = 7$, và đường thẳng qua cùng điểm đó vuông góc với nó.
3. Tìm trung điểm của $(-2, 5)$ và $(6, -1)$.
4. Tìm đường trung trực của đoạn thẳng từ $(0, 0)$ đến $(4, 2)$.
:::
