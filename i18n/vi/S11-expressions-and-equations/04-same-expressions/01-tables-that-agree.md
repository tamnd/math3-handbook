---
title: Những bảng cho giá trị bằng nhau
source: content/S11-expressions-and-equations/04-same-expressions/01-tables-that-agree.md
source_hash: "fa83fd88"
translator: agent
reviewed_by: ""
---

Máy A tính $2(x + 3)$ và máy B tính $2x + 6$. Cách thử đầu tiên là cho thêm nhiều số vào. @fig:sam-machine-table đặt ba cỗ máy ở phần mở đầu vào cùng một [[table-of-values|bảng giá trị]].

::: figure fig:sam-machine-table {fig=s11-sam-machine-table width=0.75}
Giá trị của $2(x + 3)$, $2x + 6$ và $2x + 3$ với bảy số vào. Hai hàng tô đậm bằng nhau ở mọi cột. Hàng cuối khác hai hàng đó ở mọi cột.
:::

Hàng của máy A và hàng của máy B bằng nhau với cả bảy số vào. Đó là một bằng chứng tốt, nhưng chưa phải là chứng minh, vì có nhiều số hơn bất kỳ bảng nào có thể chứa. Lý do thật sự đến từ [[distributive-law|tính chất phân phối]]. Máy A tạo ra hai bản của $x + 3$. @fig:sam-tiles biểu diễn hai bản đó bằng thẻ đại số, rồi sắp xếp lại chính các thẻ ấy.

::: figure fig:sam-tiles {fig=s11-sam-tiles width=0.75}
(a) Hai bản của $x + 3$. (b) Cũng các thẻ đó được xếp lại: 2 thẻ dài và 6 thẻ đơn vị. Không thẻ nào được thêm vào hay bớt đi, nên tổng bằng nhau với mọi độ dài $x$.
:::

Hình vẽ không dùng đến độ dài của thẻ dài. Vì vậy $2(x + 3)$ và $2x + 6$ có cùng giá trị với mọi số $x$. Ta đặt tên cho điều này.

::: definition def:sam-equivalent (Biểu thức tương đương)
Hai biểu thức là **tương đương** nếu chúng có cùng giá trị với mọi số mà bạn thay vào chữ. Nếu các biểu thức có nhiều hơn một chữ thì chúng phải có cùng giá trị với mọi cách chọn số cho các chữ.
:::

::: lean def:sam-equivalent
:::

Ta viết $2(x + 3) = 2x + 6$ với nghĩa là hai vế tương đương. Một câu có dấu “$=$” giữa hai biểu thức tương đương thì đúng với mọi số. Chương 5 dùng dấu “$=$” theo một cách khác, cho một phương trình chỉ đúng với một số giá trị. Các câu chữ xung quanh cho bạn biết ta đang dùng nghĩa nào.

::: example ex:sam-equivalent-pairs (Biểu thức tương đương)
Mỗi cặp sau đây tương đương. Lý do là một tính chất của phép toán hoặc nghĩa của một cách viết tắt.

- $x + x$ và $2x$: hai bản của $x$ là $2$ lần $x$.
- $3(a + b)$ và $3a + 3b$: tính chất phân phối, với mọi $a$ và mọi $b$.
- $x \cdot x$ và $x^2$: cách viết tắt $x^2$ có nghĩa là $x \cdot x$.
- $x + 1$ và $1 + x$: thứ tự các hạng tử của một tổng không làm thay đổi tổng.
:::

::: example ex:sam-not-equivalent (Không tương đương)
Hai biểu thức $2(x + 3)$ và $2x + 3$ không tương đương. Với $x = 0$, biểu thức thứ nhất bằng $6$ còn biểu thức thứ hai bằng $3$. Trong @fig:sam-machine-table, chúng khác nhau ở mọi cột. Máy C quên nhân đôi số 3.
:::

Một bảng có thể cho bạn biết hai biểu thức không tương đương: chỉ cần một cột có hai giá trị khác nhau. Một bảng không thể cho bạn biết hai biểu thức tương đương. Lỗi thường gặp dưới đây cho thấy vì sao.

::: pitfall pit:sam-table-not-proof (Bảng cho giá trị bằng nhau không phải là chứng minh)
So sánh $x$ và $x + x(x - 1)(x - 2)(x - 3)$. Với $x = 0, 1, 2, 3$, một trong các dấu ngoặc bằng không, nên tích bằng không và hai giá trị bằng nhau. Với $x = 4$, biểu thức thứ nhất bằng $4$ còn biểu thức thứ hai bằng $4 + 4 \cdot 3 \cdot 2 \cdot 1 = 28$. Bốn cột bằng nhau không chứng minh được điều gì. Một bảng cho giá trị bằng nhau là lý do để đi tìm một chứng minh, chứ chưa phải là chứng minh.
:::

::: check chk:sam-agree
1. Lập bảng giá trị của $3(x - 2)$ và $3x - 6$ với $x = 0, 1, 2, 3$. Các hàng có bằng nhau không?
2. $x + x + x$ và $x^3$ có tương đương không? Hãy nêu lý do.
3. Hai biểu thức có giá trị bằng nhau với $x = 1, 2, \ldots, 10$. Bạn có thể nói rằng chúng tương đương không?
:::
