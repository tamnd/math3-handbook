---
title: Tập Vitali
source: content/N6-measure/01-riemann-not-enough/05-riem-vitali.md
source_hash: "968c5853"
translator: agent
reviewed_by: ""
---

Ba quy tắc của @sec:riem-length không thể cùng đúng. Năm 1905 Vitali đã tìm ra tập phá vỡ chúng [@vitali1905]. Mục này dựng tập đó trên một đường tròn, nơi ý tưởng có thể vẽ ra được, rồi chứng minh rằng nó không có độ dài.

## Các lớp trên một đường tròn

Dán hai đầu của $[0, 1)$ lại để được một đường tròn, và gọi hai điểm $x$ và $y$ của $[0, 1)$ là có quan hệ, $x \sim y$, khi $x - y$ là số hữu tỉ. Đây là một [[equivalence-relation|quan hệ tương đương]], vì $x - x = 0$, và tổng và số đối của các số hữu tỉ là số hữu tỉ. [[equivalence-class|Lớp]] của $x$ là tập các điểm $x + r$ lấy theo mod $1$, với $r$ hữu tỉ. @fig:riem-vitali-circle vẽ tám điểm của mỗi lớp trong ba lớp, các lớp của $0$, $\sqrt 2 - 1$ và $\pi - 3$.

::: figure fig:riem-vitali-circle {fig=n6-riem-vitali-circle width=0.5}
Đường tròn $[0, 1)$ với hai đầu được dán lại, và các điểm $x_0 + k/8$ mod $1$, $k = 0, \dots, 7$, với $x_0 = 0$, $\sqrt 2 - 1$ và $\pi - 3$. Mỗi màu là một phần của một lớp của quan hệ $x - y \in \mathbb{Q}$. Mũi tên là phép quay một góc $\frac14$ vòng, biến mỗi lớp thành chính nó. Các vòng tròn đánh dấu một điểm của mỗi lớp, sự lựa chọn mà một tập Vitali thực hiện.
:::

Hình vẽ cho thấy bốn điều.

1. Không có hai lớp nào giao nhau; lớp của $0$ và lớp của $\sqrt 2 - 1$ khác nhau vì $\sqrt 2 - 1$ là số vô tỉ.
2. Mỗi lớp đếm được, và trù mật: nó gặp mọi cung của đường tròn.
3. Có không đếm được lớp, vì chúng phủ [[uncountable-set|tập không đếm được]] $[0, 1)$ (@ex:card-reals-uncountable).
4. Quay đường tròn một lượng hữu tỉ biến mỗi lớp thành chính nó.

## Chọn một điểm từ mỗi lớp

Chọn một điểm từ mỗi lớp. Không có quy tắc nào cho biết nên lấy điểm nào từ không đếm được lớp, nhưng [[axiom-of-choice|tiên đề chọn]] (@def:zfc-choice) nói rằng có thể thực hiện một sự lựa chọn như vậy.

::: definition def:riem-vitali-set (Tập Vitali)
Một **tập Vitali** là một tập $V \subseteq [0, 1)$ chứa đúng một điểm của mỗi lớp của quan hệ $x \sim y \iff x - y \in \mathbb{Q}$.
:::

Trong @fig:riem-vitali-circle các vòng tròn chỉ ra ba trong số các lựa chọn. Không có hai điểm nào của $V$ hơn kém nhau một số hữu tỉ, nên $V$ không chứa khoảng nào.

## Mâu thuẫn

Trên đường thẳng, khi không dán, các tịnh tiến hữu tỉ của $V$ lấp đầy $[0, 1)$ mà không chồng lên nhau. @fig:riem-vitali-tiles vẽ sáu trong số chúng, với một đám bụi điểm đại diện cho $V$.

::: figure fig:riem-vitali-tiles {fig=n6-riem-vitali-tiles width=0.85}
Các tịnh tiến $V + q$ với $q = -1$, $-\frac12$, $0$, $\frac13$, $\frac12$ và $1$, sáu trong số đếm được các số hữu tỉ $q \in [-1, 1]$. Một đám bụi $40$ điểm đại diện cho $V$. Các hàng rời nhau, cùng nhau chúng phủ dải tô bóng $[0, 1)$, và tất cả nằm trong $[-1, 2)$. Nếu $V$ có độ dài, thì tổng độ dài các hàng sẽ bằng $0$ hoặc vô hạn, đồng thời phải nằm giữa $1$ và $3$.
:::

::: theorem thm:riem-vitali (Vitali)
Không có hàm $m$ nào trên mọi tập con của $\mathbb{R}$ với giá trị trong $[0, \infty]$ vừa mở rộng độ dài (L1), vừa bất biến tịnh tiến (L2) và vừa cộng tính đếm được (L3).
:::

::: proof
Giả sử $m$ thỏa mãn ba quy tắc, và cho $V$ là một tập Vitali. Liệt kê các số hữu tỉ của $[-1, 1]$ là $q_1, q_2, q_3, \dots$ (@thm:rationals-countable), và đặt $V_n = V + q_n$.

Các tập $V_n$ rời nhau. Nếu $v + q_n = w + q_k$ với $v, w \in V$, thì $v - w = q_k - q_n$ là số hữu tỉ, nên $v$ và $w$ nằm trong cùng một lớp. Khi đó $v = w$, vì $V$ có đúng một điểm trong mỗi lớp, và do đó $q_n = q_k$.

Hợp của chúng chứa $[0, 1)$. Cho $x \in [0, 1)$, và gọi $v$ là điểm của $V$ trong lớp của $x$. Khi đó $x - v$ là số hữu tỉ và nằm trong $(-1, 1)$, nên $x - v = q_n$ với một $n$ nào đó, và $x = v + q_n \in V_n$.

Hợp của chúng nằm trong $[-1, 2)$, vì $V \subseteq [0, 1)$ và $q_n \in [-1, 1]$.

Theo L2 mọi $V_n$ có $m(V_n) = m(V)$. Theo L3 và tính đơn điệu (@prop:riem-wish-consequences) và theo L1,
$$ 1 = m([0, 1)) \le m\left(\bigcup_n V_n\right) = \sum_{n=1}^\infty m(V) \le m([-1, 2)) = 3 . $$
Tổng bằng $0$ nếu $m(V) = 0$ và vô hạn nếu $m(V) > 0$. Không giá trị nào nằm trong $[1, 3]$.
:::

## Bỏ quy tắc nào

Phải bỏ một điều gì đó. L1 và L2 là những gì ta hiểu về độ dài, nên các khả năng là như sau.

1. Bỏ tính cộng tính đếm được. Banach đã tìm ra một mở rộng cộng tính hữu hạn, bất biến tịnh tiến của độ dài lên mọi tập con của đường thẳng [@banach1923], nhưng nó không duy nhất và thiếu phần 3 của @prop:riem-wish-consequences.
2. Bỏ tiên đề chọn. Có những mô hình của lý thuyết tập hợp không có tiên đề chọn trong đó mọi tập con của đường thẳng đều có độ dài [@tomkowiczwagon2016], nhưng giải tích dùng tiên đề chọn ở nhiều chỗ.
3. Chỉ đo một số tập, các tập đo được, đóng với các phép toán đếm được mà giới hạn sử dụng. Đây là con đường của Lebesgue [@lebesgue1902] và của cuốn sách này.

Chương 2 và 3 dựng một họ như thế; $V$ không thuộc họ đó.

::: check chk:riem-vitali
1. $\frac12$ có quan hệ với $\frac13$ không? $\frac12$ có quan hệ với $\frac{\sqrt 2}{2}$ không?
2. Vì sao các tập $V + q_n$ trong chứng minh của @thm:riem-vitali không nằm hết trong $[0, 1)$, và vì sao chứng minh không lấy chúng theo mod $1$?
3. Chạy lại chứng minh với các số hữu tỉ của $[-\frac12, \frac12]$ thay cho các số hữu tỉ của $[-1, 1]$. Bước nào thất bại?
:::
