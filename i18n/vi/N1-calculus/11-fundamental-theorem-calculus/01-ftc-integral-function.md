---
title: Tích phân như một hàm của cận trên
source: content/N1-calculus/11-fundamental-theorem-calculus/01-ftc-integral-function.md
source_hash: "19c2dfdb"
translator: agent
reviewed_by: ""
---

Ở Chương 10, các đầu mút của khoảng lấy tích phân là cố định. Ở đây cận trên thay đổi. Trong suốt chương, $f$ khả tích trên $[a, b]$. Khi đó, theo tính cộng tính (@thm:integral-properties), $f$ khả tích trên mỗi khoảng $[a, x]$ với $a < x \le b$, nên định nghĩa sau có nghĩa.

::: definition def:integral-function (Hàm tích phân)
Cho $f$ khả tích trên $[a, b]$. **Hàm tích phân** của $f$ với điểm gốc $a$ là hàm $F : [a, b] \to \mathbb{R}$ cho bởi
$$ F(x) = \int_a^x f(t) \, dt . $$ {#eq:ftc-integral-function}
Đặc biệt, $F(a) = 0$.
:::

::: lean def:integral-function
:::

Chữ $t$ trong @eq:ftc-integral-function là một biến câm, giống như chỉ số $k$ của một tổng $\sum_{k=1}^{n} a_k$. Giá trị $F(x)$ phụ thuộc vào $x$, nhưng không phụ thuộc vào tên của biến lấy tích phân. Một điểm gốc khác $c$ trong $[a, b]$ cho hàm $x \mapsto \int_c^x f$, bằng $F(x) - F(c)$ theo @eq:ri-additivity-any-order. Hàm này sai khác $F$ một hằng số.

::: example ex:ftc-integral-functions (Hai hàm tích phân)
1. Với $f(t) = t$ trên $[0, b]$, hàm tích phân là $F(x) = \int_0^x t \, dt = x^2/2$, theo @exr:ri-integral-x.
2. Cho $f(t) = -1$ khi $t < 0$ và $f(t) = 1$ khi $t \ge 0$, trên $[-1, 1]$. Với $x \le 0$, $F(x) = \int_{-1}^x (-1) \, dt = -(x + 1)$. Với $x > 0$, tính cộng tính cho $F(x) = F(0) + \int_0^x 1 \, dt = -1 + x$. Vậy $F(x) = |x| - 1$. Hàm $f$ có bước nhảy tại 0, nhưng $F$ liên tục tại đó, với một điểm góc.
:::

Ví dụ thứ hai cho thấy một sự kiện tổng quát. Lấy tích phân làm cho hàm trơn hơn: một bước nhảy của $f$ trở thành một điểm góc của $F$. Mệnh đề tiếp theo nói rằng $F$ luôn liên tục, và cho một cận cho độ thay đổi của $F$.

::: proposition prop:integral-function-continuous (Hàm tích phân liên tục)
Cho $f$ khả tích trên $[a, b]$, với $|f(t)| \le B$ với mọi $t \in [a, b]$, và cho $F$ là hàm tích phân của nó. Khi đó
$$ |F(y) - F(x)| \le B \, |y - x| \qquad\text{với mọi } x, y \in [a, b] . $$ {#eq:ftc-lipschitz}
Đặc biệt, $F$ liên tục đều trên $[a, b]$.
:::

::: proof
Cho $x < y$. Theo tính cộng tính, $F(y) - F(x) = \int_x^y f$. Trên $[x, y]$ ta có $-B \le f(t) \le B$, nên theo @eq:ri-integral-bounds
$$ -B(y - x) \le \int_x^y f \le B(y - x) , $$
đó chính là @eq:ftc-lipschitz. Khi $x > y$, đổi chỗ hai điểm; khi $x = y$, cả hai vế bằng 0. Cho $\varepsilon > 0$, lấy $\delta = \varepsilon/B$ nếu $B > 0$, và lấy $\delta > 0$ bất kỳ nếu $B = 0$. Khi đó $|y - x| < \delta$ kéo theo $|F(y) - F(x)| < \varepsilon$, nên $F$ liên tục đều.
:::

::: lean prop:integral-function-continuous
:::

Cận @eq:ftc-lipschitz có một hình ảnh. Miền giữa $x$ và $y$ nằm trong một hình chữ nhật có bề rộng $|y - x|$ và chiều cao $B$ ở phía trên và phía dưới trục, nên diện tích có dấu của nó có giá trị tuyệt đối không vượt quá $B |y - x|$.

::: pitfall pit:ftc-dummy-variable
Đừng viết $\int_a^x f(x) \, dx$. Khi đó chữ $x$ vừa chỉ cận trên, một số cố định, vừa chỉ biến chạy từ $a$ đến $x$. Trong @eq:ftc-integral-function, hai vai trò này có hai chữ khác nhau. Quy tắc này cũng đúng cho tổng: $\sum_{k=1}^{k} a_k$ không có nghĩa.
:::

::: check chk:ftc-integral-function
1. Tìm hàm tích phân của $f(t) = 2t + 1$ trên $[0, 3]$. Dùng tính tuyến tính và @exr:ri-integral-x.
2. Cho $f(t) = 1$ khi $t \le 1$ và $f(t) = 3$ khi $t > 1$, trên $[0, 2]$. Tìm hàm tích phân $F$ của nó, và số $B$ nhỏ nhất để @eq:ftc-lipschitz đúng.
3. Hàm Dirichlet $D$ bị chặn trên $[0, 1]$. Nó có hàm tích phân không?
:::
