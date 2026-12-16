---
title: Bước nhảy và hàm Cantor
source: content/N3-real-analysis/12-bounded-variation/03-bv-jumps.md
source_hash: "72875dd2"
translator: agent
reviewed_by: ""
---

Một hàm tăng có thể tăng theo hai cách: bằng các bước nhảy tại từng điểm, và một cách liên tục. Mục này tách hai phần đó ra. Sau đó nó dựng hàm Cantor, hàm này tăng từ $0$ đến $1$ mà không có bước nhảy nào, nhưng chỉ tăng trên tập Cantor.

## Các bước nhảy của một hàm tăng

Cho $f$ tăng trên $[a, b]$. Theo @prop:cont-monotone-one-sided, nó có các giới hạn một phía $f(c^-)$ và $f(c^+)$ tại mỗi điểm $c$, với $f(c^-) \le f(c) \le f(c^+)$. Ta đặt $f(a^-) = f(a)$ và $f(b^+) = f(b)$. Bước nhảy của $f$ tại $c$ là
$$ \sigma(c) = f(c^+) - f(c^-) \ge 0 , $$
và $f$ liên tục tại $c$ đúng khi $\sigma(c) = 0$. Các bước nhảy tại các điểm khác nhau không thể chồng lên nhau: chúng nằm gọn trong lượng tăng toàn phần.

::: lemma lem:bv-jump-sum (Các bước nhảy nằm gọn trong lượng tăng)
Cho $f$ tăng trên $[a, b]$, cho $a \le x < y \le b$, và cho $x < c_1 < \dots < c_k < y$. Khi đó
$$ \big( f(x^+) - f(x) \big) + \sum_{j = 1}^{k} \sigma(c_j) + \big( f(y) - f(y^-) \big) \le f(y) - f(x) . $$
:::

::: proof
Chọn các điểm $x < w_0 < u_1 < c_1 < w_1 < u_2 < c_2 < \dots < c_k < w_k < u_{k+1} < y$. Vì $f$ tăng, $f(x^+) - f(x) \le f(w_0) - f(x)$, $\sigma(c_j) \le f(w_j) - f(u_j)$ và $f(y) - f(y^-) \le f(y) - f(u_{k+1})$. Các khoảng $[x, w_0]$, $[u_j, w_j]$ và $[u_{k+1}, y]$ không chồng lên nhau, nên tổng các lượng tăng của $f$ trên chúng nhiều nhất là $f(y) - f(x)$.
:::

Với $x = a$ và $y = b$, bổ đề cho thấy rằng với mỗi $m$ có nhiều nhất $m (f(b) - f(a))$ điểm với $\sigma(c) \ge 1/m$. Vậy tập các điểm gián đoạn đếm được, như N1 đã chứng minh trong @prop:monotone-discontinuities-countable, và tổng của mọi bước nhảy nhiều nhất là $f(b) - f(a)$.

::: definition def:bv-jump-function (Hàm bước nhảy)
Cho $f$ tăng trên $[a, b]$. **Hàm bước nhảy** của nó là
$$ J(x) = \sum_{a \le c < x} \sigma(c) + \big( f(x) - f(x^-) \big) \qquad (a \le x \le b) , $$ {#eq:bv-jump-function}
trong đó tổng chạy trên đếm được các điểm $c < x$ với $\sigma(c) > 0$.
:::

Tổng có các số hạng không âm, và theo bổ đề, các tổng riêng của nó nhiều nhất là $f(b) - f(a)$, nên nó hội tụ. Hàm $J$ gom các bước nhảy của $f$ ở bên trái $x$, cùng với phần bước nhảy tại $x$ mà $f$ đã thực hiện.

::: theorem thm:bv-jumps (Các bước nhảy và phần liên tục)
Cho $f$ tăng trên $[a, b]$, có hàm bước nhảy $J$. Khi đó $J$ tăng, và hàm $g = f - J$ tăng và liên tục. Vậy mỗi hàm tăng là tổng của hàm bước nhảy của nó và một hàm tăng liên tục.
:::

::: proof
Cho $a \le x < y \le b$. Theo @eq:bv-jump-function,
$$ J(y) - J(x) = \big( f(x^+) - f(x) \big) + \sum_{x < c < y} \sigma(c) + \big( f(y) - f(y^-) \big) . $$
Vậy $J(y) \ge J(x)$, và theo @lem:bv-jump-sum áp dụng cho các phần hữu hạn của tổng, $J(y) - J(x) \le f(y) - f(x)$. Điều này cho $g(y) \ge g(x)$. Cùng công thức đó cho cận trên
$$ 0 \le g(y) - g(x) \le f(y) - f(x) - \big( f(x^+) - f(x) \big) - \big( f(y) - f(y^-) \big) = f(y^-) - f(x^+) . $$
Khi $y$ giảm về $x$, vế phải dần tới $f(x^+) - f(x^+) = 0$, nên $g$ liên tục bên phải tại $x$. Khi $x$ tăng tới $y$, nó dần tới $f(y^-) - f(y^-) = 0$, nên $g$ liên tục bên trái tại $y$.
:::

Cùng với @thm:bv-jordan, điều tương tự đúng với mỗi $f \in BV[a, b]$: nó là hiệu của hai hàm bước nhảy cộng với một hàm liên tục có biến phân bị chặn.

::: example ex:bv-jumps (Các bước nhảy dồn tụ)
Đặt $f(x) = x/2 + \sum 2^{-n}$ trên $[0, 1]$, trong đó tổng chạy trên các $n \ge 2$ với $1/n \le x$. Nó nhảy một lượng $2^{-n}$ tại mỗi điểm $1/n$ và liên tục ở những nơi khác, kể cả tại $0$, vì các bước nhảy ở bên phải $0$ nhỏ dần. Tổng các bước nhảy là $\frac12$, nên $f(1) = 1$. Hàm bước nhảy của nó là tổng trên, và phần liên tục của nó là $g(x) = x/2$ (@fig:bv-jumps).
:::

::: figure fig:bv-jumps {fig=n3-bv-jumps width=0.8}
Hàm tăng $f$ của @ex:bv-jumps trên $[0, 1]$ với các bước nhảy cỡ $2^{-n}$ tại các điểm $\frac1n$, và phần liên tục $g(x) = x/2$ của nó (nét đứt). Chấm đặc đánh dấu giá trị tại một bước nhảy và chấm rỗng đánh dấu giới hạn bên trái. Các bước nhảy dồn về phía $0$, nơi $f$ liên tục.
:::

## Hàm Cantor

Tập Cantor của @def:cpt-cantor-set là giao của các tập $C_n$ của @eq:cpt-cantor-step. Ta tìm một hàm $c$ là hằng số trên mỗi khoảng bị bỏ đi trong cách dựng và tăng từ $0$ đến $1$. Trên một phần ba ở giữa, nó phải nhận giá trị $\frac12$, và trên mỗi một phần ba ở hai bên, nó phải lặp lại chính nó với nửa chiều cao. Đây là một phương trình điểm bất động. Trên tập
$$ F = \{ g \in C[0, 1] : g(0) = 0, \ g(1) = 1 \} $$
định nghĩa
$$ (Tg)(x) = \begin{cases} \frac12 g(3x) & 0 \le x \le \frac13 , \\ \frac12 & \frac13 \le x \le \frac23 , \\ \frac12 + \frac12 g(3x - 2) & \frac23 \le x \le 1 . \end{cases} $$ {#eq:bv-cantor-equation}
Tại $x = \frac13$ và $x = \frac23$, các trường hợp trùng nhau, vì $g(1) = 1$ và $g(0) = 0$. Vậy $Tg$ liên tục, và $T$ biến $F$ vào $F$.

::: proposition prop:bv-cantor-function (Hàm Cantor)
Có đúng một $c \in F$ với $Tc = c$. Nó có các tính chất sau.

1. Hàm $c$ tăng và liên tục, với $c(0) = 0$ và $c(1) = 1$.
2. Nó là hằng số trên mỗi khoảng của $[0, 1] \setminus C_n$, với mỗi $n$.
3. Với $x = \sum_{k \ge 1} a_k 3^{-k}$ có các chữ số $a_k \in \{0, 2\}$, $c(x) = \sum_{k \ge 1} (a_k / 2) \, 2^{-k}$. Vậy $c$ biến tập Cantor lên $[0, 1]$.
:::

::: proof
Với $g, h \in F$, mỗi trường hợp của @eq:bv-cantor-equation cho $|Tg(x) - Th(x)| \le \frac12 \lVert g - h \rVert_\infty$, nên $T$ là một ánh xạ co với hằng số $\frac12$. Tập $F$ đóng trong không gian đầy đủ $C[0, 1]$ (@cor:cmpl-continuous-functions), nên @thm:cmap-banach cho đúng một điểm bất động $c$. Các hàm tăng trong $F$ tạo thành một tập đóng, và $T$ biến tập này vào chính nó. Thật vậy, $Tg$ tăng từ $0$ đến $\frac12$ trên một phần ba đầu, giữ giá trị $\frac12$, và tăng từ $\frac12$ đến $1$ trên một phần ba cuối. Các phép lặp $T^k g_0$ của $g_0(x) = x$ nằm trong tập này và hội tụ tới $c$, nên $c$ tăng. Điều này chứng minh phần 1.

Với phần 2, $[0, 1] \setminus C_1 = (\frac13, \frac23)$, nơi $c = \frac12$. Theo @eq:cpt-cantor-step, mỗi khoảng của $[0, 1] \setminus C_{n+1}$ khác $(\frac13, \frac23)$ có dạng $\frac13 I$ hoặc $\frac23 + \frac13 I$, với một khoảng $I$ của $[0, 1] \setminus C_n$. Trên $\frac13 I$, ta có $c(x) = \frac12 c(3x)$ với $3x \in I$, là hằng số theo quy nạp, và điều tương tự đúng trên $\frac23 + \frac13 I$.

Với phần 3, cho $x = \sum a_k 3^{-k}$ có các chữ số trong $\{0, 2\}$, và cho $x_m = \sum_{k \ge 1} a_{m+k} 3^{-k}$ là số có các chữ số dịch đi $m$ vị trí. Nếu $a_1 = 0$, thì $x \le \frac13$ và $c(x) = \frac12 c(x_1)$. Nếu $a_1 = 2$, thì $x \ge \frac23$ và $c(x) = \frac12 + \frac12 c(x_1)$. Trong cả hai trường hợp, $c(x) = \frac{a_1}{2} \cdot \frac12 + \frac12 c(x_1)$, và $m$ bước cho
$$ c(x) = \sum_{k = 1}^{m} \frac{a_k}{2} \, 2^{-k} + 2^{-m} c(x_m) . $$
Vì $0 \le c(x_m) \le 1$, số hạng cuối dần tới $0$. Mỗi số trong $[0, 1]$ có một dạng nhị phân $\sum b_k 2^{-k}$, và các chữ số $a_k = 2 b_k$ cho một điểm của tập Cantor với $c(x) = \sum b_k 2^{-k}$.
:::

Hàm $c$ là **hàm Cantor** (@fig:bv-cantor-function). Nó tăng từ $0$ đến $1$, nên $V_0^1(c) = 1$, và nó không có bước nhảy nào, nên hàm bước nhảy của nó bằng $0$. Đạo hàm của nó bằng $0$ trên mỗi khoảng bị bỏ đi, và tổng độ dài các khoảng bị bỏ đi là $\sum_{n \ge 0} 2^n / 3^{n+1} = 1$. Vậy $c' = 0$ ngoài một tập không chứa khoảng nào và có độ dài $0$, thế nhưng $c$ không là hằng số. Công thức $c(x) = \int_0^x c'(t) \, dt$ của định lý cơ bản của giải tích không đúng với $c$. Chương 13 làm cho cụm từ “độ dài $0$” chính xác.

::: figure fig:bv-cantor-function {fig=n3-bv-cantor-function width=0.75}
Hàm Cantor $c$ trên $[0, 1]$, với giá trị $\frac12$ trên $[\frac13, \frac23]$, các giá trị $\frac14$ và $\frac34$ trên hai khoảng bị bỏ đi tiếp theo, và cứ thế tiếp tục. Tập Cantor $C_4$ ở bước thứ tư được vẽ dưới trục. Hàm chỉ tăng trên tập Cantor.
:::

::: check chk:bv-jumps
1. Tìm các bước nhảy và hàm bước nhảy của $f(x) = \lfloor x \rfloor + x$ trên $[0, 3]$.
2. Tính $c(\frac14)$ với hàm Cantor. Gợi ý: $\frac14 = \sum_{k \ge 1} 2 \cdot 3^{-2k}$.
3. Chứng minh rằng $c(1 - x) = 1 - c(x)$ với $x \in [0, 1]$.
:::
