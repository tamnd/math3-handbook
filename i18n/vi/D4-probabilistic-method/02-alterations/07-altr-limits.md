---
title: Giới hạn của phép xóa
source: content/D4-probabilistic-method/02-alterations/07-altr-limits.md
source_hash: "b6d5e192"
translator: agent
reviewed_by: ""
---

Số Ramsey $R(3, k)$ là số $n$ nhỏ nhất sao cho mỗi đồ thị trên $n$ đỉnh có một tam giác hoặc một tập độc lập gồm $k$ đỉnh. Một đồ thị ngẫu nhiên với $p$ nhỏ có ít tam giác, và phương pháp xóa bỏ chúng đi. Ta cũng có thể bỏ một đỉnh khỏi mỗi tập độc lập lớn, nhưng cái giá quá đắt trừ khi các tập như vậy hiếm. Vậy $p$ phải nhỏ vì các tam giác và lớn vì các tập độc lập.

::: proposition prop:altr-r3k (Phép xóa cho $R(3, k)$)
Với mọi $k \ge 11$,
$$ R(3, k) > \frac{1}{300} \left( \frac{k}{\ln k} \right)^{3/2} . $$
:::

::: proof
*Một đồ thị cho mỗi $n$.* Cho $n \ge 3$, đặt $p = n^{-2/3}$, và đặt $k(n) = \lceil 4 n^{2/3} \ln n \rceil + 1$. Lấy $G(n, p)$. Gọi $T$ là số tam giác, và $J$ là số tập độc lập gồm $k(n)$ đỉnh. Theo tính tuyến tính của kỳ vọng,
$$ \mathbb{E}[T] = \binom{n}{3} p^3 \le \frac{n^3 p^3}{6} = \frac{n}{6} . $$
Viết $a = k(n)$. Một tập $a$ đỉnh là độc lập với xác suất $(1 - p)^{\binom{a}{2}}$, và $\binom{n}{a} \le n^a$, nên với $1 - p \le e^{-p}$,
$$ \mathbb{E}[J] \le \left( n \, e^{-p (a - 1)/2} \right)^a . $$
Vì $a - 1 \ge 4 n^{2/3} \ln n$, ta có $p (a - 1)/2 \ge 2 \ln n$, và cơ số nhiều nhất là $1/n$. Vậy $\mathbb{E}[J] \le n^{-a} \le 1/3$. Bỏ một đỉnh khỏi mỗi tam giác và khỏi mỗi tập độc lập gồm $a$ đỉnh. Đồ thị còn lại không có tam giác, không có tập độc lập nào gồm $a$ đỉnh, và có ít nhất $n - T - J$ đỉnh. Kỳ vọng của $n - T - J$ ít nhất là $n - n/6 - 1/3$, và số này lớn hơn $n/2$. Vậy với một kết cục nào đó, đồ thị có hơn $n/2$ đỉnh, và $R(3, k(n)) > n/2$.

*Từ $n$ đến $k$.* Cho $k \ge 11$. Vì $k(3) = 11$, có một số $n \ge 3$ lớn nhất với $k(n) \le k$. Khi đó $R(3, k) \ge R(3, k(n)) > n/2$. Vì $k(n) > n^{2/3}$, ta có $n < k^{3/2}$, và $n + 1 \le 2n \le k^2$. Vì $k(n + 1) > k$,
$$ k - 2 < 4 (n + 1)^{2/3} \ln(n + 1) \le 4 \cdot 2^{2/3} n^{2/3} \cdot 2 \ln k < 13 \, n^{2/3} \ln k . $$
Với $k \ge 11$ ta có $k - 2 > k/2$, nên $n^{2/3} > k / (26 \ln k)$. Do đó
$$ R(3, k) > \frac{n}{2} > \frac{1}{2 \cdot 26^{3/2}} \left( \frac{k}{\ln k} \right)^{3/2} > \frac{1}{300} \left( \frac{k}{\ln k} \right)^{3/2} . $$
:::

Số mũ $3/2$ đến từ sự cân bằng trong chứng minh. Các tam giác buộc $p \le c \, n^{-2/3}$, và sau đó các tập độc lập buộc $k \ge c' \, n^{2/3} \ln n$. Nếu không có phép xóa, kỳ vọng của số tam giác phải nhỏ hơn 1. Điều đó buộc $p$ có cấp nhiều nhất là $1/n$, và khi đó một đồ thị ngẫu nhiên có các tập độc lập với cỡ tuyến tính, nên ta không được cận hữu ích nào.

## Những cận tốt hơn

Giá trị thật lớn hơn. Bổ đề địa phương của Chương 5 cho $R(3, k) \ge c (k / \ln k)^2$, như J. Spencer đã chứng minh [@spencer1977]. Năm 1995, J. H. Kim tìm ra cấp đúng $k^2 / \ln k$ bằng một quá trình ngẫu nhiên gồm nhiều bước nhỏ. Quá trình không chứa tam giác thêm từng cạnh ngẫu nhiên một và không bao giờ khép kín một tam giác. T. Bohman dùng nó để chứng minh cùng cấp đó [@bohman2009], và các công trình sau này cải thiện hằng số. Cận trên $R(3, k) \le (1 + o(1)) k^2 / \ln k$ là của J. B. Shearer. Vậy ở đây phương pháp xóa cho số mũ sai. Lý do là nó sửa riêng từng biến cố xấu và trả giá cho tất cả chúng, trong khi phần lớn các biến cố xấu ở xa nhau. Bổ đề địa phương tận dụng sự độc lập này.

## Những gì chương này chưa đề cập

Phương pháp xóa còn nhiều ứng dụng khác. Nó cho các cận dưới của số Turán của siêu đồ thị và của số cực trị của đồ thị hai phía, và nó cho các tập không có ba điểm nào lập thành cấp số cộng. Kỹ thuật nibble của Rödl chọn một phần ngẫu nhiên nhỏ của đối tượng trong mỗi vòng, qua nhiều vòng, rồi xóa các xung đột, và nó tìm ra các cặp ghép gần hoàn hảo trong siêu đồ thị. Sách của Alon và Spencer [@alon2016, Chapter 3] có thêm nhiều ví dụ, và sách của Molloy và Reed [@molloy2002] dùng nibble để tô màu đồ thị.

::: check chk:altr-limits
1. Chứng minh của @prop:altr-r3k dùng $p (a - 1)/2 \ge 2 \ln n$ ở đâu?
2. Vì sao một tập độc lập của đồ thị còn lại cũng là một tập độc lập của đồ thị ngẫu nhiên?
3. So sánh $(k / \ln k)^{3/2}$ và $(k / \ln k)^2$ với $k = 1000$.
:::
