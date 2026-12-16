---
title: Hoàn thành mười hai cách đếm
source: content/D1-discrete-mathematics/08-partitions-stirling/05-counting-table.md
source_hash: "81bc33ac"
translator: agent
reviewed_by: ""
---

Chương 2 đã sắp xếp các cách đặt $k$ quả bóng vào $n$ hộp theo ba câu hỏi (@fig:twelvefold-way). Các quả bóng có khác nhau không? Các hộp có khác nhau không? Một hộp có thể chứa số quả bóng tùy ý, nhiều nhất một quả, hay ít nhất một quả? Chương đó đã chứng minh tám trong mười hai số đếm. Chương 5 đã đếm các toàn ánh, và bốn ô chờ đến chương này: các ô có hộp giống nhau, ở cột “mọi cách đặt” và cột “ít nhất một”. @fig:ptn-counting-table cho bảng đầy đủ.

::: figure fig:ptn-counting-table {fig=d1-counting-table width=1.0}
Mười hai cách đếm, đầy đủ: số cách đặt $k$ quả bóng vào $n$ hộp. D nghĩa là khác nhau và I nghĩa là giống nhau, trước hết cho các quả bóng rồi cho các hộp. Mỗi ô ghi tên chương chứng minh nó, và bốn ô của chương này được tô bóng. Ở đây $p_{\le n}(k)$ là số phân hoạch của $k$ thành các phần không vượt quá $n$, và đó cũng là số phân hoạch của $k$ thành nhiều nhất $n$ phần.
:::

## Bốn ô mới

Như ở Chương 2, một cách đặt là một hàm $f$ từ tập $K$ các quả bóng tới tập $N$ các hộp. Các hộp giống nhau nghĩa là hai cách đặt được xem là như nhau khi một hoán vị của các hộp biến cách này thành cách kia. Khi đó chỉ tập các thớ khác rỗng $f^{-1}(y)$ là quan trọng, và tập này là một phân hoạch của $K$.

::: proposition prop:ptn-identical-boxes (Hộp giống nhau)
Cho $k, n \ge 0$. Đặt $k$ quả bóng vào $n$ hộp giống nhau.

1. Với bóng khác nhau và không hộp nào rỗng, có $S(k, n)$ cách đặt.
2. Với bóng khác nhau và mọi cách đặt, có $\sum_{j=0}^{n} S(k, j)$ cách đặt.
3. Với bóng giống nhau và không hộp nào rỗng, có $p_n(k)$ cách đặt.
4. Với bóng giống nhau và mọi cách đặt, có $\sum_{j=0}^{n} p_j(k)$ cách đặt, và số này là $p_{\le n}(k)$, số phân hoạch của $k$ thành các phần không vượt quá $n$.
:::

::: proof
1. Các thớ khác rỗng của một cách đặt tạo thành một phân hoạch của $K$ thành $n$ khối. Mỗi phân hoạch của $K$ thành $n$ khối đến từ một cách đặt, và hai cách đặt có cùng các khối chỉ khác nhau ở tên các hộp. Vậy các cách đặt chính là các phân hoạch của $K$ thành $n$ khối, và có $S(k, n)$ phân hoạch như vậy.

2. Nếu có $j$ hộp được dùng, các thớ khác rỗng tạo thành một phân hoạch của $K$ thành $j$ khối, và các hộp rỗng đều trông như nhau. Vậy số cách đặt với $j$ hộp được dùng là $S(k, j)$, với $0 \le j \le n$, và quy tắc cộng cộng chúng lại.

3. Với bóng giống nhau, chỉ số quả bóng trong mỗi hộp là quan trọng. Với hộp giống nhau, chỉ danh sách các số này là quan trọng, không phải hộp nào chứa số nào. Sắp theo thứ tự giảm dần, các số quả bóng tạo thành một phân hoạch của $k$ thành $n$ phần, và mỗi phân hoạch như vậy là một cách đặt.

4. Như ở phần 2, cộng phần 3 theo số $j \le n$ hộp được dùng. Kết quả đếm các phân hoạch của $k$ thành nhiều nhất $n$ phần. Theo @thm:conjugate-partition, số các phân hoạch này bằng số phân hoạch của $k$ thành các phần không vượt quá $n$.
:::

::: lean prop:ptn-identical-boxes
:::

Nếu $n \ge k$, giới hạn về số khối hoặc số phần không còn là điều kiện. Khi đó ô thứ hai là số Bell $B_k$ và ô thứ tư là $p(k)$.

::: example ex:ptn-books (Sách trong hộp)
Sáu cuốn sách khác nhau được cho vào ba hộp giống nhau. Nếu một hộp được phép để rỗng, có $S(6, 1) + S(6, 2) + S(6, 3) = 1 + 31 + 90 = 122$ cách. Nếu không hộp nào được để rỗng, có $S(6, 3) = 90$ cách. Nếu thay vào đó là sáu bản của cùng một cuốn sách, có $p_1(6) + p_2(6) + p_3(6) = 1 + 3 + 3 = 7$ cách, và $p_3(6) = 3$ cách không có hộp nào rỗng: $4 + 1 + 1$, $3 + 2 + 1$ và $2 + 2 + 2$.
:::

## Các hàng liên hệ với nhau thế nào

Mỗi hàng của bảng bỏ qua nhiều thông tin hơn hàng phía trên nó. Một cách đặt bóng khác nhau vào hộp khác nhau là một hàm. Bỏ qua tên các hộp, và nhiều hàm trở thành một cách đặt. Ở cột “ít nhất một”, mỗi cách đặt đến từ đúng $n!$ hàm, nên các số đếm chênh nhau thừa số $n!$: $\operatorname{Sur}(k, n) = n! \, S(k, n)$. Ở các cột khác không có thừa số như vậy.

::: pitfall pit:ptn-divide (Đừng chia cho $n!$ trong trường hợp tổng quát)
Ở cột “mọi cách đặt”, một cách đặt vào các hộp giống nhau không đến từ đúng $n!$ hàm. Hai hộp rỗng có thể đổi chỗ cho nhau, và hàm không thay đổi. Với $k = 4$ quả bóng và $n = 3$ hộp, $3^4 / 3! = 13.5$ thậm chí không phải là số nguyên; số đếm đúng là $S(4, 1) + S(4, 2) + S(4, 3) = 1 + 7 + 6 = 14$. Chỉ chia cho $n!$ khi mỗi cách đặt đến từ $n!$ hàm khác nhau, như khi các quả bóng khác nhau và không hộp nào rỗng.
:::

Tương tự, bỏ qua tên các quả bóng biến một hàm thành danh sách số quả bóng trong các hộp. Khi đó thừa số phụ thuộc vào số quả bóng mà mỗi hộp chứa, và các số đếm ở các hàng có bóng giống nhau có công thức thuộc một loại khác, là hệ số nhị thức và số phân hoạch.

Với $k = 4$ và $n = 3$, mười hai số đếm như sau. Bóng khác nhau và hộp khác nhau: $3^4 = 81$, $3^{\underline{4}} = 0$ và $3! \, S(4, 3) = 36$. Bóng giống nhau và hộp khác nhau: $\binom{6}{4} = 15$, $\binom{3}{4} = 0$ và $\binom{3}{2} = 3$. Bóng khác nhau và hộp giống nhau: 14, 0 và $S(4, 3) = 6$. Bóng giống nhau và hộp giống nhau: $p_{\le 3}(4) = 4$, 0 và $p_3(4) = 1$.

::: check chk:ptn-table
1. Có bao nhiêu cách cho 5 cuốn sách khác nhau vào 2 hộp giống nhau, nếu một hộp được phép để rỗng? So sánh kết quả với $2^5 / 2$.
2. Có bao nhiêu cách cho 7 chiếc kẹo giống nhau vào 3 cái túi giống nhau, không túi nào rỗng? Hãy liệt kê chúng.
3. Có bao nhiêu cách đặt 4 quả bóng giống nhau vào 4 hộp giống nhau, nếu mọi cách đặt đều được phép?
:::
