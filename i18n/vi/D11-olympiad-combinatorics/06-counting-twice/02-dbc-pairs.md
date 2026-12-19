---
title: "Cặp và bộ ba"
source: content/D11-olympiad-combinatorics/06-counting-twice/02-dbc-pairs.md
source_hash: "98181fe8"
translator: agent
reviewed_by: ""
---

Ở Mục 1, các phép đếm là chính xác. Trong phần lớn các bài toán Olympic, một vế của @eq:dbc-pairs chỉ được biết dưới dạng một cận. Nếu mỗi cặp điểm nằm trong nhiều nhất $\lambda$ tập, thì vế phải nhiều nhất là $\lambda \binom{n}{2}$, và vế trái cũng vậy. Nếu các tập lớn, vế trái lớn, và hai sự kiện xung đột nhau. Mục này làm chữ “lớn” trở nên chính xác.

## Các tập gặp nhau nhiều nhất một lần

::: example ex:dbc-packing (Các bộ ba chung nhiều nhất một điểm)
Ta có thể chọn bao nhiêu tập con 3 phần tử của một tập 7 phần tử, sao cho hai tập bất kỳ trong số đó chung nhiều nhất một phần tử? Hai tập con chung nhiều nhất một phần tử không có cặp điểm chung nào. Vậy mỗi cặp trong $\binom{7}{2} = 21$ cặp nằm trong nhiều nhất một tập được chọn, và @eq:dbc-pairs cho $3m \le 21$, nên $m \le 7$. Bảy đường của mặt phẳng Fano đôi một chung nhiều nhất một điểm, nên 7 là đáp số.
:::

Ở đây mọi tập có cùng kích thước, nên vế trái của @eq:dbc-pairs là một số đã biết. Khi các kích thước khác nhau, hoặc khi các kích thước là ẩn, ta cần một cận dưới cho một tổng các $\binom{x_i}{2}$ với tổng các $x_i$ đã biết. Hàm $x \mapsto \binom{x}{2} = x(x - 1)/2$ tăng ngày càng nhanh, nên tổng nhỏ nhất khi các $x_i$ bằng nhau. Bổ đề tiếp theo nói điều này cho các số thực.

::: lemma lem:dbc-convex (Tổng các $\binom{x}{2}$)
Cho $x_1, \dots, x_n$ là các số thực có trung bình $\bar{x} = (x_1 + \dots + x_n)/n$, và viết $\binom{x}{2} = x(x - 1)/2$. Khi đó
$$ \sum_{i=1}^{n} \binom{x_i}{2} \ge n \binom{\bar{x}}{2} , $$
với dấu bằng xảy ra đúng khi mọi $x_i$ bằng nhau.
:::

::: proof
Các bình phương $(x_i - \bar{x})^2$ ít nhất bằng 0, và tổng của chúng là
$$ \sum_{i=1}^{n} (x_i - \bar{x})^2 = \sum_{i=1}^{n} x_i^2 - 2 \bar{x} \sum_{i=1}^{n} x_i + n \bar{x}^2 = \sum_{i=1}^{n} x_i^2 - n \bar{x}^2 , $$
vì $\sum x_i = n \bar{x}$. Vậy $\sum x_i^2 \ge n \bar{x}^2$, với dấu bằng xảy ra đúng khi mọi $x_i$ bằng $\bar{x}$. Trừ $\sum x_i = n \bar{x}$ ở cả hai vế rồi chia cho 2.
:::

::: lean lem:dbc-convex
:::

Dạng $\sum x_i^2 \ge (\sum x_i)^2 / n$ của cùng bất đẳng thức đó lại xuất hiện ở Mục 4. Với các số nguyên có một phát biểu sắc hơn: với một tổng cố định, giá trị nhỏ nhất của $\sum \binom{x_i}{2}$ đạt được khi hai số $x_i$ bất kỳ khác nhau nhiều nhất 1 (@exr:dbc-balanced). Với phần lớn các bài toán, dạng thực là đủ.

::: example ex:dbc-overlap (Hai ủy ban có ba thành viên chung)
Một câu lạc bộ mười người có bảy ủy ban, mỗi ủy ban năm thành viên. Khi đó có hai ủy ban có ít nhất ba thành viên chung. Gọi $x_p$ là số ủy ban của người $p$. Theo @eq:dbc-rows-columns, $\sum x_p = 7 \cdot 5 = 35$, nên trung bình là $3.5$. Đếm các bộ ba (một người, hai ủy ban của người đó). Theo người, số này là $\sum \binom{x_p}{2}$, mà @lem:dbc-convex chặn dưới bởi $10 \binom{3.5}{2} = 43.75$. Theo các cặp ủy ban, nó là tổng của $\binom{7}{2} = 21$ kích thước của các giao. Nếu mỗi giao có nhiều nhất 2 thành viên, tổng sẽ nhiều nhất là $42 < 43.75$.
:::

Chứng minh không hề tìm ra hai ủy ban đó. Nó chỉ ra rằng các giao, tính trung bình, quá lớn để tất cả đều nhỏ. Đây là nguyên lý chuồng bồ câu của Chương 5 ở dạng “có một số ít nhất bằng giá trị trung bình”, và phép đếm bằng hai cách đã tính giá trị trung bình đó.

## Các giám khảo

Các giám khảo của IMO 1998 đếm các cặp giám khảo, không phải các cặp điểm, và tính lồi đi vào qua từng thí sinh.

::: proposition prop:dbc-judges (IMO 1998, Bài 2)
Trong một cuộc thi có $a$ thí sinh và $b$ giám khảo, trong đó $b \ge 3$ là một số nguyên lẻ. Mỗi giám khảo đánh giá mỗi thí sinh là “đạt” hoặc “trượt”. Giả sử $k$ là một số sao cho, với hai giám khảo bất kỳ, đánh giá của họ trùng nhau trên nhiều nhất $k$ thí sinh. Khi đó
$$ \frac{k}{a} \ge \frac{b - 1}{2b} $$
[@imo1998].
:::

@fig:dbc-judges cho thấy bảng của bài toán, mỗi giám khảo một hàng và mỗi thí sinh một cột. Chứng minh đếm các bộ ba (thí sinh, cặp giám khảo đồng ý về thí sinh đó) theo hai cách.

::: figure fig:dbc-judges {fig=d11-dbc-judges}
Năm giám khảo đánh giá tám thí sinh; một ô tô bóng là đạt. Một cột với hai đánh giá loại này và ba đánh giá loại kia có $\binom{2}{2} + \binom{3}{2} = 4$ cặp giám khảo đồng ý về nó. Tám cột cho 32 lần đồng ý, chia cho $\binom{5}{2} = 10$ cặp giám khảo, nên có một cặp đồng ý về ít nhất 4 thí sinh. Ở đây $k = 4$ thỏa cận $k \ge 8 \cdot 4/10 = 3.2$.
:::

::: proof
Viết $b = 2m + 1$ với $m \ge 1$. Gọi $N$ là số bộ ba $(c, \{J, J'\})$ trong đó $c$ là một thí sinh và $J \ne J'$ là các giám khảo có cùng đánh giá về $c$.

Đếm theo các cặp giám khảo. Có $\binom{b}{2} = m(2m + 1)$ cặp, và mỗi cặp đồng ý về nhiều nhất $k$ thí sinh. Vậy $N \le k m (2m + 1)$.

Đếm theo các thí sinh. Giả sử $x$ giám khảo cho thí sinh $c$ đạt và $b - x$ giám khảo cho $c$ trượt. Hai giám khảo đồng ý về $c$ khi cả hai cùng cho đạt hoặc cùng cho trượt, nên $c$ cho $\binom{x}{2} + \binom{b - x}{2}$ bộ ba. Khai triển:
$$ \binom{x}{2} + \binom{b - x}{2} = x^2 - bx + \frac{b^2 - b}{2} = \Bigl( x - \frac{b}{2} \Bigr)^2 + \frac{b^2 - 2b}{4} . $$
Vì $b = 2m + 1$ lẻ và $x$ là một số nguyên, $\lvert x - b/2 \rvert \ge \frac12$, nên bình phương ít nhất là $\frac14$. Khi đó vế phải ít nhất là $\frac{1 + b^2 - 2b}{4} = \frac{(b - 1)^2}{4} = m^2$. Vậy $N \ge a m^2$.

Gộp lại, $a m^2 \le k m (2m + 1)$. Chia cho $a m (2m + 1)$, một số dương:
$$ \frac{k}{a} \ge \frac{m}{2m + 1} = \frac{b - 1}{2b} . $$
:::

Cận của mỗi cột là tính lồi của @lem:dbc-convex cho hai số $x$ và $b - x$, với phần lợi từ các số nguyên. Dạng thực của bổ đề chỉ cho $\frac{(b - 1)^2 - 1}{4} = m^2 - \frac14$ cho mỗi cột. Ở đây vậy vẫn đủ. Số cặp đồng ý về một cột là một số nguyên, và một số nguyên ít nhất bằng $m^2 - \frac14$ thì ít nhất bằng $m^2$.

Cận này có sắc không? Với $b = 3$ và $a = 4$, nó nói $k \ge \frac43$, nên $k \ge 2$, và @exr:dbc-judges-small tìm một bảng với $k = 2$. Một cuộc tìm kiếm trên mọi bảng với $b = 3$ và $a \le 7$ lần nào cũng tìm ra $k$ nhỏ nhất bằng $\lceil a/3 \rceil$, đúng bằng cận. Hàm `Agreement` của examples/D11/doublecount tính $k$ cho một bảng. Các phép thử chạy nó trên 2000 bảng ngẫu nhiên và kiểm tra bất đẳng thức trên từng bảng, và @exr:dbc-random-judges hỏi các bảng ngẫu nhiên đến gần cận đến mức nào.

::: check chk:dbc-pairs
1. Trong @ex:dbc-packing, thay 7 bằng 9. Phép đếm cho cận nào đối với số tập con 3 phần tử đôi một chung nhiều nhất một phần tử? Ví dụ nào của Mục 1 đạt cận đó?
2. Tính $\binom{x}{2} + \binom{7 - x}{2}$ với $x = 0, 1, \dots, 7$, và kiểm tra rằng giá trị nhỏ nhất là $m^2 = 9$.
3. Trong @fig:dbc-judges, liệt kê 10 cặp giám khảo và số thí sinh mà mỗi cặp đồng ý. Kiểm tra rằng tổng là 32.
:::
