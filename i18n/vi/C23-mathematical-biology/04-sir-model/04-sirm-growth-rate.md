---
title: Tốc độ tăng trưởng và $R_0$
source: content/C23-mathematical-biology/04-sir-model/04-sirm-growth-rate.md
source_hash: "14aadd5f"
translator: agent
reviewed_by: ""
---

Lúc đầu của một dịch bệnh, số ca tăng giống như $e^{rt}$, và có thể đọc tốc độ $r$ từ số ca đếm được trong các tuần đầu. Từ đây trở đi $r$ là tốc độ này, không phải tỉ phần đã hồi phục của các mục trước. Không thể đếm số $R_0$ trực tiếp như vậy. $r$ xác định $R_0$ như thế nào, và cần thêm điều gì nữa?

## Phương trình tuyến tính lúc ban đầu

Trong mô hình @eq:sirm-kermack, tốc độ mới mắc là $q = s \Lambda$, và $\Lambda = \Lambda_0 + A * q$. Lúc đầu $s$ gần $1$, nên $q$ gần $\Lambda$. Nếu ta đặt $s = 1$, lực lây nhiễm trở thành nghiệm $j$ của phương trình tuyến tính
$$ j(t) = \Lambda_0(t) + \int_0^t A(\tau) \, j(t - \tau) \, d\tau . $$ {#eq:sirm-linear}
Đây là phương trình đổi mới của Mục 3.6, với nhân $A$ ở vị trí của hàm sinh sản theo tuổi: một ca lây nhiễm đóng vai một lần sinh. Nhân có một dạng xác suất.

::: definition def:sirm-generation-interval (Khoảng thế hệ) {lean="none: một định nghĩa của mô hình, không có đối ứng trong Mathlib"}
Cho $A$ như trong @def:sirm-age-of-infection với $R_0 > 0$. Hàm $g = A / R_0$ là một mật độ xác suất trên $[0, \infty)$. Nó là mật độ của **khoảng thế hệ**, tức là thời gian từ lúc một người bị nhiễm đến lúc một người do người đó lây nhiễm bị nhiễm. Trung bình $T_g = \int_0^\infty \tau g(\tau) \, d\tau$ của nó là thời gian thế hệ trung bình.
:::

Trong mô hình SIR, $A(\tau) = \beta e^{-\gamma \tau}$, nên $g(\tau) = \gamma e^{-\gamma \tau}$ và $T_g = 1/\gamma$. Phương trình $R_0 \int_0^\infty e^{-r\tau} g(\tau) \, d\tau = 1$ là phương trình Euler-Lotka @eq:popm-lotka cho nhân $A$.

::: theorem thm:sirm-growth-rate (Tốc độ tăng trưởng lúc đầu) {lean="none: chứng minh dùng định lý đổi mới then chốt của P4, định lý này chưa có chứng minh Lean trong bộ sách này"}
Cho $A$ như trong @def:sirm-age-of-infection với $R_0 > 1$, và cho $\Lambda_0 \ge 0$ liên tục, bị chặn, và không đồng nhất bằng $0$. Khi đó:

1. Phương trình $R_0 \int_0^\infty e^{-r\tau} g(\tau) \, d\tau = 1$ có đúng một nghiệm thực $r$, và $r > 0$.
2. Phương trình tuyến tính @eq:sirm-linear có đúng một nghiệm $j$ đo được và bị chặn địa phương, và
$$ e^{-rt} j(t) \to \frac{1}{\kappa} \int_0^\infty e^{-rt} \Lambda_0(t) \, dt > 0 , \qquad \kappa = \int_0^\infty \tau e^{-r\tau} A(\tau) \, d\tau < \infty . $$
:::

::: proof
Đặt $\psi(x) = \int_0^\infty e^{-x\tau} A(\tau) \, d\tau$. Vì $A$ khả tích, $\psi(x) \le R_0 < \infty$ với $x \ge 0$, nên $0$ nằm trong tập mà trên đó $\psi$ hữu hạn. Ngoài ra $\psi(0) = R_0 > 1$, và $A$ không phải là hàm bằng $0$ hầu khắp nơi. Theo phần 2 và phần 3 của @lem:popm-lotka-root, $\psi(r) = 1$ có đúng một nghiệm $r$, và $r > 0$. Vì $0 < r$ nằm trong tập đó, phần 2 cũng cho $\kappa < \infty$. Điều này chứng minh phần 1.

Hàm $z(t) = e^{-rt} \Lambda_0(t)$ liên tục, và $\lvert z(t) \rvert \le \lVert \Lambda_0 \rVert_\infty e^{-rt}$. Cận này không tăng và khả tích, nên $z$ khả tích Riemann trực tiếp theo @lem:popm-dri-bound. Bây giờ @thm:popm-renewal với $k = A$ và $G = \Lambda_0$ cho nghiệm duy nhất và giới hạn. Hàm $\Lambda_0 \ge 0$ liên tục và dương tại một điểm nào đó, nên nó dương trên một khoảng, và giới hạn dương.
:::

Định lý nói về phương trình tuyến tính @eq:sirm-linear. Nó nói rằng nghiệm của bài toán tuyến tính tăng giống như $e^{rt}$. Nó không khẳng định gì về mô hình @eq:sirm-kermack cho mọi thời gian: ở đó $s$ giảm, và sự tăng dừng lại.

## Hai phân phối, một tốc độ

Giả sử đo được một tốc độ tăng trưởng $r > 0$. Phần 1 của @thm:sirm-growth-rate có thể đọc theo chiều ngược lại: số $R_0$ mà một khoảng thế hệ $g$ và tốc độ $r$ cho là
$$ R_0 = \frac{1}{\int_0^\infty e^{-r\tau} g(\tau) \, d\tau} . $$ {#eq:sirm-wallinga}
Wallinga và Lipsitch đã rút ra công thức này và chỉ ra cách hình dạng của phân phối $g$ làm thay đổi nó [@wallingalipsitch2007]. Công thức cần toàn bộ phân phối $g$, không chỉ $r$.

::: corollary cor:sirm-growth-bounds (Các cận của $R_0$ từ tốc độ tăng trưởng) {lean="none: dạng ngặt của bất đẳng thức Jensen cho mật độ này không được phát biểu trong Mathlib"}
Cho $g$ là một mật độ xác suất trên $[0, \infty)$ với trung bình hữu hạn $T_g$, cho $r > 0$, và định nghĩa $R_0$ bằng @eq:sirm-wallinga. Khi đó
$$ 1 < R_0 < e^{r T_g} . $$
Cận trên là chặt: với phân phối đều trên $[T - h, T + h]$, với $0 < h \le T$, $R_0 = e^{rT} rh / \sinh(rh)$, và giá trị này dần tới $e^{rT}$ khi $h \to 0$.
:::

::: proof
Đặt $m = T_g$ và $\phi(\tau) = e^{-r\tau}$. Vì $\phi(\tau) < 1$ với $\tau > 0$ và $g$ là một mật độ, $\int \phi g < \int g = 1$, nên $R_0 > 1$. Hàm $\phi$ lồi ngặt, nên $\phi(\tau) \ge \phi(m) + \phi'(m)(\tau - m)$, với dấu bằng chỉ tại $\tau = m$. Lấy tích phân với $g$. Số hạng chứa $\phi'(m)$ cho $0$, vì $\int \tau g = m$. Hiệu của hai vế dương trừ tại một điểm, và một điểm đơn lẻ có độ đo $0$ đối với một mật độ. Vậy $\int \phi g > \phi(m) = e^{-rm}$, tức là $R_0 < e^{rm}$. Với phân phối đều, $\int \phi g = (e^{-r(T - h)} - e^{-r(T + h)}) / (2rh) = e^{-rT} \sinh(rh) / (rh)$.
:::

Cận dưới là giới hạn của các thế hệ ngắn. Cận trên là trường hợp của một thời gian thế hệ cố định, mà không mật độ nào có. Với các phân phối thông dụng, @eq:sirm-wallinga có một dạng đóng.

- Phân phối mũ với trung bình $T_g$: $\int e^{-r\tau} g = 1/(1 + r T_g)$, nên $R_0 = 1 + r T_g$.
- Phân phối gamma với trung bình $T_g$ và tham số hình dạng $k$, tức là mật độ $\tau^{k - 1} e^{-k\tau/T_g} (k/T_g)^k / \Gamma(k)$: khi đó $R_0 = (1 + r T_g / k)^k$.

::: example ex:sirm-two-laws (Một tốc độ, hai số)
Giả sử số ca tăng gấp đôi trong khoảng một tuần, với $r = 0.1$ mỗi ngày, và thời gian thế hệ trung bình là $T_g = 7$ ngày. Các số này là số giả định. Phân phối mũ cho $R_0 = 1 + 0.7 = 1.7$. Phân phối đều trên $[6, 8]$ ngày cho $R_0 = e^{0.7} \cdot 0.1 / \sinh(0.1) = 2.0104$, gần cận $e^{0.7} = 2.0138$. Các phân phối gamma nằm ở giữa: với các tham số hình dạng $k = 2, 4, 10, 100$, công thức cho $1.8225$, $1.9061$, $1.9672$ và $2.0088$. Theo @prop:sirm-final-equation, các quy mô cuối cùng ứng với $1.7$ và $2.0104$ là $0.6912$ và $0.7996$. @fig:sirm-generation cho thấy hai phân phối.
:::

::: figure fig:sirm-generation {fig=c23-sirm-generation panels=2 width=1.0}
Hai mật độ $g$ của khoảng thế hệ với trung bình 7 ngày. (a) Phân phối mũ. (b) Phân phối đều trên $[6, 8]$. Với cùng tốc độ tăng trưởng $r = 0.1$ mỗi ngày, chúng cho $R_0 = 1.7$ và $R_0 = 2.0104$. Đường cong nét đứt $R_0 e^{-r\tau} g(\tau)$ cũng là một mật độ, theo @eq:sirm-wallinga.
:::

::: pitfall pit:sirm-rate-not-number (Tốc độ không xác định số)
Hai dịch bệnh có cùng tốc độ $r$ và cùng thời gian thế hệ trung bình có thể có các số $R_0$ khác nhau, và do đó có các quy mô cuối cùng và các ngưỡng khác nhau. Trong @ex:sirm-two-laws, phân phối trải rộng hơn cho $R_0$ nhỏ hơn: do tính lồi của $e^{-r\tau}$, các thế hệ sớm thêm vào sự tăng trưởng nhiều hơn phần mà các thế hệ muộn lấy đi.
:::

::: check chk:sirm-growth-rate
1. Với mô hình SIR, chứng minh rằng @eq:sirm-wallinga cho $r = \beta - \gamma$. So sánh với phép tuyến tính hóa $i' = (\beta - \gamma) i$ tại $s = 1$.
2. Tìm $R_0$ cho phân phối gamma với tham số hình dạng $2$, $T_g = 7$ ngày và $r = 0.1$ mỗi ngày.
3. Vì sao chứng minh của @thm:sirm-growth-rate cần $R_0 > 1$, và @lem:popm-lotka-root nói gì khi $R_0 < 1$?
:::
