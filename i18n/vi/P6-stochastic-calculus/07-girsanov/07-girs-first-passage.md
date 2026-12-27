---
title: Lần đầu chạm mức khi có độ trôi
source: content/P6-stochastic-calculus/07-girsanov/07-girs-first-passage.md
source_hash: "3ea4ce33"
translator: agent
reviewed_by: ""
---

Cho $B$ là một chuyển động Brown xuất phát từ $0$, cho $\mu \in \mathbb{R}$ và $a > 0$, và đặt $T_a = \inf\{t : B_t + \mu t = a\}$ và $S_a = \inf\{t : B_t = a\}$. P4 đã tìm phân phối của $S_a$ bằng nguyên lý phản xạ (@prop:ctm-first-passage): nó có mật độ $a (2 \pi t^3)^{-1/2} e^{-a^2/(2t)}$ và biến đổi Laplace $\mathbb{E} \, e^{-\lambda S_a} = e^{-a \sqrt{2 \lambda}}$. Một phép đổi độ đo biến phân phối của $S_a$ thành phân phối của $T_a$, như trong Mục 7.1.

::: proposition prop:girs-inverse-gaussian (Thời điểm chạm mức của chuyển động Brown có độ trôi)
Với mọi $\mu \in \mathbb{R}$, $a > 0$ và $s \ge 0$,
$$ \mathbb{P}(T_a \le s) = \mathbb{E}\big[ \mathbf{1}\{S_a \le s\} \, e^{\mu a - \mu^2 S_a/2} \big] = \int_0^s \frac{a}{\sqrt{2 \pi t^3}} \exp\Big( -\frac{(a - \mu t)^2}{2t} \Big) \, dt . $$ {#eq:girs-inverse-gaussian}
:::

::: proof
Cố định $t \ge s$ và đặt $\mathbb{Q} = \mathcal{E}(\mu B)_t \cdot \mathbb{P}$, với $\mathcal{E}(\mu B)_t = e^{\mu B_t - \mu^2 t/2}$, một xác suất theo @prop:itof-exp-bm. Theo @cor:girs-brownian, $B_r - \mu r$ là một chuyển động Brown trên $[0, t]$ dưới $\mathbb{Q}$, nên phân phối của $(B_r)_{r \le t}$ dưới $\mathbb{Q}$ là phân phối của $(B_r + \mu r)_{r \le t}$ dưới $\mathbb{P}$. Biến cố $\{T_a \le s\}$ chỉ phụ thuộc vào quỹ đạo trên $[0, s]$, nên
$$ \mathbb{P}(T_a \le s) = \mathbb{Q}(S_a \le s) = \mathbb{E}\big[ \mathbf{1}\{S_a \le s\} \, \mathcal{E}(\mu B)_t \big] . $$
Biến cố $\{S_a \le s\}$ thuộc $\mathcal{F}_{S_a \wedge t}$, và định lý dừng tùy chọn (@thm:ctm-optional-stopping) tại thời điểm bị chặn $S_a \wedge t$ cho $\mathbb{E}[\mathcal{E}(\mu B)_t \mid \mathcal{F}_{S_a \wedge t}] = \mathcal{E}(\mu B)_{S_a \wedge t}$. Trên $\{S_a \le s\}$ giá trị này là $e^{\mu a - \mu^2 S_a/2}$, vì $B_{S_a} = a$. Đó là đẳng thức thứ nhất. Với đẳng thức thứ hai, hãy lấy tích phân theo mật độ của $S_a$ và gộp các số mũ:
$$ \mu a - \frac{\mu^2 t}{2} - \frac{a^2}{2t} = -\frac{a^2 - 2 \mu a t + \mu^2 t^2}{2t} = -\frac{(a - \mu t)^2}{2t} . $$
:::

Với $\mu \ge 0$, hàm dưới dấu tích phân của @eq:girs-inverse-gaussian là một mật độ xác suất trên $(0, \infty)$, theo mệnh đề tiếp theo. Với $\mu > 0$, đó là **phân phối Gauss nghịch đảo** với các tham số $a$ và $\mu$. Trung bình của nó là $a/\mu$ và phương sai của nó là $a/\mu^3$ (@exr:girs-ig-moments): đây là thời gian để đi hết quãng đường $a$ với vận tốc $\mu$, có độ phân tán tăng lên khi vận tốc giảm. @fig:girs-inverse-gaussian so sánh các mật độ ứng với ba độ trôi.

::: figure fig:girs-inverse-gaussian {fig=p6-girs-inverse-gaussian width=0.95}
Các mật độ của $T_1$ theo @eq:girs-inverse-gaussian trên $(0, 6]$ với các độ trôi $\mu = 0$ (nét chấm), $0.5$ (nét đứt) và $1$ (nét liền). Với $\mu = 0$, mật độ giảm như $t^{-3/2}$ và trung bình vô hạn; với $\mu = 0.5$ và $\mu = 1$, các trung bình là $2$ và $1$.
:::

::: proposition prop:girs-negative-drift (Mức có được đạt tới không?)
Với $a > 0$, $\mathbb{P}(T_a < \infty) = 1$ nếu $\mu \ge 0$, và $\mathbb{P}(T_a < \infty) = e^{-2 \lvert \mu \rvert a}$ nếu $\mu < 0$.
:::

::: proof
Cho $s \to \infty$ trong dạng thứ nhất của @eq:girs-inverse-gaussian. Theo định lý hội tụ đơn điệu, và vì $S_a < \infty$ hầu chắc chắn,
$$ \mathbb{P}(T_a < \infty) = e^{\mu a} \, \mathbb{E} \, e^{-\mu^2 S_a/2} = e^{\mu a} e^{-a \sqrt{\mu^2}} = e^{\mu a - \lvert \mu \rvert a} , $$
theo biến đổi Laplace của @prop:ctm-first-passage với $\lambda = \mu^2/2$. Giá trị này là $1$ với $\mu \ge 0$ và $e^{-2 \lvert \mu \rvert a}$ với $\mu < 0$.
:::

Với $\mu < 0$, đây là chứng minh thứ hai của @eq:ctm-sup-drift. P4 chứng minh công thức đó bằng định lý dừng tùy chọn cho martingale $e^{-2 \mu X_t}$, thông qua việc thoát khỏi một khoảng (@prop:ctm-wald). Ở đây độ trôi chỉ xuất hiện qua trọng số $e^{\mu a - \mu^2 S_a/2}$, bằng $e^{-1/2 - S_1/8}$ với các số của Mục 7.1. Cũng trọng số đó, bị chặn bởi $e^{\mu a}$, cho một bộ lấy mẫu.

::: example ex:girs-inverse-gaussian-sample (Lấy mẫu từ phân phối Gauss nghịch đảo)
Cho $\mu > 0$. Đề xuất $S_a = a^2/Z^2$ với $Z$ chuẩn tắc, và chấp nhận nó với xác suất $e^{-\mu^2 S_a/2}$, tức trọng số chia cho cận $e^{\mu a}$ của nó. Các giá trị được chấp nhận có mật độ bằng mật độ của $S_a$ nhân với $e^{\mu a - \mu^2 t/2}$, đã chuẩn hóa, và theo @eq:girs-inverse-gaussian đó là mật độ Gauss nghịch đảo. Một đề xuất được chấp nhận với xác suất $\mathbb{E} \, e^{-\mu^2 S_a/2} = e^{-\mu a}$, bằng $e^{-1/2} = 0.6065$ khi $a = 1$ và $\mu = 0.5$. Hàm `InverseGaussian` của `examples/P6/girsanov` rút $100000$ giá trị với các tham số này. Trung bình của chúng là $1.9989$ với sai số chuẩn $0.0090$, so với $a/\mu = 2$, và phương sai của chúng là $8.0399$, so với $a/\mu^3 = 8$.
:::

::: algorithm alg:girs-inverse-gaussian (Bộ lấy mẫu loại bỏ cho thời điểm chạm mức)
Hàm `InverseGaussian` rút $T_a$ với độ trôi $\mu > 0$ từ các thời điểm chạm mức khi không có độ trôi.

```go file=examples/P6/girsanov/girsanov.go region=ig
for {
    z, _ := s.Normals()
    tau := a * a / (z * z)
    if s.Uniform() < math.Exp(-mu*mu*tau/2) {
        return tau
    }
}
```
:::

::: check chk:girs-first-passage
1. Với $\mu = -\frac12$ và $a = 1$, tích phân của mật độ @eq:girs-inverse-gaussian trên $(0, \infty)$ bằng bao nhiêu?
2. Bộ lấy mẫu của @ex:girs-inverse-gaussian-sample được chạy với $\mu < 0$. Các giá trị mà nó trả về có phân phối gì?
:::
