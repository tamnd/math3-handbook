---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/02-linear-extensions/exercises.md
source_hash: "9e1e3d42"
translator: agent
reviewed_by: ""
---

::: exercise exr:lnx-small {level=1}
Cho $V$ là tập sắp thứ tự chỉ có các quan hệ $a < b$ và $a < c$. Liệt kê các mở rộng tuyến tính của $V$ và của tập sắp thứ tự chỉ có các quan hệ $b < a$ và $c < a$. Sau đó dùng @prop:lnx-sums để tính $e(2 + 1 + 1)$ và $e(B_2 + 1)$.
:::

::: exercise exr:lnx-dual {level=1}
Tập sắp thứ tự đối ngẫu $P^*$ của một tập sắp thứ tự $P$ có cùng các phần tử, với $x \le y$ trong $P^*$ khi và chỉ khi $y \le x$ trong $P$. Chỉ ra rằng phép đảo ngược một danh sách biến tập các mở rộng tuyến tính của $P$ lên tập các mở rộng tuyến tính của $P^*$. Suy ra rằng $e(P^*) = e(P)$, rằng $p(x, y)$ trong $P^*$ bằng $p(y, x)$ trong $P$, và rằng $\delta(P^*) = \delta(P)$. Sau đó chỉ ra rằng $e(P) = n! / \prod_{x \in P} \lvert \{y : y \ge x\} \rvert$ khi mỗi phần tử của $P$ phủ nhiều nhất một phần tử.
:::

::: exercise exr:lnx-zigzag {level=1}
Hàng rào có năm phần tử chỉ có các quan hệ $a < b$, $c < b$, $c < d$ và $e < d$. Dùng @eq:lnx-last một lần, rồi dùng @prop:lnx-sums, để chỉ ra rằng nó có $16$ mở rộng tuyến tính.
:::

::: exercise exr:lnx-omega-small {level=1}
(a) Với một xích có $n$ phần tử, chỉ ra rằng $c_k = \binom{n - 1}{k - 1}$ trong @thm:lnx-order-polynomial. Kiểm tra rằng khi đó @eq:lnx-omega-sum cho $\binom{m + n - 1}{n}$. (b) Với tập sắp thứ tự $V$ của @exr:lnx-small, chỉ ra rằng $\Omega(V, m) = 1^2 + 2^2 + \dots + m^2 = m (m + 1)(2m + 1)/6$. Đọc $e(V)$ từ hệ số cao nhất.
:::

::: exercise exr:lnx-chain-point {level=1}
Cho $n \ge 1$, và cho $P$ gồm một xích $a_1 < \dots < a_n$ và thêm một phần tử $c$ không so sánh được với bất kỳ $a_i$ nào. Chỉ ra rằng $p(c, a_i) = i/(n + 1)$. Suy ra rằng $\delta(P) = \lfloor (n + 1)/2 \rfloor / (n + 1)$, và rằng $\delta(P) \ge 1/3$, với dấu bằng chỉ khi $n = 2$.
:::

::: exercise exr:lnx-grid-three {level=2}
Cho $P$ là tập chín cặp $(i, j)$ với $1 \le i, j \le 3$, với $(i, j) \le (i', j')$ khi $i \le i'$ và $j \le j'$. Chỉ ra rằng một tập dưới được cho bởi ba số $3 \ge \lambda_1 \ge \lambda_2 \ge \lambda_3 \ge 0$, trong đó hàng $i$ chứa các cặp $(i, 1), \dots, (i, \lambda_i)$. Chỉ ra rằng có $20$ tập dưới. Điền bảng của @alg:lnx-count bằng tay và chỉ ra rằng $e(P) = 42$.
:::

::: exercise exr:lnx-disjoint-union {level=2}
(a) Cho $P_1, \dots, P_k$ là các tập sắp thứ tự hữu hạn có lần lượt $n_1, \dots, n_k$ phần tử, và đặt $n = n_1 + \dots + n_k$. Chỉ ra rằng $e(P_1 + \dots + P_k) = \frac{n!}{n_1! \cdots n_k!} \, e(P_1) \cdots e(P_k)$. (b) Chỉ ra rằng $F(P + Q) = \binom{k + m}{k} F(P) \, F(Q)$ cho các tập sắp thứ tự có $k$ và $m$ phần tử. Do đó nếu $e = F$ đúng cho $P$ và cho $Q$, thì nó đúng cho $P + Q$. (c) Tính $e(2 + 2 + 2)$.
:::

::: exercise exr:lnx-binary-15 {level=2}
Cho $T$ là cây nhị phân đầy đủ có $15$ nút và bốn tầng, xem như một tập sắp thứ tự với gốc là phần tử lớn nhất. Chỉ ra rằng $e(T) = 21964800$.
:::

::: exercise exr:lnx-strict-chains {level=2}
Cho $P$ là một tập sắp thứ tự hữu hạn và $k \ge 1$. (a) Chỉ ra rằng có một tương ứng một-một giữa các ánh xạ bảo toàn thứ tự từ $P$ lên $[k]$ và các xích gồm các tập dưới $\varnothing = D_0 \subsetneq D_1 \subsetneq \dots \subsetneq D_k = P$. (b) Với $k = n$, chỉ ra rằng mỗi bước thêm một phần tử, và suy ra lại $c_n = e(P)$. (c) Chỉ ra rằng $c_2 = 2^n - 2$ với một phản xích có $n$ phần tử, và $c_2 = 4$ với $2 + 1$.
:::

::: exercise exr:lnx-omega-ordinal {level=2}
Cho $A_k$ là một phản xích có $k$ phần tử. Chỉ ra rằng
$$ \Omega(A_k \oplus A_l, m) = \sum_{t=1}^{m} \bigl( t^k - (t - 1)^k \bigr) (m - t + 1)^l . $$
Dùng giá trị lớn nhất $t$ trên $A_k$. Kiểm tra công thức với $k = l = 1$, và với $k = l = 2$ và $m = 2$ bằng cách liệt kê các ánh xạ. $e(A_k \oplus A_l)$ bằng bao nhiêu?
:::

::: exercise exr:lnx-compute-delta {level=2 compute=true}
Viết một chương trình tính $\delta(P)$ cho mọi tập sắp thứ tự có nhiều nhất năm phần tử. Bạn có thể dùng các hàm `Count` và `Delta` của `examples/D13/linext`, hoặc tự viết. Kiểm tra các danh sách giá trị trong @sec:lnx-balance. Tìm một tập sắp thứ tự có năm phần tử và $\delta(P) = 4/11$.
:::

::: exercise exr:lnx-swap-graph-antichain {level=2}
Cho $P$ là một phản xích có $n$ phần tử. Nối hai mở rộng tuyến tính bằng một cạnh khi mở rộng này nhận được từ mở rộng kia bằng một phép đổi chỗ hai phần tử kề nhau. Chỉ ra rằng mỗi đỉnh có $n - 1$ đỉnh kề, rằng khoảng cách giữa hai thứ tự là số cặp phần tử có thứ tự khác nhau trong hai thứ tự đó, và rằng khoảng cách lớn nhất là $\binom{n}{2}$. Chỉ ra rằng đồ thị này là đồ thị hai phía. Vẽ nó với $n = 3$.
:::

::: exercise exr:lnx-sums-of-two-one {level=3}
(a) Cho $P$ và $Q$ là hai tập sắp thứ tự hữu hạn. Chỉ ra rằng $p(x, y)$ trong $P \oplus Q$ bằng $p(x, y)$ trong $P$ với $x, y \in P$, và điều tương tự đúng cho $Q$. Suy ra rằng $\delta(P \oplus Q) = \max(\delta(P), \delta(Q))$. (b) Chỉ ra rằng mỗi tổng thứ tự của các phần tử đơn lẻ và các bản sao của $2 + 1$, trong đó có ít nhất một bản sao của $2 + 1$, đều có $\delta = 1/3$. (c) Tìm $\delta$ cho mỗi tập sắp thứ tự trong năm tập sắp thứ tự có ba phần tử, sai khác một phép đẳng cấu. Chỉ ra rằng $2 + 1$ là tập duy nhất có $\delta = 1/3$.
:::

::: exercise exr:lnx-automorphism {level=3}
Một tự đẳng cấu của $P$ là một song ánh $\sigma : P \to P$ sao cho $x \le y$ khi và chỉ khi $\sigma(x) \le \sigma(y)$. (a) Chỉ ra rằng $p(\sigma(u), \sigma(v)) = p(u, v)$ với mọi $u \ne v$. (b) Cho $\sigma(x) = y$ và $\sigma(y) = x$ với $x \ne y$. Chỉ ra rằng $x$ và $y$ không so sánh được và $p(x, y) = 1/2$. (c) Cho $x, \sigma(x), \sigma^2(x)$ đôi một khác nhau, với $\sigma^3(x) = x$. Chỉ ra rằng ba phần tử này đôi một không so sánh được và $1/3 \le p(x, \sigma(x)) \le 2/3$. Do đó giả thuyết đúng cho $P$.
:::

::: exercise exr:lnx-sorting {level=3}
(a) Giả sử giả thuyết $1/3$-$2/3$ đúng. Chỉ ra rằng có thể tìm một mở rộng tuyến tính chưa biết của một tập sắp thứ tự hữu hạn $P$ với nhiều nhất $\log_{3/2} e(P) = \log_2 e(P) / \log_2 (3/2)$ câu hỏi. Mỗi lần hãy hỏi về một cặp cân bằng, và dùng tập sắp thứ tự $Q$ của @sec:lnx-balance. (b) Chỉ ra rằng không cần đến giả thuyết khi $P$ có độ rộng nhiều nhất là $2$.
:::

::: exercise exr:lnx-centroid {level=4 source=kahnlinial1991}
Bài tập này chứng minh cận của @sec:lnx-balance: nếu $\overline{r}(x) \le \overline{r}(y)$, thì $p(x, y) \ge 1/e$. Bài tập đi theo [@kahnlinial1991, p. 365], nơi cận được phát biểu cho $\overline{r}(x) = \overline{r}(y)$. Bản thảo [@aireschanpakpanova2026, Lemma 2.1] nhận xét rằng chứng minh bao hàm trường hợp $\overline{r}(x) \le \overline{r}(y)$. Cho $P$ có $n$ phần tử. Đa diện thứ tự của nó là tập $\mathcal{O}(P)$ gồm các hàm $f : P \to [0, 1]$ với $f(u) \le f(v)$ mỗi khi $u \le v$. Ta xem $f$ như một điểm của $\mathbb{R}^n$.

1. Với một mở rộng tuyến tính $L = x_1, \dots, x_n$, gọi $\Delta_L$ là tập các $f$ với $0 \le f(x_1) \le \dots \le f(x_n) \le 1$. Chỉ ra rằng $\Delta_L$ có thể tích $1/n!$, và rằng $\mathcal{O}(P)$ là hợp của $e(P)$ tập $\Delta_L$, và các tập này chỉ giao nhau trên các tập có thể tích $0$.
2. Cho $U_1, \dots, U_n$ là các biến ngẫu nhiên độc lập có phân phối đều trên $[0, 1]$, và gọi $U_{(k)}$ là biến nhỏ thứ $k$. Dùng $\mathbb{E}\, U_{(k)} = k/(n + 1)$ để chỉ ra rằng trọng tâm $g$ của $\mathcal{O}(P)$ có $g(u) = \overline{r}(u)/(n + 1)$.
3. Chỉ ra rằng $p(x, y)$ là tỉ phần thể tích của $\mathcal{O}(P)$ nằm trong nửa không gian $f(x) \le f(y)$.
4. Cho $K$ là một vật lồi trong $\mathbb{R}^n$, và cho một siêu phẳng đi qua trọng tâm của nó. Bất đẳng thức Grünbaum [@grunbaum1960] nói rằng mỗi phía đóng của siêu phẳng chứa ít nhất tỉ phần $(n/(n + 1))^n$ của thể tích của $K$. Áp dụng nó cho siêu phẳng $f(y) - f(x) = g(y) - g(x)$, và chỉ ra rằng $(n/(n + 1))^n > 1/e$.
:::

::: exercise exr:lnx-lean-extension {level=2 lean=true}
Trong Lean, cho $2 + 1$ các phần tử $0, 1, 2$ của `Fin 3`, với $0 < 1$ là quan hệ ngặt duy nhất. Phát biểu thứ nhất nói rằng mỗi quan hệ của $2 + 1$ đúng trong thứ tự của `Fin 3`, nên danh sách $0, 1, 2$ là một mở rộng tuyến tính. Phát biểu thứ hai là định lý Szpilrajn cho một thứ tự bộ phận cho dưới dạng một quan hệ $r$. Chứng minh cả hai. Tên `IsLinearOrder α s` nghĩa là $s$ là một thứ tự toàn phần, và `r ≤ s` nghĩa là $r\,a\,b$ kéo theo $s\,a\,b$.

```lean
example : ∀ x y : Fin 3, (x = y ∨ (x = 0 ∧ y = 1)) → x ≤ y := by
  sorry

example {α : Type*} (r : α → α → Prop) [IsPartialOrder α r] :
    ∃ s : α → α → Prop, IsLinearOrder α s ∧ r ≤ s := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao, với một câu hỏi, trọng tài của @sec:lnx-opening không thể làm tốt hơn một cách chia theo tỉ lệ $1$:$2$. Sau đó hỏi xem có tập sắp thứ tự nào buộc mọi câu hỏi đều tệ hơn không.
- Công thức rừng của @thm:lnx-forest là chính xác, nhưng cùng thương số đó chỉ là một cận dưới cho các tập sắp thứ tự khác. Tìm một tập sắp thứ tự mà cận cách xa $e(P)$, và thảo luận vì sao.
- Giả thuyết dễ phát biểu và đã là bài toán mở trong nhiều thập kỷ. Một chứng minh cho độ rộng $2$ vừa trong một trang, nhưng vào ngày 29 tháng 12 năm 2026 chưa có chứng minh nào được bình duyệt cho mọi tập sắp thứ tự. Điều gì làm cho một chứng minh tổng quát trở nên khó?
- *Dạy lại cho người khác.* Giải thích dãy đi xuống trong chứng minh của @thm:lnx-width-two trên bảng đen với @fig:lnx-ladder. Hỏi người nghe vì sao các bước không thể nhảy qua khoảng từ $1/3$ đến $2/3$.
- Dự án: Với mỗi $n \le 7$, tính $\delta(P)$ cho mọi tập sắp thứ tự có $n$ phần tử, sai khác một phép đẳng cấu. Liệt kê các tập sắp thứ tự có $\delta(P) = 1/3$, và so sánh chúng với các tổng thứ tự của @exr:lnx-sums-of-two-one.
