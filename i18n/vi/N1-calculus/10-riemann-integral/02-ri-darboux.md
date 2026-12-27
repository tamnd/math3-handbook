---
title: Phân hoạch, tổng dưới và tổng trên
source: content/N1-calculus/10-riemann-integral/02-ri-darboux.md
source_hash: "2febd21a"
translator: agent
reviewed_by: ""
---

Mục này làm chính xác các bậc thang của @sec:ri-area. Trong toàn mục, $a < b$ và $f$ là một hàm bị chặn trên $[a, b]$: có một số $B$ với $|f(x)| \le B$ với mọi $x \in [a, b]$.

::: definition def:ri-partition (Phân hoạch của một khoảng)
Một **phân hoạch** của khoảng $[a, b]$ là một tập hữu hạn $P = \{x_0, x_1, \dots, x_n\}$ gồm các điểm thỏa mãn
$$ a = x_0 < x_1 < x_2 < \dots < x_n = b . $$
Các khoảng $[x_{k-1}, x_k]$ với $k = 1, \dots, n$ là các đoạn con của $P$, và $\Delta x_k = x_k - x_{k-1}$ là độ rộng của đoạn con thứ $k$.
:::

::: lean def:ri-partition
:::

Các độ rộng đều dương và có tổng bằng độ dài của khoảng: $\Delta x_1 + \dots + \Delta x_n = b - a$, vì tổng này rút gọn. Các đoạn con phủ $[a, b]$, và hai đoạn con kề nhau có chung một đầu mút.

Trên mỗi đoạn con, tập giá trị $\{f(x) : x_{k-1} \le x \le x_k\}$ bị chặn, vì $f$ bị chặn. Theo tính đầy đủ (@def:reals-supremum), tập này có cận dưới đúng và cận trên đúng. Ta viết
$$ m_k = \inf \{ f(x) : x \in [x_{k-1}, x_k] \} , \qquad M_k = \sup \{ f(x) : x \in [x_{k-1}, x_k] \} . $$
Khi đó $-B \le m_k \le M_k \le B$.

::: definition def:lower-sum (Tổng dưới)
**Tổng dưới** của $f$ ứng với phân hoạch $P$ là
$$ L(f, P) = \sum_{k=1}^{n} m_k \, \Delta x_k . $$
:::

::: lean def:lower-sum
:::

::: definition def:upper-sum (Tổng trên)
**Tổng trên** của $f$ ứng với phân hoạch $P$ là
$$ U(f, P) = \sum_{k=1}^{n} M_k \, \Delta x_k . $$
:::

::: lean def:upper-sum
:::

Với một hàm dương, $m_k \Delta x_k$ là diện tích của một hình chữ nhật nằm dưới đồ thị trên đoạn con thứ $k$, và $M_k \Delta x_k$ là diện tích của một hình chữ nhật chứa phần miền nằm trên đoạn con đó. @fig:ri-lower-upper-sums vẽ cả hai bậc thang ứng với một phân hoạch.

::: figure fig:ri-lower-upper-sums {fig=n1-lower-upper-sums width=1}
Hàm $f(x) = 1 + 1.6x - 1.05x^2 + 0.18x^3$ trên $[0, 4]$ với phân hoạch $\{0, 0.7, 1.6, 2.3, 3.3, 4\}$. (a) Mỗi hình chữ nhật có chiều cao $m_k$, cận dưới đúng của $f$ trên đoạn con của nó, và các hình chữ nhật tạo thành tổng dưới $L(f, P) \approx 5.19$. (b) Mỗi hình chữ nhật có chiều cao $M_k$, cận trên đúng, và chúng tạo thành tổng trên $U(f, P) \approx 6.65$. Trên $[x_1, x_2]$, cận trên đúng đạt tại một điểm bên trong đoạn con, và trên $[x_3, x_4]$, cận dưới đúng cũng vậy.
:::

::: example ex:ri-sums-parabola (Các tổng khi giá trị lớn nhất và nhỏ nhất đạt ở bên trong)
Cho $f(x) = x^2$ trên $[-1, 2]$ và $P = \{-1, 0, 1, 2\}$. Trên $[-1, 0]$, các giá trị của $x^2$ lấp đầy $[0, 1]$, nên $m_1 = 0$ và $M_1 = 1$. Trên $[0, 1]$, ta lại có $m_2 = 0$ và $M_2 = 1$, và trên $[1, 2]$, $m_3 = 1$ và $M_3 = 4$. Mọi độ rộng đều bằng 1, nên
$$ L(f, P) = 0 + 0 + 1 = 1 , \qquad U(f, P) = 1 + 1 + 4 = 6 . $$
Giá trị mà ta chờ đợi, $\tfrac83 - (-\tfrac13) = 3$, nằm giữa hai số này. Các đoạn con còn thô, nên hai tổng cách nhau xa.
:::

Với mỗi $k$, ta có $m \le m_k \le M_k \le M$, trong đó $m$ và $M$ là cận dưới đúng và cận trên đúng của $f$ trên toàn bộ $[a, b]$. Nhân với $\Delta x_k > 0$ rồi cộng lại:
$$ m(b - a) \le L(f, P) \le U(f, P) \le M(b - a) . $$ {#eq:ri-sum-bounds}
Vậy các tổng dưới và các tổng trên của một hàm bị chặn đều bị chặn, với mọi phân hoạch cùng một lúc.

## Phân hoạch mịn hơn

Các tổng của @ex:ri-sums-parabola cách nhau xa. Thêm điểm thì hai tổng phải gần nhau hơn, và định nghĩa cùng bổ đề tiếp theo làm điều này chính xác.

::: definition def:refinement (Phân hoạch mịn hơn)
Một phân hoạch $P'$ của $[a, b]$ là một **phân hoạch mịn hơn** phân hoạch $P$ khi $P \subseteq P'$: mỗi điểm của $P$ là một điểm của $P'$. Với hai phân hoạch bất kỳ $P$ và $Q$, hợp $P \cup Q$ mịn hơn cả hai. Ta gọi nó là phân hoạch mịn chung.
:::

::: lean def:refinement
:::

::: lemma lem:ri-refinement (Làm mịn kéo hai tổng lại gần nhau)
Nếu $P'$ mịn hơn $P$, thì
$$ L(f, P) \le L(f, P') \le U(f, P') \le U(f, P) . $$
:::

::: proof
Bất đẳng thức ở giữa là một phần của @eq:ri-sum-bounds cho $P'$. Với hai bất đẳng thức ở ngoài, trước hết giả sử $P'$ có nhiều hơn $P$ đúng một điểm: một điểm $y$ với $x_{k-1} < y < x_k$. Mọi đoạn con của $P$, trừ đoạn con thứ $k$, đều là đoạn con của $P'$, và chúng cho cùng các số hạng trong cả hai tổng. Đoạn con thứ $k$ của $P$ trở thành hai đoạn con $[x_{k-1}, y]$ và $[y, x_k]$ của $P'$. Gọi $M'$ và $M''$ là cận trên đúng của $f$ trên hai đoạn con này. Mỗi đoạn con là một tập con của $[x_{k-1}, x_k]$, và cận trên đúng của một tập con không vượt quá cận trên đúng của tập lớn, nên $M' \le M_k$ và $M'' \le M_k$. Do đó
$$ M'(y - x_{k-1}) + M''(x_k - y) \le M_k (y - x_{k-1}) + M_k (x_k - y) = M_k \Delta x_k , $$
và $U(f, P') \le U(f, P)$. Với các cận dưới đúng, tương tự ta có $m' \ge m_k$ và $m'' \ge m_k$, và $L(f, P') \ge L(f, P)$.

Một phân hoạch mịn hơn tổng quát thêm vào hữu hạn điểm, mỗi lần một điểm. Mỗi bước giữ nguyên cả hai bất đẳng thức, nên theo quy nạp trên số điểm thêm vào, chúng đúng với $P'$.
:::

::: lean lem:ri-refinement
:::

@fig:ri-refinement vẽ một bước của chứng minh. Trên đoạn con $[1, 3]$, cận trên đúng đạt tại $1.5$, và cận dưới đúng đạt tại đầu mút 3. Điểm mới $2.2$ cắt ra phần của đoạn con nơi các giá trị thấp, và nó nâng hình chữ nhật dưới ở phần bên trái. Ở phần bên phải, nó hạ hình chữ nhật trên xuống.

::: figure fig:ri-refinement {fig=n1-refinement width=1}
Hàm $f(x) = 0.8 + 0.9x - 0.3x^2$ trên $[0, 3]$. Các hình chữ nhật đậm tạo thành tổng dưới, và các hình chữ nhật nhạt vươn lên tới tổng trên. (a) Phân hoạch $\{0, 1, 3\}$. (b) Phân hoạch mịn hơn $\{0, 1, 2.2, 3\}$; các đường nét đứt chỉ các hình chữ nhật cũ trên $[1, 3]$. Tổng trên giảm $0.1176$ và tổng dưới tăng $0.6336$.
:::

Bổ đề trên so sánh một phân hoạch với các phân hoạch mịn hơn nó. Bổ đề tiếp theo so sánh hai phân hoạch bất kỳ, và nó là lý do khiến định nghĩa tích phân ở mục sau dùng được.

::: lemma lem:ri-lower-upper (Mỗi tổng dưới nằm dưới mỗi tổng trên)
Với hai phân hoạch bất kỳ $P$ và $Q$ của $[a, b]$,
$$ L(f, P) \le U(f, Q) . $$
:::

::: proof
Gọi $R = P \cup Q$ là phân hoạch mịn chung. Áp dụng @lem:ri-refinement cho $P$ và $R$, rồi cho $Q$ và $R$, ta có
$$ L(f, P) \le L(f, R) \le U(f, R) \le U(f, Q) . $$
:::

::: lean lem:ri-lower-upper
:::

Bổ đề này không hiển nhiên từ các định nghĩa. Với một hàm dương, nó nói rằng mỗi bậc thang trong có diện tích nhỏ hơn mỗi bậc thang ngoài, ngay cả khi hai bậc thang đến từ hai cách chia $[a, b]$ không liên quan gì đến nhau. Chứng minh đi qua một bậc thang thứ ba, mịn hơn cả hai.

::: pitfall pit:ri-infimum-not-value
Cận dưới đúng $m_k$ không nhất thiết là một giá trị của $f$ trên đoạn con. Với $f(x) = x$ khi $0 < x \le 1$ và $f(0) = 1$, cận dưới đúng trên $[0, \tfrac12]$ là 0, và $f$ không bao giờ nhận giá trị 0. Định nghĩa tổng dưới dùng cận dưới đúng, không dùng giá trị nhỏ nhất, nên nó dùng được cho mọi hàm bị chặn. Với một hàm liên tục, định lý giá trị lớn nhất nhỏ nhất (@thm:extreme-value) làm cho $m_k$ và $M_k$ là những giá trị của $f$.
:::

::: check chk:ri-darboux
1. Tính $L(f, P)$ và $U(f, P)$ với $f(x) = 3 - x$ trên $[0, 2]$ và $P = \{0, \tfrac12, 2\}$.
2. Thêm điểm 1 vào phân hoạch của câu thứ nhất, và kiểm tra các bất đẳng thức của @lem:ri-refinement.
3. Với $P = \{0, \tfrac12, 1\}$ và $Q = \{0, \tfrac13, 1\}$, hãy viết phân hoạch mịn chung.
:::
