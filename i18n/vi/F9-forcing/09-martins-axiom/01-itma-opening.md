---
title: 'Giữa $\aleph_0$ và continuum'
source: content/F9-forcing/09-martins-axiom/01-itma-opening.md
source_hash: "1870c160"
translator: agent
reviewed_by: ""
---

Cho $x_0, x_1, x_2, \dots$ là một danh sách các số thực, và cho $\varepsilon > 0$. Đặt quanh $x_n$ một khoảng mở có độ dài $\varepsilon / 2^{n + 2}$. Các khoảng này phủ tập đã cho, và tổng độ dài của chúng là $\varepsilon / 2$. Vậy một tập đếm được có độ đo không.

Bây giờ cho $X$ là một tập gồm $\aleph_1$ số thực. Ta có thể liệt kê $X$ thành $x_\alpha$ với $\alpha < \omega_1$. Nhưng không có các độ dài dương $\ell_\alpha$ với $\alpha < \omega_1$ nào có tổng hữu hạn. Với một $n$ nào đó, sẽ có không đếm được độ dài lớn hơn $1 / n$. Vậy phủ đơn giản này không dùng được. Có một phủ tốt hơn, chỉ gồm đếm được khoảng, hay không?

## Câu trả lời phụ thuộc vào mô hình

Nếu CH đúng, thì đoạn $[0, 1]$ có $\aleph_1$ phần tử, và đoạn này không có độ đo không (@thm:leb-interval-not-null). Vậy câu hỏi chỉ đáng quan tâm khi CH sai. Sau đây là những gì các mô hình của tập sách này nói.

- Lấy một mô hình của CH và thêm $\aleph_2$ số thực *ngẫu nhiên*, với các điều kiện là những tập có độ đo dương. Khi đó CH sai, và có một tập gồm $\aleph_1$ số thực *không* có độ đo không [@blass2010]. Ta chỉ nhắc đến kết quả này. Phần sau không cần đến nó.
- Ở cuối Mục 9.7, ta có một mô hình mà trong đó CH sai và *mỗi* tập gồm $\aleph_1$ số thực đều có độ đo không.

Vậy nếu ZFC phi mâu thuẫn, thì ZFC cùng với phủ định của CH không quyết định câu hỏi này. Điều tương tự xảy ra với những câu hỏi khác thuộc loại này.

1. Có phải mỗi tập gồm $\aleph_1$ số thực đều có độ đo không hay không?
2. Có phải hợp của $\aleph_1$ tập có độ đo không luôn là một tập có độ đo không hay không?
3. Cho $\aleph_1$ hàm $f_\alpha: \omega \to \omega$. Có một hàm $g$ sao cho, với mỗi $\alpha$, ta có $f_\alpha(n) \le g(n)$ với mọi $n$, trừ một số hữu hạn $n$, hay không?

Nếu thay $\aleph_1$ bằng $\aleph_0$, thì cả ba câu trả lời là có. Với $2^{\aleph_0}$, cả ba câu trả lời là không: lấy mọi số thực, mọi tập có một điểm, và mọi hàm.

## Một phủ phải làm gì

Ta trở lại câu hỏi 1, và tìm một phủ theo cách ta tìm một đối tượng generic. Cố định $\varepsilon > 0$. Một *điều kiện* là một hợp hữu hạn $p$ của các khoảng mở có đầu mút hữu tỉ với tổng độ dài nhỏ hơn $\varepsilon$. Đây là một lời hứa: các điểm của $p$ sẽ được phủ. Một điều kiện mạnh hơn là một hợp lớn hơn. Chẳng hạn, cho $\varepsilon = 1$ và
$$ p = \left(0, \tfrac{1}{4}\right) \cup \left(1, \tfrac{3}{2}\right) . $$
Tổng độ dài là $\frac{3}{4}$, nên còn trống độ dài $\frac{1}{4}$. Dù người khác nêu ra số thực $x$ nào, ta cũng có thể thêm một khoảng có độ dài $\frac{1}{8}$ chứa $x$, với các đầu mút hữu tỉ. Vậy với mỗi $x$, tập
$$ D_x = \{p : x \in p\} $$
là trù mật. Nếu một bộ lọc $G$ gặp $D_x$, thì tập mở $U = \bigcup G$ chứa $x$.

Với đếm được điểm $x$, một bộ lọc như vậy tồn tại theo bổ đề Rasiowa-Sikorski (@lem:fpos-rasiowa-sikorski). Đó chính là chứng minh ở trên, nói bằng lời khác. Với $\aleph_1$ điểm của $X$, ta cần một bộ lọc gặp $\aleph_1$ tập trù mật. Bổ đề không cho một bộ lọc như vậy. Chứng minh của bổ đề đi xuống theo một dãy $p_0 \ge p_1 \ge p_2 \ge \dots$, mỗi bước ứng với một tập trù mật. Sau vô hạn bước, không có lý do gì để có một điều kiện nằm dưới tất cả các điều kiện này. Sau đây là một dãy không có điều kiện nào như vậy: cho các $p_n$ là một dãy tăng các hợp có độ dài tiến đến $1$.

Tuy vậy, giả sử có một bộ lọc $G$ gặp $D_x$ với mỗi $x \in X$. Khi đó $X \subseteq U$. Hữu hạn điều kiện bất kỳ trong $G$ đều nằm trong cùng một điều kiện của $G$. Vậy mỗi phần hữu hạn của $U$ có độ dài nhỏ hơn $\varepsilon$, và ta sẽ thấy rằng $U$ được phủ bởi các khoảng có tổng độ dài không vượt quá $\varepsilon$. Ta làm được như vậy với mỗi $\varepsilon$, nên $X$ có độ đo không.

Vậy một giả thiết về *một* poset, “có một bộ lọc gặp $\aleph_1$ tập trù mật này”, trả lời câu hỏi 1. Mỗi câu hỏi trong hai câu hỏi còn lại cũng dẫn đến một poset. Ta có phải thêm một tiên đề cho mỗi poset đó không? Ở đây một tính chất chung giúp ta: không poset nào trong số này có một phản xích không đếm được. Tiên đề Martin nói rằng bộ lọc tồn tại đối với mọi poset như vậy.

::: check chk:itma-opening
1. Cho $\varepsilon = 1$ và $p = (0, \frac{1}{4}) \cup (1, \frac{3}{2})$. Tìm một mở rộng của $p$ chứa các điểm $2$, $3$ và $4$.
2. Viết ra một dãy $p_0 \ge p_1 \ge \dots$ gồm các điều kiện với $\varepsilon = 1$ mà không có cận dưới trong poset này.
3. Vì sao câu trả lời cho câu hỏi 3 đối với mọi hàm $f: \omega \to \omega$ phải là không? Với một $g$ cho trước, hãy nêu một hàm không nằm dưới $g$ tại hầu hết mọi chỗ.
4. Giả sử CH đúng. Các câu trả lời cho ba câu hỏi là gì?
:::
