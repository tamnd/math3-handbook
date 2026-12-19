---
title: "Trung bình trên các hình cầu"
source: content/N6-measure/10-differentiation/01-ldiff-averages.md
source_hash: "4a192b46"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{R}^n$ với chuẩn Euclid $|x|$, cho $B(x, r) = \{ y : |y - x| < r \}$ là hình cầu mở bán kính $r > 0$ quanh $x$. Theo @prop:omeas-dilation, $m(B(x, r)) = r^n m(B(0, 1))$. Trên $\mathbb{R}$ hình cầu là khoảng $(x - r, x + r)$ có độ dài $2r$. Để lấy trung bình $f$ trên mọi hình cầu, $f$ phải khả tích trên các tập bị chặn, nhưng không cần khả tích trên toàn $\mathbb{R}^n$.

::: definition def:ldiff-locally-integrable (Hàm khả tích địa phương)
Một hàm đo được $f : \mathbb{R}^n \to \mathbb{R}$ là **khả tích địa phương** nếu $\int_K |f| \, dm < \infty$ với mọi tập compact $K \subseteq \mathbb{R}^n$. Các hàm này lập thành không gian $L^1_{\mathrm{loc}}(\mathbb{R}^n)$.
:::

Các hàm liên tục là khả tích địa phương, và mỗi $f \in L^p(\mathbb{R}^n)$ với $1 \le p \le \infty$ cũng vậy, theo bất đẳng thức Hölder trên $K$ (@thm:lsp-holder). Hàm $1 / |x|$ trên $\mathbb{R}$ thì không, vì tích phân của nó trên $[-1, 1]$ là vô hạn. Với $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, $x \in \mathbb{R}^n$ và $r > 0$, trung bình của $f$ trên $B(x, r)$ là
$$ A_r f(x) = \frac{1}{m(B(x, r))} \int_{B(x, r)} f \, dm . $$ {#eq:ldiff-average}
Trên $\mathbb{R}$ nó là trung bình trên cửa sổ $A_h f$ của Chương 1 với $h = r$, vì hai đầu mút của cửa sổ lập thành một tập có độ đo không. @fig:ldiff-averages cho thấy nó như chiều cao của một hình chữ nhật.

::: figure fig:ldiff-averages {fig=n6-ldiff-averages width=0.95}
Bên trái: hàm liên tục $f(x) = 1 + \frac12 \sin 3x + \frac{x}{4}$ (màu mực), và hình chữ nhật trên cửa sổ $(x_0 - r, x_0 + r)$ với $x_0 = 1$ và $r = 0.6$ có cùng diện tích với miền dưới $f$. Chiều cao của nó là $A_r f(x_0) \approx 1.288$. Bên phải: $A_r f(x_0)$ theo $r$ (màu nhấn). Nó dần tới $f(x_0) \approx 1.321$, và nằm giữa các đường cong nét đứt $f(x_0) \pm \omega(r)$, ở đó $\omega(r)$ là giá trị lớn nhất của $|f(y) - f(x_0)|$ trên cửa sổ.
:::

::: proposition prop:ldiff-continuous-averages (Trung bình của các hàm liên tục)
Cho $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$.

1. Với mỗi $r > 0$ hàm $x \mapsto A_r f(x)$ liên tục trên $\mathbb{R}^n$.
2. Nếu $f$ liên tục tại $x$, thì $A_r f(x) \to f(x)$ khi $r \to 0$.
3. Nếu $f$ liên tục đều, thì $A_r f \to f$ đều trên $\mathbb{R}^n$ khi $r \to 0$.
:::

::: proof
Vì $\int_{B(x, r)} f(x) \, dy = f(x) \, m(B(x, r))$,
$$ |A_r f(x) - f(x)| \le \frac{1}{m(B(x, r))} \int_{B(x, r)} |f(y) - f(x)| \, dy \le \sup_{|y - x| < r} |f(y) - f(x)| . $$ {#eq:ldiff-average-error}
Cận trên đúng dần tới $0$ khi $f$ liên tục tại $x$, và dần tới $0$ đều theo $x$ khi $f$ liên tục đều. Điều này chứng minh phần 2 và 3.

Với phần 1, cho $x_k \to x$. Mặt cầu $\{ y : |y - x| = r \}$ nằm trong $B(x, r + \delta) \setminus B(x, r - \delta)$ với mỗi $\delta > 0$ nhỏ, một tập có độ đo $((r + \delta)^n - (r - \delta)^n) \, m(B(0, 1))$. Vậy mặt cầu có độ đo không, và với $y$ không nằm trên nó thì $\mathbf{1}_{B(x_k, r)}(y) \to \mathbf{1}_{B(x, r)}(y)$. Khi $|x_k - x| < 1$, các hàm $f \mathbf{1}_{B(x_k, r)}$ bị chặn bởi $|f| \mathbf{1}_{B(x, r + 1)}$, là hàm khả tích. Định lý hội tụ bị trội (@thm:mct-dominated) cho $\int_{B(x_k, r)} f \to \int_{B(x, r)} f$, và $m(B(x_k, r)) = m(B(x, r))$.
:::

Với một hàm có bước nhảy, giới hạn có thể khác $f(x)$: với $f = \mathbf{1}_{[0, 1]}$, $A_r f(0) = \frac12$ khi $r \le 1$ (@fig:riem-milestone). Các trung bình cũng không nhận ra các tập có độ đo không. Với $f = \mathbf{1}_{\mathbb{Q}}$ mọi trung bình đều bằng $0$, nên giới hạn là $0 \ne f(x)$ tại mỗi $x$ hữu tỉ. Điều tốt nhất ta có thể hy vọng là một giới hạn bằng $f(x)$ tại hầu hết mọi $x$.

::: check chk:ldiff-averages
1. Tìm $A_r f(x)$ với $f(x) = x^2$ trên $\mathbb{R}$.
2. Trong $\mathbb{R}^2$, cho $f$ là hàm chỉ của nửa mặt phẳng $\{ (y_1, y_2) : y_1 \ge 0 \}$. Tìm $A_r f(0)$.
3. Hàm $|x|^{-1/2}$ có khả tích địa phương trên $\mathbb{R}$ không?
:::
