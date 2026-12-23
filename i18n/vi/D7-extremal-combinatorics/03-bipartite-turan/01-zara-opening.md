---
title: "Các số 1 không tạo thành hình chữ nhật"
source: content/D7-extremal-combinatorics/03-bipartite-turan/01-zara-opening.md
source_hash: "9a9ccfb0"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với bảng trong @fig:zara-opening. Nói chung, một *ma trận gồm các số 0 và số 1* có $m$ hàng và $n$ cột là một bảng như vậy. Hai hàng và hai cột tạo thành một hình chữ nhật nếu bốn chỗ mà chúng gặp nhau đều là số 1.

## Bảng có 7 hàng

Vì sao 22 số 1 là quá nhiều? Gọi $c_j$ là số các số 1 ở cột $j$. Cột $j$ chứa $\binom{c_j}{2}$ cặp số 1, và mỗi cặp nằm trên một cặp hàng. Nếu một cặp hàng xuất hiện hai lần thì hai cột có số 1 ở cùng hai hàng đó, và đây là một hình chữ nhật. Vậy khi không có hình chữ nhật nào, ta có
$$ \sum_{j=1}^{7} \binom{c_j}{2} \le \binom{7}{2} = 21 . $$ {#eq:zara-seven}
Bây giờ giả sử $\sum_j c_j = 22$. Tổng ở vế trái nhỏ nhất khi các số $c_j$ gần bằng nhau nhất có thể. Nếu hai số trong đó hơn kém nhau từ 2 trở lên, hãy chuyển một số 1 từ cột lớn hơn sang cột nhỏ hơn, và tổng sẽ giảm. Vậy giá trị nhỏ nhất ứng với sáu cột có 3 số 1 và một cột có 4 số 1, và giá trị đó là $6 \cdot 3 + 6 = 24$. Số này lớn hơn 21. Một bảng có nhiều hơn 22 số 1 thì chứa một bảng có 22 số 1, nên 21 là số lớn nhất.

Bảng có 21 số 1 đến từ bảy điểm và bảy đường thẳng trong @fig:zara-opening. Mỗi đường thẳng có 3 điểm, mỗi điểm nằm trên 3 đường thẳng, và hai điểm bất kỳ nằm trên đúng một đường thẳng. Hệ này là [mặt phẳng Fano]{.idx}. Với 21 số 1, cận @eq:zara-seven trở thành đẳng thức: mỗi cặp hàng cùng có số 1 ở đúng một cột.

## Hàm Zarankiewicz

Năm 1951, K. Zarankiewicz đặt một câu hỏi như vậy cho các khối có 3 hàng và 3 cột. Ta cho phép các khối có kích thước bất kỳ.

::: definition def:zara-function (Hàm Zarankiewicz)
Cho $m, n, s, t \ge 1$ là các số nguyên. Lấy một ma trận gồm các số 0 và số 1, có $m$ hàng và $n$ cột. Giả sử có $s$ hàng khác nhau và $t$ cột khác nhau sao cho tất cả $st$ chỗ mà chúng gặp nhau đều là số 1. Khi đó ma trận chứa một *khối toàn số 1* cỡ $s$ nhân $t$. Các hàng này không cần nằm cạnh nhau, và các cột cũng vậy. **Hàm Zarankiewicz** $z(m, n; s, t)$ là số lớn nhất các số 1 trong một ma trận có $m$ hàng và $n$ cột không chứa khối toàn số 1 nào cỡ $s$ nhân $t$.
:::

Vậy $z(7, 7; 2, 2) = 21$. Một số tác giả dùng số nhỏ nhất buộc phải có một khối, số này lớn hơn một đơn vị nếu $s \le m$ và $t \le n$. Nếu $s > m$ hoặc $t > n$ thì không thể có khối nào, và $z(m, n; s, t) = mn$. Nếu đổi vai trò các hàng và các cột, ta được $z(m, n; s, t) = z(n, m; t, s)$.

Một ma trận có $m$ hàng và $n$ cột cũng chính là một [[bipartite-graph|đồ thị hai phía]] có hai phía là tập các hàng và tập các cột. Các số 1 là các cạnh. Một khối cỡ $s$ nhân $t$ là một [[complete-bipartite-graph|đồ thị hai phía đầy đủ]] $K_{s,t}$ mà phía có kích thước $s$ nằm trong các hàng. Vậy $z(m, n; t, t)$ là số cạnh lớn nhất của một đồ thị hai phía không chứa $K_{t,t}$ có hai phía với kích thước $m$ và $n$.

::: pitfall pit:zara-order (Thứ tự của s và t là quan trọng)
Một ma trận không có khối cỡ 1 nhân 2 thì có không quá một số 1 trong mỗi hàng, nên $z(2, 3; 1, 2) = 2$. Một ma trận không có khối cỡ 2 nhân 1 thì có không quá một số 1 trong mỗi cột, nên $z(2, 3; 2, 1) = 3$. Trong đồ thị, cả hai khối này đều là một đường đi có hai cạnh. Vậy với $s \ne t$, hàm $z(m, n; s, t)$ không cấm mọi bản sao của $K_{s,t}$, mà chỉ cấm các bản sao có $s$ đỉnh nằm trong các hàng.
:::

::: example ex:zara-small (Bảy giá trị)
Với $n = 1, \dots, 7$, các giá trị của $z(n, n; 2, 2)$ là
$$ 1, \quad 3, \quad 6, \quad 9, \quad 12, \quad 16, \quad 21 . $$
Với $n = 1$ ta lấy một số 1 duy nhất, và với $n = 2$ ta lấy ba số 1. Các cận dưới còn lại đều đến từ ma trận có 21 số 1. Bỏ đi $j$ hàng và $j$ cột. Mỗi hàng và mỗi cột có 3 số 1, nên $6j$ số 1 mất đi. Tuy nhiên, các số 1 vừa nằm trên một hàng bị bỏ vừa nằm trên một cột bị bỏ được đếm hai lần. Nếu có $r$ số 1 như vậy thì còn lại $21 - 6j + r$ số 1. Để giữ lại nhiều số 1, ta muốn có nhiều số 1 như vậy trong phần bị bỏ, và phần này cũng không có hình chữ nhật nào.

- Với $j = 2$, lấy các điểm 1 và 2 và các đường thẳng 123 và 145. Chúng chứa $r = 3$ số 1, và còn lại $21 - 12 + 3 = 12$ số 1 trong 5 hàng và 5 cột.
- Với $j = 3$, lấy các điểm 1, 2, 4 và các đường thẳng 123, 145, 246. Chúng chứa $r = 6$ số 1, và còn lại $21 - 18 + 6 = 9$ số 1 trong 4 hàng và 4 cột.
- Với $j = 4$, lấy làm phần bị bỏ một phần có 4 điểm, 4 đường thẳng và 9 số 1, có từ trường hợp $j = 3$. Khi đó còn lại $21 - 24 + 9 = 6$ số 1 trong 3 hàng và 3 cột.

Trường hợp $n = 6$ là @exr:zara-six. Với các cận trên, ta dùng lập luận ở trên. Với $n = 5$, mười ba số 1 trong 5 cột cho ít nhất $3 \cdot 3 + 2 \cdot 1 = 11$ cặp, mà chỉ được phép có $\binom{5}{2} = 10$ cặp. Với $n = 4$, mười số 1 cho ít nhất $1 + 1 + 3 + 3 = 8 > 6$ cặp. Với $n = 3$, bảy số 1 cho ít nhất $1 + 1 + 3 = 5 > 3$ cặp. Với $n = 2$, bốn số 1 là một hình chữ nhật.
:::

Có một phép đếm cho giá trị chính xác với các ma trận có số cột lớn hơn nhiều so với số hàng.

::: proposition prop:zara-wide (Ma trận rộng)
Nếu $m \ge 2$ và $n \ge \binom{m}{2}$ thì $z(m, n; 2, 2) = n + \binom{m}{2}$.
:::

::: proof
Cho một ma trận không có hình chữ nhật, với $c_j$ số 1 ở cột $j$. Với mọi số nguyên $c \ge 0$ ta có $c - 1 \le \binom{c}{2}$. Lấy tổng theo tất cả các cột, ta được $\sum_j c_j \le n + \sum_j \binom{c_j}{2} \le n + \binom{m}{2}$, vì mỗi cặp hàng xuất hiện ở không quá một cột. Để có đẳng thức, cho mỗi cặp hàng một cột riêng có đúng hai số 1 ở hai hàng này, và đặt một số 1 duy nhất vào mỗi cột trong $n - \binom{m}{2}$ cột còn lại.
:::

::: check chk:zara-opening
1. Một ma trận có 7 hàng và 7 cột có 21 số 1 và không có hình chữ nhật nào. Chỉ ra rằng mỗi cột có đúng 3 số 1.
2. Giá trị của $z(3, 10; 2, 2)$ là bao nhiêu?
3. Số $z(5, 5; 3, 3)$ trả lời câu hỏi nào về đồ thị?
:::
