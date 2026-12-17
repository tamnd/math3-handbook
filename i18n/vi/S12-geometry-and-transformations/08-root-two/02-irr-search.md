---
title: Đi tìm phân số
source: content/S12-geometry-and-transformations/08-root-two/02-irr-search.md
source_hash: "a6ce0970"
translator: agent
reviewed_by: ""
---

Giả sử $\sqrt{2}$ là một phân số $\frac{p}{q}$, với các số tự nhiên $p$ và $q \ge 1$. Khi đó $\left(\frac{p}{q}\right)^2 = 2$, nên $\frac{p^2}{q^2} = 2$. Nhân cả hai vế với $q^2$:
$$
p^2 = 2q^2 .
$$
Vậy ta tìm hai số tự nhiên: bình phương của số thứ nhất gấp đôi bình phương của số thứ hai. Với mỗi $q$, hãy lấy số tự nhiên $p$ làm cho $\frac{p}{q}$ gần $1.414$ nhất, và so sánh $p^2$ với $2q^2$.

| $q$ | $p$ | $\frac{p}{q}$ | $p^2$ | $2q^2$ | $p^2 - 2q^2$ |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | 2 | $-1$ |
| 2 | 3 | 1.5 | 9 | 8 | $1$ |
| 5 | 7 | 1.4 | 49 | 50 | $-1$ |
| 7 | 10 | 1.4286 | 100 | 98 | $2$ |
| 12 | 17 | 1.4167 | 289 | 288 | $1$ |
| 29 | 41 | 1.4138 | 1681 | 1682 | $-1$ |

Các phân số $\frac{3}{2}$, $\frac{7}{5}$, $\frac{17}{12}$ và $\frac{41}{29}$ ngày càng gần $\sqrt{2}$ hơn. Nhưng lần nào $p^2$ và $2q^2$ cũng chênh nhau 1 hoặc hơn. Cột cuối không bao giờ bằng 0.

## Một bức tranh về cuộc tìm kiếm

@fig:irr-lattice vẽ cuộc tìm kiếm thành một bức tranh. Mỗi chấm là một điểm $(q, p)$ với các số tự nhiên $q$ và $p$. Đường thẳng đi qua gốc tọa độ với hệ số góc $\sqrt{2}$, nên nó chứa các điểm $(q, \sqrt{2}\,q)$. Một phân số $\frac{p}{q}$ bằng $\sqrt{2}$ đúng khi chấm $(q, p)$ nằm trên đường thẳng.

::: figure fig:irr-lattice {fig=s12-irr-lattice width=0.7}
Các chấm là các điểm có tọa độ nguyên. Đường thẳng $p = \sqrt{2}\,q$ đi gần các chấm $(5, 7)$ và $(12, 17)$, nhưng nó không đi qua chấm nào ngoài gốc tọa độ.
:::

Đường thẳng đi gần một số chấm, nhưng trong hình nó không trúng chấm nào. Một máy tính có thể thử từng $q$ đến một triệu, và nó không tìm thấy chấm nào trên đường thẳng. Nhưng thử một triệu số không cho biết gì về số tiếp theo. Có thể một $q$ lớn hơn lại đúng.

::: pitfall pit:irr-search (Tìm lâu không phải là chứng minh)
Không có phân số nào có mẫu đến một triệu bằng $\sqrt{2}$. Điều này không chỉ ra rằng không có phân số nào bằng $\sqrt{2}$. Luôn có nhiều mẫu số hơn số mà một cuộc tìm kiếm thử được. Để chỉ ra rằng một điều không bao giờ xảy ra, bạn cần một lý do đúng cho mọi số tự nhiên cùng một lúc.
:::

## Các chữ số thập phân của căn

Máy tính cho các chữ số đầu $\sqrt{2} = 1.41421356\ldots$ Các chữ số có vẻ không lặp lại. Nhưng một phân số có thể có chu kỳ dài: $\frac{1}{97}$ lặp lại với chu kỳ 96 chữ số, còn máy tính chỉ hiện 8 hoặc 10 chữ số đầu. Vậy các chữ số trên máy tính cũng không cho biết $\sqrt{2}$ có phải là một phân số hay không.

::: example ex:irr-near (Gần không phải là bằng)
Phân số $\frac{17}{12}$ cho $17^2 = 289$ và $2 \cdot 12^2 = 288$. Vậy $\left(\frac{17}{12}\right)^2 = \frac{289}{144} = 2 + \frac{1}{144}$, lớn hơn 2 một chút. Phân số $\frac{41}{29}$ cho $\left(\frac{41}{29}\right)^2 = \frac{1681}{841} = 2 - \frac{1}{841}$, nhỏ hơn 2 một chút. Cả hai bình phương đều trượt khỏi 2, với độ chênh nhỏ hơn $0.01$.
:::

::: check chk:irr-search
1. Với $q = 3$, số tự nhiên $p$ nào làm cho $\frac{p}{q}$ gần $\sqrt{2}$ nhất? Tính $p^2 - 2q^2$.
2. Tính $\left(\frac{7}{5}\right)^2$. Nó lớn hơn hay nhỏ hơn 2?
3. Một bạn nói: “Mình đã thử mọi phân số có mẫu đến 1000, nên $\sqrt{2}$ không phải là một phân số.” Sai ở đâu?
:::
