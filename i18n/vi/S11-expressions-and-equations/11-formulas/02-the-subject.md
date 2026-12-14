---
title: Biến chính của một công thức
source: content/S11-expressions-and-equations/11-formulas/02-the-subject.md
source_hash: "0829bdc6"
translator: agent
reviewed_by: ""
---

Một tấm thảm có diện tích $24$ mét vuông và chiều dài $6$ m. Tấm thảm rộng bao nhiêu? Công thức $A = lw$ cho diện tích từ các cạnh, nhưng ở đây ta biết diện tích và cần tìm một cạnh. @fig:for-area-rect cho thấy tấm thảm.

::: figure fig:for-area-rect {fig=s11-for-area-rect width=0.55}
Một tấm thảm có diện tích $A = 24$ và chiều dài $l = 6$. Chiều rộng là số hàng: $24$ ô vuông xếp thành các hàng $6$ ô thì được $4$ hàng.
:::

Ta thay các số vào công thức: $24 = 6w$. Đây là một [[equation]] có một ẩn, và ta giải nó như trong Chương 6: chia hai vế cho 6, ta được $w = 4$. Nếu có nhiều tấm thảm, ta có thể làm phép chia ấy một lần với các chữ, và được một công thức cho $w$.

::: definition def:for-subject (Biến chính của công thức) {lean="none: a word of school language for the letter that stands on its own on the left"}
Chữ đứng riêng một mình ở một vế của công thức, thường là vế trái, là **biến chính** của công thức. **Đổi biến chính** là biến đổi công thức thành một công thức tương đương có một chữ khác làm biến chính.
:::

Biến chính của $A = lw$ là $A$. Biến chính của $F = 1.8C + 32$ là $F$. Một công thức cho ta biến chính của nó khi ta biết các chữ còn lại. Để tìm một chữ khác, bạn đổi biến chính.

## Chữ và số đặt cạnh nhau

Để đổi biến chính, bạn dùng các bước biến đổi một phương trình thành [[equivalent-equations]]. Bạn làm cùng một việc với cả hai vế. Các chữ không phải là biến chính mới thì được xem như các số. @fig:for-side-by-side đổi biến chính của $A = lw$ thành $w$, đặt cạnh phương trình $15 = 5w$ của hình chữ nhật trong @fig:for-rectangle.

::: figure fig:for-side-by-side {fig=s11-for-side-by-side width=0.75}
Cùng các bước với số và với chữ. (a) Bắt đầu. (b) Chia hai vế cho số đứng trước $w$. (c) Rút gọn. (d) Đổi chiều phương trình, để $w$ nằm ở vế trái.
:::

Vậy $w = \frac{A}{l}$. Với tấm thảm, $w = \frac{24}{6} = 4$ m, như trước. Trong mỗi hàng của hình, hai cột có cùng một dạng. Bước “chia hai vế cho $l$” cần $l \ne 0$, cũng như bước “chia cho 5” cần $5 \ne 0$. Một hình chữ nhật có $l > 0$, nên bước này được phép.

## Làm ngược các bước theo thứ tự ngược lại

Công thức $F = 1.8C + 32$ tạo ra $F$ từ $C$ qua hai bước: nhân với $1.8$, rồi cộng $32$. Để lấy lại $C$, ta làm ngược các bước bằng các phép toán ngược của chúng, theo thứ tự ngược lại. @fig:for-temp-machine cho thấy hai hàng máy.

::: figure fig:for-temp-machine {fig=s11-for-temp-machine width=0.75}
(a) Công thức $F = 1.8C + 32$ dưới dạng hai cái máy, và các máy làm ngược lại chúng, theo thứ tự ngược lại. (b) Hai hàng máy với $C = 100$: đi xuôi đến $212$, và đi ngược về $100$.
:::

::: example ex:for-temp-subject (Lấy C làm biến chính)
Đổi biến chính của $F = 1.8C + 32$ thành $C$.

$$
\begin{aligned} F&=1.8C+32&& \text{bắt đầu}\\ F-32&=1.8C&& \text{trừ 32}\\ \frac{F-32}{1.8}&=C&& \text{chia cho 1.8}\\ C&=\frac{F-32}{1.8}&& \text{đổi chiều} \end{aligned}
$$

Thử lại với những số bạn đã biết: $F = 212$ cho $C = \frac{180}{1.8} = 100$. Hãy che vế phải và làm lại các bước.
:::

Bây giờ Sam có thể nướng bánh. Với $F = 350$, công thức cho $C = \frac{350 - 32}{1.8} = \frac{318}{1.8} \approx 176.7$. Sam đặt lò ở khoảng $177$ độ C. Đây là số có dấu chấm hỏi trong @fig:for-opening.

Các bước ấy dùng được cho mọi công thức có dạng này. Ta phát biểu chúng một lần bằng chữ.

::: proposition prop:for-linear-subject (Đổi biến chính của y = ax + b)
Cho $a$, $b$, $x$, $y$ là các số với $a \ne 0$. Khi đó $y = ax + b$ đúng khi và chỉ khi $x = \frac{y - b}{a}$ đúng.
:::

::: proof
Giả sử $y = ax + b$. Trừ $b$ ở hai vế: $y - b = ax$. Chia hai vế cho $a$, điều này được phép vì $a \ne 0$: $\frac{y - b}{a} = x$. Bây giờ giả sử $x = \frac{y - b}{a}$. Nhân hai vế với $a$: $ax = y - b$. Cộng $b$ vào hai vế: $ax + b = y$. Vậy mỗi phương trình suy ra từ phương trình kia.
:::

::: lean prop:for-linear-subject
:::

Với $F = 1.8C + 32$, lấy $a = 1.8$ và $b = 32$. Mệnh đề lại cho $C = \frac{F - 32}{1.8}$.

::: example ex:for-perimeter-subject (Lấy w làm biến chính của công thức chu vi)
Đổi biến chính của $P = 2l + 2w$ thành $w$.

$$
\begin{aligned} P&=2l+2w&& \text{bắt đầu}\\ P-2l&=2w&& \text{trừ } 2l\\ \frac{P-2l}{2}&=w&& \text{chia cho 2}\\ w&=\frac{P-2l}{2}&& \text{đổi chiều} \end{aligned}
$$

Thử lại với @fig:for-rectangle: $P = 16$ và $l = 5$ cho $w = \frac{16 - 10}{2} = 3$. Đúng như vậy.
:::

::: pitfall pit:for-wrong-order (Làm ngược bước cuối cùng trước)
Một số người học viết $C = \frac{F}{1.8} - 32$. Cách này làm ngược phép nhân trước và phép cộng sau, tức là sai thứ tự. Thử với $F = 212$: bạn được $\frac{212}{1.8} - 32 \approx 85.8$, không phải $100$. Trong $F = 1.8C + 32$, bước cuối cùng là “cộng 32”, nên bước đầu tiên khi đi ngược là “trừ 32”.
:::

::: check chk:for-subject
1. Biến chính của $d = vt$ là gì? Của $C = 3 + 2k$ là gì?
2. Đổi biến chính của $P = 4s$ thành $s$.
3. Đổi biến chính của $C = 3 + 2k$ thành $k$. Thử lại với $C = 15$ và $k = 6$.
4. Dùng $C = \frac{F - 32}{1.8}$ để tìm $C$ với $F = 50$.
:::
