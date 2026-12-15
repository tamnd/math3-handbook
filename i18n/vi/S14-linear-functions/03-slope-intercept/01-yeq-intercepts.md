---
title: Chỗ một đường thẳng cắt các trục
source: content/S14-linear-functions/03-slope-intercept/01-yeq-intercepts.md
source_hash: "0d4e5bc0"
translator: agent
reviewed_by: ""
---

Một chiếc taxi tính 3 khi bạn lên xe, và 2 cho mỗi ki-lô-mét. Tiền cước cho một cuốc xe dài $x$ km là $y = 2x + 3$. Với một cuốc xe dài 0 km, tiền cước là 3. Trên đồ thị, đây là điểm $(0, 3)$, nơi đường thẳng cắt trục thẳng đứng. Số 3 là giá trị ban đầu của câu chuyện. Một đường thẳng không thẳng đứng cắt trục thẳng đứng tại đúng một điểm, và điểm đó được đặt tên.

## Tung độ gốc và hoành độ giao điểm với trục hoành

::: definition def:yeq-intercepts (Tung độ gốc và hoành độ giao điểm với trục hoành) {lean="none: the school names for the second coordinate of the meeting point with the vertical axis and the first coordinate of the meeting point with the horizontal axis"}
Cho $L$ là một đường thẳng trong mặt phẳng tọa độ. Nếu $L$ cắt trục thẳng đứng tại đúng một điểm $(0, b)$, số $b$ là **tung độ gốc** của $L$. Nếu $L$ cắt trục nằm ngang tại đúng một điểm $(a, 0)$, số $a$ là **hoành độ giao điểm với trục hoành** của $L$.
:::

Tung độ gốc và hoành độ giao điểm với trục hoành là các số, không phải các điểm. Tung độ gốc 3 của đường thẳng taxi thuộc về điểm $(0, 3)$. Trên trục thẳng đứng, tọa độ thứ nhất luôn bằng 0, nên một số 3 là đủ để gọi tên điểm đó. Trên trục nằm ngang, tọa độ thứ hai luôn bằng 0.

@fig:yeq-intercepts cho thấy một đường thẳng có cả hai số này. Hầu hết các đường thẳng đều có cả hai. Một đường thẳng nằm ngang như $y = 4$ không bao giờ cắt trục nằm ngang, nên nó không có hoành độ giao điểm với trục hoành. Một đường thẳng đứng như $x = -2$ không có tung độ gốc. Một đường thẳng đi qua gốc tọa độ có hoành độ giao điểm với trục hoành 0 và tung độ gốc 0.

::: figure fig:yeq-intercepts {fig=s14-yeq-intercepts width=0.55}
Đường thẳng $y = -\tfrac{1}{2}x + 2$. Nó cắt trục thẳng đứng tại $(0, 2)$, nên tung độ gốc của nó là 2. Nó cắt trục nằm ngang tại $(4, 0)$, nên hoành độ giao điểm với trục hoành của nó là 4.
:::

## Tung độ gốc và hoành độ giao điểm với trục hoành của y = mx + b

Với một đường thẳng cho bởi một phương trình, ta tìm tung độ gốc và hoành độ giao điểm với trục hoành bằng một chút đại số. Các điểm trên trục thẳng đứng là các điểm có tọa độ thứ nhất bằng 0. Các điểm trên trục nằm ngang là các điểm có tọa độ thứ hai bằng 0.

::: proposition prop:yeq-y-intercept (Tung độ gốc của y = mx + b)
Tung độ gốc của đường thẳng $y = mx + b$ là $b$.
:::

::: proof
Một điểm của trục thẳng đứng có tọa độ thứ nhất bằng 0. Điểm của đường thẳng có tọa độ thứ nhất bằng 0 có tọa độ thứ hai là $m \times 0 + b = b$. Vậy đường thẳng cắt trục thẳng đứng tại $(0, b)$ và không tại điểm nào khác, vì mỗi đầu vào của một hàm số bậc nhất có một đầu ra. Vậy tung độ gốc là $b$.
:::

Vậy $b$ là đầu ra ứng với đầu vào 0, tức là giá trị ban đầu của Chương 1. Với taxi, nó là khoản phí cố định 3, và với cây nến, nó là chiều cao lúc đầu 20.

::: proposition prop:yeq-x-intercept (Hoành độ giao điểm với trục hoành của y = mx + b)
Cho $m \neq 0$. Hoành độ giao điểm với trục hoành của đường thẳng $y = mx + b$ là nghiệm của phương trình $mx + b = 0$, tức là số $-\tfrac{b}{m}$.
:::

::: proof
Một điểm của trục nằm ngang có tọa độ thứ hai bằng 0. Vậy đường thẳng cắt trục nằm ngang tại các điểm $(x, 0)$ với $mx + b = 0$. Đây là một [[linear-equation|phương trình bậc nhất]] ẩn $x$. Trừ $b$ ở cả hai vế: $mx = -b$. Chia cả hai vế cho $m$, một số khác 0: $x = -\tfrac{b}{m}$. Phương trình có đúng một nghiệm, nên đường thẳng cắt trục nằm ngang tại đúng một điểm, và hoành độ giao điểm với trục hoành là $-\tfrac{b}{m}$.
:::

Ta không cần học thuộc công thức $-\tfrac{b}{m}$. Chỉ cần cho $y = 0$ rồi giải. Khi $m = 0$, đường thẳng $y = b$ nằm ngang. Nếu $b \neq 0$, nó không có hoành độ giao điểm với trục hoành, và nếu $b = 0$, nó chính là trục nằm ngang.

::: example ex:yeq-find-intercepts (Tìm tung độ gốc và hoành độ giao điểm với trục hoành)
1. Với $y = 3x - 6$: tung độ gốc là $-6$. Cho $y = 0$: $3x - 6 = 0$, nên $x = 2$. Hoành độ giao điểm với trục hoành là 2.
2. Với $y = -\tfrac{1}{2}x + 2$: tung độ gốc là 2. Cho $y = 0$: $-\tfrac{1}{2}x + 2 = 0$, nên $\tfrac{1}{2}x = 2$ và $x = 4$. Đây là đường thẳng của @fig:yeq-intercepts.
3. Với $y = 5x$: cả hai số đều bằng 0. Đường thẳng đi qua gốc tọa độ.
4. Với $y = -7$: tung độ gốc là $-7$, và không có hoành độ giao điểm với trục hoành.
:::

## Tung độ gốc và hoành độ giao điểm với trục hoành trong một câu chuyện

Trong một câu chuyện, tung độ gốc và hoành độ giao điểm với trục hoành thường trả lời hai câu hỏi tự nhiên: ta bắt đầu từ đâu, và khi nào ta về 0?

::: example ex:yeq-story (Một bể cạn dần)
Một bể chứa 600 lít nước. Một máy bơm hút ra 40 lít mỗi phút. Tìm tung độ gốc và hoành độ giao điểm với trục hoành của đồ thị và nói ý nghĩa của chúng.

Bước 1. Viết quy tắc. Sau $t$ phút, bể chứa $w = 600 - 40t$ lít, nên $w = -40t + 600$.

Bước 2. Tung độ gốc, trên trục $w$, là 600. Đó là lượng nước lúc bắt đầu, khi $t = 0$.

Bước 3. Cho $w = 0$: $-40t + 600 = 0$, nên $40t = 600$ và $t = 15$. Hoành độ giao điểm với trục hoành, trên trục $t$, là 15. Sau 15 phút, bể cạn.

Bước 4. Kiểm tra: $600 - 40 \times 15 = 600 - 600 = 0$.
:::

Trong một câu chuyện, các chữ cái thường không phải là $x$ và $y$. Tung độ gốc vẫn nằm trên trục thẳng đứng, ở đây là trục $w$, và hoành độ giao điểm với trục hoành vẫn nằm trên trục nằm ngang, ở đây là trục $t$. Khi cần, ta nói rõ tên trục.

Không phải số nào trong hai số này cũng có nghĩa trong câu chuyện. Đường thẳng taxi $y = 2x + 3$ có hoành độ giao điểm với trục hoành $-\tfrac{3}{2}$, vì $2 \times (-\tfrac{3}{2}) + 3 = 0$. Nhưng một cuốc xe dài $-\tfrac{3}{2}$ km không có nghĩa gì. Đồ thị của câu chuyện bắt đầu tại $x = 0$, và chỉ phần đường thẳng ở bên phải trục thẳng đứng thuộc về nó.

::: pitfall pit:yeq-swap (Nhầm lẫn tung độ gốc và hoành độ giao điểm với trục hoành)
Leo tìm hoành độ giao điểm với trục hoành của $y = 3x - 6$ bằng cách cho $x = 0$, và bạn ấy được $-6$. Đó là tung độ gốc. Để tìm chỗ một đường thẳng cắt một trục, hãy cho tọa độ kia bằng 0. Hoành độ giao điểm với trục hoành nằm trên trục nằm ngang, nơi $y = 0$. Tung độ gốc nằm trên trục thẳng đứng, nơi $x = 0$. Một hình phác nhanh của đường thẳng cho thấy điểm nào là điểm nào.
:::

::: check chk:yeq-intercepts
1. Tìm tung độ gốc và hoành độ giao điểm với trục hoành của $y = 4x + 8$ và của $y = -x + 5$.
2. Đường thẳng nào có tung độ gốc nhưng không có hoành độ giao điểm với trục hoành: $y = 2x$, $y = 3$, $x = 3$?
3. Một chiếc điện thoại còn 90 % pin, và nó mất 6 % mỗi giờ. Tìm tung độ gốc và hoành độ giao điểm với trục hoành của đồ thị lượng pin theo thời gian, và nói ý nghĩa của chúng.
4. Đường thẳng $y = mx + 4$ có hoành độ giao điểm với trục hoành là 2. Tìm $m$.
:::
