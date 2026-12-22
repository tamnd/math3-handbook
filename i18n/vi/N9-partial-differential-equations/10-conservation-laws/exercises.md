---
title: "Bài tập"
source: content/N9-partial-differential-equations/10-conservation-laws/exercises.md
source_hash: "92ad4609"
translator: agent
reviewed_by: ""
---

::: exercise exr:pcs-first-shock {level=1}
Giải phương trình Burgers với $g = 3$ khi $x < 0$ và $g = 1$ khi $x > 0$. Giá trị $u(1.9, 1)$ bằng bao nhiêu?
:::

::: exercise exr:pcs-first-fan {level=1}
Giải phương trình Burgers với $g = 0$ khi $x < 0$ và $g = 2$ khi $x > 0$. Tìm $u(1, t)$ với mọi $t > 0$.
:::

::: exercise exr:pcs-queue {level=1}
Trên một con đường có tốc độ tối đa $60$ km/h, có $30$ xe trên mỗi km. Một đèn chuyển sang đỏ. Trong hàng xe có $150$ xe trên mỗi km. Trong mô hình giao thông, cuối hàng xe dịch chuyển nhanh đến mức nào? Sau một phút, hàng xe dài bao nhiêu, và có bao nhiêu xe đứng trong đó?
:::

::: exercise exr:pcs-two-fluxes {level=1}
Cho $g = 0$ khi $x < 0$ và $g = 1$ khi $x > 0$. Tìm nghiệm entropy với $f(u) = \frac12 u^2$ và với $f(u) = u(1 - u)$. Nghiệm thứ hai có ý nghĩa gì đối với các xe?
:::

::: exercise exr:pcs-standing {level=2}
Cho $u = u_-$ khi $x < 0$ và $u = u_+$ khi $x > 0$ tại mọi thời điểm. Hãy chứng minh trực tiếp từ @eq:pcs-integral, không dùng @thm:pcs-rankine-hugoniot, rằng $u$ là một nghiệm tích phân khi và chỉ khi $f(u_-) = f(u_+)$.
:::

::: exercise exr:pcs-other-law {level=2}
Tìm tốc độ của một bước nhảy cho luật $(\frac12 u^2)_t + (\frac13 u^3)_x = 0$ của @pit:pcs-multiply. So sánh với phương trình Burgers cho bước nhảy từ $1$ xuống $0$.
:::

::: exercise exr:pcs-green-light {level=2}
Tại $t = 0$, một đèn tại $x = 0$ chuyển sang xanh. Con đường kín xe khi $x < 0$ và trống khi $x > 0$. Tìm mật độ trong mô hình giao thông, và quỹ đạo của chiếc xe đứng tại $x = -d$. Khi nào nó đi qua đèn?
:::

::: exercise exr:pcs-join {level=2}
Cho $u_1 > u_2 > u_3$. Giải phương trình Burgers với $g = u_1$ khi $x < 0$, $g = u_2$ khi $0 < x < d$ và $g = u_3$ khi $x > d$. Các sóng xung kích nhập lại khi nào và ở đâu? Thời điểm đó phụ thuộc vào $u_2$ như thế nào?
:::

::: exercise exr:pcs-four-pieces {level=2}
Cho $a > 0$. Với $t > 0$, cho $u = -a$ khi $-\frac{at}{2} < x < 0$, $u = a$ khi $0 < x < \frac{at}{2}$ và $u = 0$ ở những nơi khác. Chứng minh rằng $u$ là một nghiệm tích phân của phương trình Burgers với dữ kiện $g = 0$. Bước nhảy nào không được phép?
:::

::: exercise exr:pcs-energy {level=3}
Cho $u$ là một nghiệm entropy của phương trình Burgers.

1. Lấy tích phân @eq:pcs-entropy theo $k$, và chứng minh rằng $\iint (\frac12 u^2\psi_t + \frac13 u^3\psi_x) \, dx \, dt \ge 0$ với mỗi hàm thử $\psi \ge 0$ trên $t > 0$.
2. Chứng minh rằng một sóng xung kích phá hủy một lượng $\frac{1}{12} |[u]|^3$ của $\int \frac12 u^2 \, dx$ trên mỗi đơn vị thời gian. Kiểm tra điều này cho @ex:pcs-box với $t > 2$.
:::

::: exercise exr:pcs-decay-proof {level=3}
Chứng minh @prop:pcs-decay.
:::

::: exercise exr:pcs-cole-hopf-proof {level=3}
Chứng minh @prop:pcs-cole-hopf. Đối với chặn và dữ kiện, trước hết hãy chứng minh rằng $u^\varepsilon(x, t)$ là một trung bình của các giá trị của $g$.
:::

::: exercise exr:pcs-cubic {level=3}
Cho $f(u) = u^3$. Tìm nghiệm entropy với $u_- = 1$ và $u_+ = -1$. Bắt đầu với một sóng xung kích từ $1$ tới một giá trị $w$ có tốc độ là $f'(w)$.
:::

::: exercise exr:pcs-l1-scheme {level=3}
Cho $f$ lồi ngặt, và cho $U_j^k$ và $V_j^k$ được tính bằng lược đồ Godunov từ dữ kiện với $|U_j^0|, |V_j^0| \le B$ và $\frac\tau h M \le 1$. Cho $\sum_j |U_j^0 - V_j^0| < \infty$. Chứng minh rằng $\sum_j |U_j^k - V_j^k|$ không tăng theo $k$. So sánh $U_j^k$ và $V_j^k$ với một bước xuất phát từ $\max(U_j^k, V_j^k)$.
:::

::: exercise exr:pcs-lax1957 {level=4 source=lax1957}
Lax đã tìm ra hình dạng của một nghiệm sau một thời gian dài. Cho $u$ là nghiệm entropy của phương trình Burgers với một hàm bị chặn $g$ bằng $0$ bên ngoài $[-R, R]$. Đặt $P = -\min_y \int_{-\infty}^y g \, dx$ và $Q = \max_y \int_y^\infty g \, dx$. Đặt $N(x, t) = \frac xt$ khi $-\sqrt{2Pt} < x < \sqrt{2Qt}$ và $N = 0$ ở những nơi khác.

1. Chứng minh rằng $P$ và $Q$ không đổi nếu thay $g$ bằng $u(\cdot, t)$.
2. Chứng minh rằng $\int |u(x, t) - N(x, t)| \, dx \le \frac{C}{\sqrt t}$ với $t \ge 1$. Với $t$ lớn, ta có thể khôi phục được bao nhiêu phần của $g$ từ $u(\cdot, t)$?
3. Lax phát biểu kết quả này cho một thông lượng lồi tổng quát như thế nào?
:::

::: exercise exr:pcs-oleinik1957 {level=4 source=oleinik1957}
Oleinik đã chứng minh tính duy nhất bằng một chặn một phía, trước định lý của Kruzkov. Cho $f \in C^2(\mathbb{R})$ với $f'' \ge \theta > 0$. Cho $u$ là một nghiệm tích phân nhận dữ kiện như trong @eq:pcs-data, và giả sử có một hằng số $E$ sao cho $u(x + z, t) - u(x, t) \le \frac{Ez}{t}$ với hầu hết $t$, mọi $z > 0$ và hầu hết $x$.

1. Chứng minh rằng $u$ là nghiệm entropy.
2. Tìm hiểu xem Oleinik chứng minh như thế nào rằng có nhiều nhất một hàm $u$ như vậy. Bà giải phương trình tuyến tính nào?
:::

::: exercise exr:pcs-order {level=2 compute=true}
Tính nghiệm của @ex:pcs-box tại $t = 1$ và $t = 4$ bằng lược đồ Godunov với $\frac\tau h = 0.8$ và $h = \frac{1}{20}, \frac{1}{40}, \dots, \frac{1}{320}$. Đo $h\sum_j |U_j - \bar u_j|$, trong đó $\bar u_j$ là trung bình chính xác trên ô. Sai số giảm nhanh đến mức nào?
:::

::: exercise exr:pcs-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng tốc độ sóng xung kích @eq:pcs-speed với $f(u) = \frac12 u^2$ là $\frac12 (u_- + u_+)$ nếu $u_- \ne u_+$.
:::

## Cùng trao đổi

- Hãy quan sát một hàng xe ở đèn giao thông. Mật độ nhảy ở đâu, và thay đổi chậm ở đâu? Bước nhảy có di chuyển cùng một chiếc xe không, hay chiếc xe đi xuyên qua nó?
- Phương trình không có độ nhớt đơn giản hơn, vậy mà nó cần một quy tắc từ phương trình có độ nhớt. Thông tin nào bị mất khi đặt $\varepsilon$ bằng $0$?
- Hai người bạn tính cùng một sóng xung kích bằng hai lược đồ. Cả hai kết quả đều sắc nét, nhưng các sóng xung kích nằm ở những vị trí khác nhau. Làm sao họ biết ai đúng mà không cần nghiệm chính xác?
- Dự án: quay phim các xe ở đèn xanh từ trên một cây cầu. Vẽ quỹ đạo của chúng trong mặt phẳng $(x, t)$, và so sánh với @exr:pcs-green-light.
