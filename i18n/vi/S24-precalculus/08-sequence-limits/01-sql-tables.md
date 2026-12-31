---
title: "Dãy số như bảng và như các chấm"
source: content/S24-precalculus/08-sequence-limits/01-sql-tables.md
source_hash: "68804722"
translator: agent
reviewed_by: ""
---

Một dãy số $a_1, a_2, a_3, \dots$ cho một số $a_n$ ứng với mỗi số tự nhiên $n \ge 1$, như trong S20. Đôi khi ta bắt đầu từ $n = 0$, như với các lần bấm máy tính. Một dãy số có thể cho bằng một công thức, chẳng hạn $a_n = \frac{n + 1}{n}$, hoặc bằng một công thức truy hồi, chẳng hạn $x_0 = 1$ và $x_{n+1} = \cos x_n$. Trước khi định nghĩa một dãy số đi về đâu, ta xem xét nhiều dãy và mô tả chúng làm gì.

## Dãy số như các chấm

Bảng của một dãy số liệt kê $a_1, a_2, a_3, \dots$ Một hình vẽ cho thấy nhiều hơn cùng một lúc. Với mỗi $n$ ta vẽ chấm $(n, a_n)$, với $n$ theo chiều ngang và $a_n$ theo chiều dọc. Các chấm không nằm trên một đường cong vẽ nối giữa chúng, vì một dãy số không có giá trị nào ở giữa các số tự nhiên của nó.

@fig:sql-kinds cho thấy bốn kiểu dáng điệu. Ở (a) và (b), các chấm tiến sát về đường nét đứt ở độ cao 1, từ một phía ở (a) và từ cả hai phía ở (b). Ở (c), các chấm không bao giờ ổn định: chúng cứ nhảy qua lại giữa hai độ cao. Ở (d), chúng tăng chậm, nhưng không dừng lại dưới bất kỳ độ cao nào: $\sqrt{n} > 100$ ngay khi $n > 10\,000$. Ta sẽ nói rằng các dãy (a) và (b) có giới hạn 1, rằng (c) không có giới hạn, và rằng (d) dần tới vô cực.

::: figure fig:sql-kinds {fig=s24-sql-kinds width=0.95}
Bốn dãy số với $n = 1, \dots, 20$. (a) Các số hạng $\frac{n+1}{n} = 1 + \frac1n$ giảm dần về 1. (b) Các số hạng $1 + \frac{(-1)^n}{n}$ nhảy sang cả hai phía của 1 và tiến sát vào nó. (c) Các số hạng $(-1)^n$ nhảy qua lại giữa $-1$ và 1 mãi mãi. (d) Các số hạng $\sqrt{n}$ tăng vượt mọi cận.
:::

::: example ex:sql-describe (Đọc một dãy số)
Mô tả các dãy $a_n = \left(\frac12\right)^n$, $b_n = \frac{(-1)^n}{n}$ và $c_n = \frac{n^2}{n + 1}$.

Các số hạng $a_n$ là $\frac12, \frac14, \frac18, \dots$ Chúng dương, mỗi số hạng bằng một nửa số hạng trước, và chúng tiến sát về 0. Các số hạng $b_n$ là $-1, \frac12, -\frac13, \frac14, \dots$ Chúng đổi dấu ở mỗi bước và tiến sát về 0 từ cả hai phía. Các số hạng $c_n$ là $\frac12, \frac43, \frac94, \frac{16}{5}, \dots$ Vì $\frac{n^2}{n + 1} = n - 1 + \frac{1}{n + 1}$, chúng nằm cao hơn $n - 1$ một chút, nên chúng tăng vượt mọi cận.
:::

## Công thức truy hồi và hình mạng nhện

Trò chơi với máy tính dùng một công thức dạng
$$ x_{n+1} = g(x_n), $$
với một hàm số $g$ và một số hạng đầu $x_0$. Trong S20 ta đã gặp những công thức như vậy cho các dãy số. Ở đây $g$ là một trong các hàm số của chúng ta, và một hình vẽ cho thấy các số hạng đi về đâu.

::: definition def:sql-cobweb (Hình mạng nhện của một công thức truy hồi)
Vẽ đồ thị của $y = g(x)$ và đường thẳng $y = x$. Bắt đầu tại điểm $(x_0, 0)$. Đi lên hoặc đi xuống đến đồ thị, gặp nó tại điểm $(x_0, x_1)$. Đi ngang đến đường thẳng $y = x$, gặp nó tại $(x_1, x_1)$. Lặp lại: lên hoặc xuống đến đồ thị, ngang đến đường thẳng. Đường đi đó là *hình mạng nhện* của công thức, và các góc của nó trên đường thẳng là các điểm $(x_n, x_n)$.
:::

Bước đi ngang đến đường thẳng biến đầu ra $x_{n+1}$ thành đầu vào tiếp theo. Nếu các số hạng tiến sát về một số $L$, đường đi tiến sát về điểm $(L, L)$. Điểm đó nằm trên đồ thị và trên đường thẳng, nên $g(L) = L$.

Trong @fig:sql-cobweb (a), đồ thị của $\cos x$ đi xuống tại chỗ nó cắt đường thẳng, và đường đi quấn quanh giao điểm theo một đường xoắn hình vuông. Đó là lý do các số hạng của máy tính nhảy lên trên và xuống dưới $0.739$. Ở (b), đồ thị đi lên tại giao điểm, và đường đi tiến đến nó từ một phía, giống như một cầu thang.

::: figure fig:sql-cobweb {fig=s24-sql-cobweb width=0.95}
(a) Hình mạng nhện của $x_{n+1} = \cos x_n$ từ $x_0 = 1$ quấn vào trong quanh giao điểm tại $0.739$. (b) Hình mạng nhện của công thức Heron $x_{n+1} = \frac12\left(x_n + \frac{2}{x_n}\right)$ từ $x_0 = 3$ đi xuống theo một cầu thang đến giao điểm tại $\sqrt2$.
:::

## Phương pháp Heron tính căn bậc hai

Heron thành Alexandria, vào thế kỷ thứ nhất, đã tính căn bậc hai bằng một công thức mà máy tính ngày nay vẫn dùng. Để tìm $\sqrt2$, lấy một số đoán $x > 0$. Nếu $x$ quá lớn thì $\frac{2}{x}$ quá nhỏ, vì tích của chúng bằng 2. Trung bình cộng của chúng là một số đoán tốt hơn.

::: example ex:sql-heron (Công thức Heron cho căn bậc hai của 2)
Cho $x_0 = 1$ và $x_{n+1} = \frac12\left(x_n + \frac{2}{x_n}\right)$. Khi đó
$$ x_1 = 1.5, \quad x_2 = 1.416\,666\,7, \quad x_3 = 1.414\,215\,7, \quad x_4 = 1.414\,213\,562\,4. $$
Vì $\sqrt2 = 1.414\,213\,562\,37\ldots$, số đoán $x_4$ đúng đến 11 chữ số thập phân sau bốn bước.
:::

Vì sao sai số giảm nhanh như vậy? Với mọi $x > 0$,
$$ \frac12\left(x + \frac{2}{x}\right) - \sqrt2 = \frac{x^2 - 2\sqrt2\,x + 2}{2x} = \frac{\left(x - \sqrt2\right)^2}{2x}. $$
Vậy
$$ x_{n+1} - \sqrt2 = \frac{\left(x_n - \sqrt2\right)^2}{2x_n}. $$
Vế phải không bao giờ âm, nên từ $x_1$ trở đi mọi số đoán đều ít nhất bằng $\sqrt2$, và khi đó $2x_n > 2$. Sai số mới nhỏ hơn một nửa bình phương của sai số cũ. Một sai số $0.002$ trở thành nhỏ hơn $0.000\,002$, và một sai số $10^{-6}$ trở thành nhỏ hơn $10^{-12}$. Số chữ số đúng tăng khoảng gấp đôi sau mỗi bước.

::: pitfall pit:sql-table (Các số hạng đầu có thể đánh lừa)
Một bảng các số hạng đầu gợi ý dãy số đi về đâu, nhưng nó không chứng minh được gì. Các số hạng $a_n = \frac{1000^n}{n!}$ là $1000$, $500\,000$, khoảng $1.7 \cdot 10^8$, và chúng cứ tăng cho tới $n = 999$, khi đó chúng có hơn 430 chữ số. Số hạng tiếp theo, $a_{1000}$, bằng $a_{999}$. Thế nhưng từ $n = 1001$ trở đi, mỗi số hạng nhỏ hơn số hạng trước nó, và ta sẽ thấy trong @sec:sql-growth rằng chúng tiến sát về 0. Chỉ một lập luận cho mọi $n$ mới giải quyết được câu hỏi.
:::

::: check chk:sql-tables
1. Viết năm số hạng đầu của $a_n = \frac{2n - 1}{n}$ và mô tả các chấm.
2. Viết năm số hạng đầu của $x_0 = 0$, $x_{n+1} = \sqrt{2 + x_n}$. Các số hạng dường như tiến đến số nào?
3. Dùng công thức Heron $x_{n+1} = \frac12\left(x_n + \frac{3}{x_n}\right)$ từ $x_0 = 2$ để tính $x_1$ và $x_2$. Chúng xấp xỉ số nào?
4. Trong một hình mạng nhện, đường đi tiến đến điểm nào khi các số hạng tiến sát về $L$, và vì sao $g(L) = L$?
:::
