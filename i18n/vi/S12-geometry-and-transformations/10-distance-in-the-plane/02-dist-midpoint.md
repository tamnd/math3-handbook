---
title: Trung điểm của một đoạn thẳng
source: content/S12-geometry-and-transformations/10-distance-in-the-plane/02-dist-midpoint.md
source_hash: "af2da970"
translator: agent
reviewed_by: ""
---

Ở Chương 3, bạn đã tìm [[midpoint|trung điểm]] của một đoạn thẳng bằng thước và compa (@sec:ruc-bisectors). Trong mặt phẳng tọa độ, bạn có thể tìm nó bằng phép tính.

## Trên trục số

Bắt đầu trên một trục số. Trung điểm của các số 3 và 11 là 7, vì $7 - 3 = 4$ và $11 - 7 = 4$. Số 7 là trung bình cộng của 3 và 11: $\frac{3 + 11}{2} = 7$. Tương tự, trung điểm của $-5$ và $1$ là $\frac{-5 + 1}{2} = -2$. Với hai số bất kỳ $p$ và $q$, trung bình cộng $m = \frac{p + q}{2}$ cách mỗi số một khoảng $\frac{|q - p|}{2}$.

## Trong mặt phẳng

Trong mặt phẳng, lấy trung bình cộng của các tọa độ thứ nhất và trung bình cộng của các tọa độ thứ hai. @fig:dist-midpoint cho thấy vì sao cách này cho trung điểm.

::: figure fig:dist-midpoint {fig=s12-dist-midpoint width=0.55}
Các điểm $A(1, 1)$, $B(7, 5)$ và $M(4, 3)$. Các tam giác vuông $AKM$ và $MLB$ có cùng các cạnh góc vuông 3 và 2, nên $AM = MB$.
:::

::: theorem thm:dist-midpoint (Công thức trung điểm)
Trung điểm của đoạn thẳng từ $A(x_1, y_1)$ đến $B(x_2, y_2)$ là điểm
$$
M\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right) .
$$
:::

::: proof
Đặt $d = AB$. Từ $A$ đến $M$, tọa độ thứ nhất thay đổi một lượng
$$
\frac{x_1 + x_2}{2} - x_1 = \frac{x_2 - x_1}{2} ,
$$
và tọa độ thứ hai thay đổi một lượng $\frac{y_2 - y_1}{2}$. Cả hai hiệu đều bằng một nửa các hiệu từ $A$ đến $B$. Vậy theo @thm:dist-formula,
$$
AM = \sqrt{\frac{(x_2 - x_1)^2}{4} + \frac{(y_2 - y_1)^2}{4}} = \frac{1}{2}\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} = \frac{d}{2} .
$$
Tương tự, $MB = \frac{d}{2}$. Vậy $AM = MB$ và $AM + MB = d = AB$.

Còn phải chỉ ra rằng $M$ nằm trên đoạn thẳng $AB$. Giả sử $M$ không nằm trên đường thẳng $AB$. Khi đó $AMB$ là một tam giác, và bất đẳng thức tam giác (@thm:ruc-triangle-inequality) cho $AB < AM + MB$. Điều này sai, vì $AM + MB = AB$. Giả sử $M$ nằm trên đường thẳng $AB$ nhưng ở ngoài đoạn thẳng. Khi đó một trong hai điểm $A$ và $B$ nằm giữa $M$ và điểm kia, nên $AM$ hoặc $MB$ dài hơn $AB$. Điều này cũng sai, vì cả hai đều bằng $\frac{d}{2}$. Vậy $M$ nằm trên đoạn thẳng $AB$, và $AM = MB$: nó là trung điểm.
:::

Phát biểu của @thm:dist-midpoint là **công thức trung điểm**. Nói bằng lời: trung điểm có tọa độ thứ nhất là trung bình cộng của hai tọa độ thứ nhất và tọa độ thứ hai là trung bình cộng của hai tọa độ thứ hai.

::: example ex:dist-mid-first (Trung điểm và độ dài)
Tìm trung điểm và độ dài của đoạn thẳng từ $A(1, -2)$ đến $B(4, 2)$.

Lời giải. Trung điểm là
$$
M\left(\frac{1 + 4}{2}, \frac{-2 + 2}{2}\right) = M(2.5, 0) .
$$
Nó nằm trên trục $x$, như @fig:dist-mid-example cho thấy. Độ dài là $AB = \sqrt{(4 - 1)^2 + (2 - (-2))^2} = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$.
:::

::: figure fig:dist-mid-example {fig=s12-dist-mid-example width=0.4}
Đoạn thẳng từ $A(1, -2)$ đến $B(4, 2)$ có độ dài 5 và trung điểm $M(2.5, 0)$ trên trục $x$.
:::

Công thức trung điểm cũng dùng được theo chiều ngược lại. Nếu bạn biết một đầu mút và trung điểm, bạn có thể tìm đầu mút kia.

::: example ex:dist-other-end (Đầu mút kia)
Đoạn thẳng $AB$ có đầu mút $A(-3, 5)$ và trung điểm $M(1, 2)$. Tìm đầu mút $B$.

Lời giải. Viết $B(x, y)$. Công thức trung điểm cho $\frac{-3 + x}{2} = 1$ và $\frac{5 + y}{2} = 2$. Vậy $-3 + x = 2$ và $5 + y = 4$, và $B = (5, -1)$. Có một cách nghĩ ngắn hơn. Từ $A$ đến $M$, bạn đi 4 sang phải và 3 xuống dưới. Từ $M$ đến $B$, bạn đi đúng như vậy một lần nữa: $B = (1 + 4, 2 - 3) = (5, -1)$.
:::

Tổng quát, $B = (2m_1 - x_1, 2m_2 - y_1)$ khi $A(x_1, y_1)$ là một đầu mút và $M(m_1, m_2)$ là trung điểm.

::: pitfall pit:dist-mid-subtract (Cộng, đừng trừ)
Một bạn học sinh tìm trung điểm của $(2, 8)$ và $(6, 2)$ là $\left(\frac{6 - 2}{2}, \frac{8 - 2}{2}\right) = (2, 3)$. Đây là một nửa các hiệu, tức là một phần của độ dài, không phải một điểm. Trung điểm dùng các tổng: $\left(\frac{2 + 6}{2}, \frac{8 + 2}{2}\right) = (4, 5)$. Hãy kiểm tra rằng đáp số nằm giữa hai đầu mút ở cả hai tọa độ.
:::

::: check chk:dist-midpoint
1. Tìm trung điểm của đoạn thẳng từ $(-4, 7)$ đến $(10, -1)$.
2. Tìm trung điểm của đoạn thẳng từ $(0.5, 3)$ đến $(2, -3)$.
3. Trung điểm của $PQ$ là $(0, 0)$, và $P = (3, -7)$. Tìm $Q$.
:::
