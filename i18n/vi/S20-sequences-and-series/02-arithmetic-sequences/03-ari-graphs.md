---
title: "Cấp số cộng và đường thẳng"
source: content/S20-sequences-and-series/02-arithmetic-sequences/03-ari-graphs.md
source_hash: "3d496a49"
translator: agent
reviewed_by: ""
---

Ở Chương 1, bạn đã vẽ một dãy số bằng các chấm: số hạng $a_n$ là điểm $(n, a_n)$. Dãy số $8, 11, 14, 17, \dots$ với $a_n = 3n + 5$ cho các chấm trong @fig:ari-line. Chúng nằm trên một đường thẳng.

::: figure fig:ari-line {fig=s20-ari-line width=0.72}
Các chấm $(n, a_n)$ của dãy số $a_n = 3n + 5$. Chúng nằm trên đường thẳng $y = 3x + 5$. Mỗi bước 1 sang phải đi lên 3, nên hệ số góc là công sai 3. Đường thẳng cắt trục tung tại $a_1 - d = 5$.
:::

## Các chấm nằm trên một đường thẳng

Quy tắc tổng quát $a_n = dn + (a_1 - d)$ ở mục trước là một biểu thức bậc nhất của $n$. Định lý sau nói rằng các cấp số cộng chính là các dãy số có quy tắc bậc nhất.

::: theorem thm:ari-linear (Cấp số cộng là bậc nhất)
Một dãy số $a_1, a_2, \dots$ là cấp số cộng khi và chỉ khi có các số $p$ và $q$ sao cho
$$ a_n = pn + q \quad \text{với mọi } n \ge 1. $$
Khi đó $p = d$, công sai, và $q = a_1 - d$.
:::

::: proof
Giả sử dãy số là cấp số cộng với công sai $d$. Theo @prop:ari-nth, $a_n = a_1 + (n - 1)d = dn + (a_1 - d)$. Vậy $p = d$ và $q = a_1 - d$ thỏa mãn.

Bây giờ giả sử $a_n = pn + q$ với mọi $n$. Khi đó
$$ a_{n+1} - a_n = p(n + 1) + q - (pn + q) = p $$
với mọi $n$. Vậy dãy số là cấp số cộng, với công sai $p$. Cuối cùng, $a_1 = p + q$, nên $q = a_1 - p = a_1 - d$.
:::

Vậy một cấp số cộng là [[linear-function|hàm số bậc nhất]] $f(x) = dx + (a_1 - d)$ của S14, chỉ dùng tại các số tự nhiên $x = 1, 2, 3, \dots$. Các chấm của nó nằm trên đồ thị của $f$, một đường thẳng có [[slope-of-line|hệ số góc]] $d$. Một bước 1 sang phải là một độ dịch ngang bằng 1, và độ tăng theo chiều dọc là $a_{n+1} - a_n = d$.

::: pitfall pit:ari-dots (Một dãy số là các chấm, không phải một đường thẳng)
Đường thẳng qua các chấm giúp ta nhìn thấy dãy số, nhưng dãy số không có số hạng nào nằm giữa các chấm. Trong @fig:ari-line, đường thẳng đi qua $(2.5, 12.5)$, nhưng không có số hạng $a_{2.5}$ nào. Khi ta giải một phương trình như $3n + 5 = 13$ và được $n = \frac83$, câu trả lời là “không có số hạng nào”, chứ không phải “số hạng thứ $\frac83$”.
:::

## Đi lên, đi xuống hay nằm ngang

Dấu của $d$ cho biết các chấm di chuyển thế nào, như trong @fig:ari-signs. Nếu $d > 0$ thì $a_{n+1} = a_n + d > a_n$, nên mỗi số hạng lớn hơn số hạng đứng trước. Nếu $d < 0$, mỗi số hạng nhỏ hơn số hạng đứng trước. Nếu $d = 0$, mọi số hạng bằng nhau.

::: figure fig:ari-signs {fig=s20-ari-signs width=1}
Ba cấp số cộng. (a) Với $d = 2$, các chấm đi lên. (b) Với $d = 0$, chúng ở nguyên một độ cao. (c) Với $d = -1.5$, chúng đi xuống.
:::

Một dãy số có $d > 0$ không chỉ đi lên. Nó vượt qua mọi số, dù lớn đến đâu.

::: proposition prop:ari-unbounded (Không có trần)
Cho $a_1, a_2, \dots$ là cấp số cộng với $d > 0$, và cho $M$ là một số bất kỳ. Khi đó $a_n > M$ với mọi số tự nhiên $n > 1 + \frac{M - a_1}{d}$.
:::

::: proof
Nếu $n > 1 + \frac{M - a_1}{d}$ thì $n - 1 > \frac{M - a_1}{d}$. Ta nhân với $d > 0$, và bất đẳng thức giữ nguyên chiều: $(n - 1)d > M - a_1$. Vậy $a_n = a_1 + (n - 1)d > M$.
:::

Ví dụ, các số hạng của $3, 7, 11, \dots$ vượt qua một triệu khi $n > 1 + \frac{1\,000\,000 - 3}{4} = 250\,000.25$, tức là từ $n = 250\,001$ trở đi. Tương tự, một dãy số có $d < 0$ xuống thấp hơn mọi số. Sự kiện này quay lại ở Chương 10, khi ta cộng vô số số hạng.

## Khi nào hai dãy số gặp nhau?

Hai cấp số cộng là hai đường thẳng gồm các chấm. Hai đường thẳng của chúng cắt nhau tại một điểm, trừ khi chúng có cùng hệ số góc. Điểm đó cho một số thứ tự của số hạng chỉ khi tọa độ thứ nhất của nó là một số tự nhiên.

::: example ex:ari-meet (Lan và Minh tiết kiệm)
Lan có 200 và mỗi tuần để dành 15. Minh có 90 và mỗi tuần để dành 35. Sau $n$ tuần, Lan có $L_n = 200 + 15n$ và Minh có $M_n = 90 + 35n$. Khi nào Minh lần đầu có nhiều tiền hơn Lan?

Minh có nhiều hơn khi $90 + 35n > 200 + 15n$, tức là khi $20n > 110$, nghĩa là $n > 5.5$. Tuần nguyên đầu tiên là $n = 6$, như @fig:ari-meet cho thấy. Khi đó Minh có 300 và Lan có 290. Sau tuần 5, Lan vẫn có nhiều hơn: 275 so với 265.
:::

::: figure fig:ari-meet {fig=s20-ari-meet width=0.72}
Số tiền của Lan (đường tăng chậm) và của Minh (đường tăng nhanh) sau $n$ tuần. Các đường nét đứt cắt nhau tại $n = 5.5$, không phải là một tuần. Ở tuần 5, Lan dẫn trước, và ở tuần 6, Minh dẫn trước.
:::

::: check chk:ari-graphs
1. Viết $a_n = 7 + 4(n - 1)$ dưới dạng $pn + q$. Hệ số góc của đường thẳng đi qua các chấm của nó là bao nhiêu?
2. Một dãy số có $a_n = 12 - 0.5n$. Nó có phải là cấp số cộng không? Nó đi lên hay đi xuống?
3. Những số hạng nào của $5, 9, 13, \dots$ lớn hơn 1000?
4. Dãy số $a_n = n^2 + 1$ có phải là cấp số cộng không? Hãy dùng @thm:ari-linear hoặc tính các hiệu.
:::
