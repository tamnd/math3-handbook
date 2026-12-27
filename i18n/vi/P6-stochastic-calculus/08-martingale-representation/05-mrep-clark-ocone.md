---
title: "Công thức Clark-Ocone"
source: content/P6-stochastic-calculus/08-martingale-representation/05-mrep-clark-ocone.md
source_hash: "f43e10ed"
translator: agent
reviewed_by: ""
---

@thm:mrep-ito không cho biết hàm dưới dấu tích phân là gì. Trong Mục 8.1, hàm dưới dấu tích phân của $B_1^3$ là $3 (B_s^2 + 1 - s)$, tức là trung bình có điều kiện tại thời điểm $s$ của $3 B_1^2$, đạo hàm của $B_1^3$ theo điểm cuối của quỹ đạo. Mục này biến điều đó thành một định lý, cho các phiếm hàm của hữu hạn giá trị của quỹ đạo.

::: definition def:mrep-malliavin (Đạo hàm Malliavin)
Một biến trụ là $F = f(B_{t_1}, \dots, B_{t_n})$ với các thời điểm $0 < t_1 < \dots < t_n \le T$ và $f \in C^1(\mathbb{R}^n)$ thỏa mãn $\lvert f(x) \rvert + \lvert \nabla f(x) \rvert \le C e^{C \lvert x \rvert}$ với một hằng số $C$. **Đạo hàm Malliavin** của nó là quá trình
$$ D_t F = \sum_{i=1}^n \partial_i f(B_{t_1}, \dots, B_{t_n}) \, \mathbf{1}_{[0, t_i]}(t) \qquad (0 \le t \le T) . $$ {#eq:mrep-malliavin}
:::

Đạo hàm này không phụ thuộc vào cách viết $F$. Nếu ta cũng có $F = g(B_{s_1}, \dots, B_{s_p})$, hãy viết cả hai thành hàm của các giá trị tại hợp $u_1 < \dots < u_q$ của hai tập thời điểm. Vectơ $(B_{u_1}, \dots, B_{u_q})$ là ảnh của các số gia chuẩn độc lập có phương sai dương qua một ánh xạ tuyến tính khả nghịch, nên nó có một mật độ dương trên $\mathbb{R}^q$. Hai hàm liên tục bằng nhau hầu chắc chắn tại vectơ này thì bằng nhau ở mọi nơi, nếu không chúng sẽ khác nhau trên một tập mở có xác suất dương. Vậy cả hai dạng là cùng một hàm $\hat f$ của $(B_{u_1}, \dots, B_{u_q})$, và mỗi dạng của @eq:mrep-malliavin là $\sum_l \partial_l \hat f \, \mathbf{1}_{[0, u_l]}(t)$. Các thời điểm phải dương vì $B_0 = 0$ không có mật độ.

Đạo hàm này là phản ứng của $F$ khi ta đẩy quỹ đạo một chút: thay $B_s$ bằng $B_s + \varepsilon \mathbf{1}_{\{s \ge t\}}$. Khi đó $B_{t_i}$ dịch đi $\varepsilon$ khi và chỉ khi $t \le t_i$, nên $F$ thay đổi một lượng $\varepsilon D_t F + o(\varepsilon)$. Với $F = B_1^3$, $D_t F = 3 B_1^2$ với mọi $t \le 1$, và quá trình này không thích nghi. Hàm dưới dấu tích phân phải thích nghi, và dự đoán thích nghi tốt nhất là trung bình có điều kiện.

::: theorem thm:mrep-clark-ocone (Công thức Clark-Ocone)
Cho $F$ là một biến trụ. Quá trình $\mathbb{E}[D_t F \mid \mathcal{F}_t]$ có một phiên bản thuộc $L^2(B^T)$, và
$$ F = \mathbb{E} F + \int_0^T \mathbb{E}[D_t F \mid \mathcal{F}_t] \, dB_t . $$ {#eq:mrep-clark-ocone}
:::

Đây là **công thức Clark-Ocone**. Cùng với @thm:mrep-ito, nó nói rằng hàm dưới dấu tích phân của @eq:mrep-ito là $H_t = \mathbb{E}[D_t F \mid \mathcal{F}_t]$.

::: proof
Điều kiện tăng trưởng cho $\mathbb{E} e^{p C \lvert Y \rvert} < \infty$ với mọi $p$ và mọi vectơ Gauss $Y$, nên $F$ và $D_t F$ thuộc mọi $L^p$, với một cận không phụ thuộc vào $t$.

Bước 1: $f \in C^2$, với $\lvert f \rvert + \lvert \nabla f \rvert + \lvert \nabla^2 f \rvert \le C e^{C \lvert x \rvert}$. Ta dùng quy nạp theo $n$, và đặt $t_0 = 0$.

Viết $x = (x', x_n)$ với $x' \in \mathbb{R}^{n-1}$, đặt $\sigma = \sqrt{t_n - t}$, và đặt
$$ v(t, x', x_n) = \int_{\mathbb{R}} f(x', x_n + \sigma y) \, \varphi(y) \, dy = \int_{\mathbb{R}} f(x', z) \, \frac{1}{\sigma} \varphi \Big( \frac{z - x_n}{\sigma} \Big) \, dz \qquad (t < t_n) . $$
Điều kiện tăng trưởng của $f$ làm cho các đạo hàm dưới dấu tích phân bị trội bởi $C' e^{C' \lvert x \rvert + C' \lvert y \rvert} \varphi(y)$ trên các tập compact của $(t, x)$, nên theo @thm:mct-parameter-derivative, $v$ thuộc lớp $C^{1, 2}$ trên $(-\infty, t_n) \times \mathbb{R}^n$. Dạng thứ hai chuyển các đạo hàm theo $t$ và $x_n$ sang hạch Gauss, vốn thỏa mãn phương trình truyền nhiệt ngược, nên $\partial_t v + \frac12 \partial_{x_n x_n} v = 0$. Dạng thứ nhất cho $\partial_i v(t, x) = \int \partial_i f(x', x_n + \sigma y) \varphi(y) \, dy$, và tương tự cho các đạo hàm bậc hai, nên $v$ cùng các đạo hàm bậc nhất và bậc hai theo $x$ của nó tăng không nhanh hơn $e^{C' \lvert x \rvert}$. Với $t \in [t_{n-1}, t_n)$, $B_{t_n} = B_t + (B_{t_n} - B_t)$ trong đó số gia độc lập với $\mathcal{F}_t$ và có phân phối $N(0, \sigma^2)$, nên
$$ \mathbb{E}[F \mid \mathcal{F}_t] = v(t, X_t) , \qquad \mathbb{E}[\partial_n f(B_{t_1}, \dots, B_{t_n}) \mid \mathcal{F}_t] = \partial_n v(t, X_t) , $$
trong đó $X_r = (B_{r \wedge t_1}, \dots, B_{r \wedge t_{n-1}}, B_r)$.

Trên $[t_{n-1}, t]$, $n - 1$ tọa độ đầu của $X$ là hằng số và tọa độ cuối là $B$. Công thức Itô có biến thời gian (@cor:itof-time, cho $X$ trên $[0, t]$ với $t < t_n$, nơi $v$ thuộc lớp $C^{1,2}$; các tích phân theo $dX^i$, $i < n$, bằng $0$ trên $[t_{n-1}, t]$) và phương trình truyền nhiệt để lại
$$ v(t, X_t) = v(t_{n-1}, X_{t_{n-1}}) + \int_{t_{n-1}}^t \partial_n v(r, X_r) \, dB_r \qquad (t_{n-1} \le t < t_n) . $$
Với $r \in (t_{n-1}, t_n)$, chỉ còn số hạng cuối của @eq:mrep-malliavin, nên $\partial_n v(r, X_r) = \mathbb{E}[D_r F \mid \mathcal{F}_r]$, đây là một quá trình liên tục và thích nghi, thỏa mãn $\mathbb{E} (\partial_n v(r, X_r))^2 \le \mathbb{E} (\partial_n f)^2$. Cho $t \uparrow t_n$. Các tích phân hội tụ trong $L^2$ theo phép đẳng cự. Vì $v(t, \cdot) \to f$ đều địa phương và $\lvert v(t, X_t) \rvert \le C' e^{C' \sup_{r \le T} \lvert B_r \rvert}$, một biến thuộc $L^2$ theo @prop:ctm-doob, vế trái hội tụ tới $F$ trong $L^2$ theo hội tụ bị trội. Vậy
$$ F = G + \int_{t_{n-1}}^{t_n} \mathbb{E}[D_r F \mid \mathcal{F}_r] \, dB_r , \qquad G = \mathbb{E}[F \mid \mathcal{F}_{t_{n-1}}] = g(B_{t_1}, \dots, B_{t_{n-1}}) , $$
với $g(x_1, \dots, x_{n-1}) = v(t_{n-1}, x_1, \dots, x_{n-1}, x_{n-1})$. Nếu $n = 1$ thì $G = v(0, 0) = \mathbb{E} F$, và @eq:mrep-clark-ocone đúng, vì $D_r F = 0$ với $r > t_1$.

Cho $n \ge 2$. Hàm $g$ thuộc lớp $C^2$ và thỏa mãn điều kiện tăng trưởng của Bước 1, nên $G$ là một biến trụ của $n - 1$ thời điểm, và quy tắc dây chuyền cho $\partial_i g = \partial_i v$ với $i < n - 1$ và $\partial_{n-1} g = \partial_{n-1} v + \partial_n v$, tại điểm $(t_{n-1}, x', x_{n-1})$. Với $r \le t_{n-1}$, các hàm chỉ thị $\mathbf{1}_{[0, t_{n-1}]}(r)$ và $\mathbf{1}_{[0, t_n]}(r)$ đều bằng $1$, nên
$$ D_r G = \sum_{i < n} \partial_i g \, \mathbf{1}_{[0, t_i]}(r) = \mathbb{E} \Big[ \sum_{i \le n} \partial_i f \, \mathbf{1}_{[0, t_i]}(r) \, \Big| \, \mathcal{F}_{t_{n-1}} \Big] = \mathbb{E}[D_r F \mid \mathcal{F}_{t_{n-1}}] . $$
Theo giả thiết quy nạp cho $n - 1$ thời điểm, $G = \mathbb{E} G + \int_0^{t_{n-1}} \mathbb{E}[D_r G \mid \mathcal{F}_r] \, dB_r$, và quy tắc tháp biến $\mathbb{E}[D_r G \mid \mathcal{F}_r]$ thành $\mathbb{E}[D_r F \mid \mathcal{F}_r]$. Cùng với $\mathbb{E} G = \mathbb{E} F$ và $D_r F = 0$ với $r > t_n$, đây là @eq:mrep-clark-ocone. Phiên bản được dựng trên mỗi $[t_{k-1}, t_k)$ liên tục và thích nghi ở đó, nên đo được lũy tiến, và trung bình bình phương của nó bị chặn, nên nó thuộc $L^2(B^T)$.

Bước 2: $f \in C^1$. Cho $\rho$ là một mật độ xác suất trơn trên hình cầu đơn vị của $\mathbb{R}^n$, $\rho_k(x) = k^n \rho(k x)$, và $f_k = f * \rho_k$. Mỗi $f_k$ trơn, các đạo hàm bậc $2$ của nó là $\nabla f * \nabla \rho_k$, và $f_k$ thỏa mãn điều kiện của Bước 1 với một hằng số phụ thuộc vào $k$. Các đạo hàm bậc nhất là $\nabla f_k = \nabla f * \rho_k$, nên $\lvert f_k \rvert + \lvert \nabla f_k \rvert \le C e^C e^{C \lvert x \rvert}$ với mọi $k$, và $f_k \to f$, $\nabla f_k \to \nabla f$ đều địa phương. Đặt $F_k = f_k(B_{t_1}, \dots, B_{t_n})$. Theo hội tụ bị trội, $F_k \to F$ trong $L^2$, và $\mathbb{E} (D_t F_k - D_t F)^2 \to 0$ đều theo $t$. Kỳ vọng có điều kiện không làm tăng chuẩn của $L^2$, nên các hàm dưới dấu tích phân của Bước 1 ứng với $F_k$ lập thành một dãy Cauchy trong $L^2(B^T)$. Giới hạn $K$ của dãy thỏa mãn $K_t = \mathbb{E}[D_t F \mid \mathcal{F}_t]$ hầu chắc chắn với hầu mọi $t$, và phép đẳng cự chuyển @eq:mrep-clark-ocone từ $F_k$ sang $F$.
:::

::: example ex:mrep-cube-clark-ocone (Trở lại với lập phương)
Với $F = B_1^3$, $D_t F = 3 B_1^2$, và như trong Mục 8.1, $\mathbb{E}[3 B_1^2 \mid \mathcal{F}_t] = 3 (B_t^2 + 1 - t)$. Vậy @eq:mrep-clark-ocone là @eq:mrep-cube, tìm được mà không phải đoán một martingale. Với $F = e^{B_1}$, nó cho hàm dưới dấu tích phân của @ex:mrep-exp. Trung bình có điều kiện cũng có thể được mô phỏng, vì khi biết $B_t = b$ thì $B_1 = b + \sqrt{1 - t} \, Z$ với $Z$ có phân phối chuẩn tắc. Với $20000$ mẫu từ hạt giống $82$:

| $(t, b)$ | mô phỏng | sai số chuẩn | $3 (b^2 + 1 - t)$ |
| --- | --- | --- | --- |
| $(0, 0)$ | $3.0240$ | $0.0304$ | $3$ |
| $(0.5, 0.3)$ | $1.7587$ | $0.0173$ | $1.77$ |
| $(0.9, -1.1)$ | $3.9213$ | $0.0150$ | $3.93$ |

Trên một quỹ đạo, đạo hàm là hằng số, còn trung bình có điều kiện của nó thay đổi theo quỹ đạo và đạt tới đạo hàm này tại $t = 1$ (@fig:mrep-malliavin).
:::

::: figure fig:mrep-malliavin {fig=p6-mrep-malliavin width=0.95 panels=2}
(a) Trên quỹ đạo của @ex:mrep-cube, $D_t F = 3.9314$ với $F = B_1^3$, nét đứt, và hàm dưới dấu tích phân $3 (B_t^2 + 1 - t)$, với các chấm là các trung bình có điều kiện mô phỏng tại $t = 0.1, \dots, 0.9$. (b) Martingale $B_t^3 + 3 (1 - t) B_t$ và các tổng trái của hàm dưới dấu tích phân, nét đứt.
:::

::: algorithm alg:mrep-conditional (Trung bình có điều kiện bằng mô phỏng)
Hàm `Conditional` ước lượng $\mathbb{E}[g(B_1) \mid B_t = b]$ bằng trung bình của $g(b + \sqrt{1 - t} \, Z)$ trên $n$ giá trị chuẩn tắc $Z$, kèm sai số chuẩn. Với $g = f'$, đó là hàm dưới dấu tích phân của $F = f(B_1)$.

```go file=examples/P6/representation/representation.go region=conditional
for k := 0; k < n; k += 2 {
    z, y := src.Normals()
    for _, x := range [2]float64{z, y} {
        v := g(b + r*x)
        s1 += v
        s2 += v * v
    }
}
```
:::

Các biến trụ trù mật trong $L^2(\mathcal{F}_T)$, vì các hàm mũ nằm trong số đó (Bước 3 trong chứng minh của @thm:mrep-ito), nhưng $D$ không liên tục trong $L^2$. Nó đóng hóa được đối với chuẩn $(\mathbb{E} F^2 + \mathbb{E} \int_0^T (D_t F)^2 \, dt)^{1/2}$, và @eq:mrep-clark-ocone đúng trên bao đóng $\mathbb{D}^{1,2}$ của tập các biến trụ. Trên các hỗn loạn Wiener, $D_t I_n(f) = n I_{n-1}(f(\cdot, t))$ với $f$ đối xứng, và $\sum_n I_n(f_n)$ thuộc $\mathbb{D}^{1,2}$ khi và chỉ khi $\sum_n n \cdot n! \lVert f_n \rVert^2 < \infty$ [@nualart2006, Sections 1.2 and 1.3; @ocone1984]. Ta phát biểu các sự kiện này mà không chứng minh.

Không có hàm chỉ thị nào của một biến cố có xác suất nằm hẳn giữa $0$ và $1$ thuộc $\mathbb{D}^{1,2}$ [@nualart2006, Section 1.2]. Với $F = \mathbf{1}_{\{B_1 > 0\}}$, về hình thức $D_t F = \delta_0(B_1)$, và $\mathbb{E}[\delta_0(B_1) \mid \mathcal{F}_t]$ là mật độ của $N(B_t, 1 - t)$ tại $0$, tức là hàm dưới dấu tích phân của @eq:mrep-digital. Vậy công thức vẫn dùng được như một cách tính ở những chỗ đạo hàm không phải là một hàm.

::: check chk:mrep-clark-ocone
1. Tìm $D_t F$ và hàm dưới dấu tích phân của @eq:mrep-clark-ocone với $F = \sin(B_{1/2}) + B_1^2$.
2. Đạo hàm $D_t B_1^3 = 3 B_1^2$ không thích nghi. Điều gì sai nếu ta viết $\int_0^1 3 B_1^2 \, dB_t$ thay cho tích phân trong @eq:mrep-clark-ocone?
:::
