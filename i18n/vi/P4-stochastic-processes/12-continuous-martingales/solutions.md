---
title: "Lời giải"
source: content/P4-stochastic-processes/12-continuous-martingales/solutions.md
source_hash: "705ba76a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ctm-opening
1. Nó bằng $\frac{1 - e^{-2}}{1 - e^{-4}} = \frac{1}{1 + e^{-2}} = 0.8808$.
2. Đó là giới hạn $b \to \infty$. Với $\mu = -\frac12$ và $a = 1$, nó bằng $e^{2 \mu a} = e^{-1} = 0.368$.
3. Quá lớn: chương trình bỏ sót những lần thoát mà sau đó quỹ đạo quay lại ngay trong cùng một bước.
:::

::: answer chk:ctm-filtrations
1. Thời điểm $\tau + c$ là một thời điểm dừng, vì $\{\tau + c \le t\} = \{\tau \le t - c\}$. Nói chung $\max(\tau - c, 0)$ thì không: nó báo trước $\tau$.
2. Ta có $T_A = 0$ hầu chắc chắn, vì quỹ đạo nhận giá trị dương trong mỗi khoảng $(0, \varepsilon)$. Nhưng $B_{T_A} = 0 \notin A$.
3. Nói chung là không. Tại thời điểm lưới này, ta sẽ phải biết rằng $\tau$ đến trước thời điểm lưới tiếp theo.
:::

::: answer chk:ctm-regularity
1. Bước đầu tiên không đúng. Cận trên đúng trên các thời điểm nhị phân bằng $0$ hầu chắc chắn, còn trên $[0, 1]$ nó bằng $1$.
2. Biến cố $\Lambda$ phụ thuộc vào mọi thời điểm, và $N_t$ được định nghĩa theo hai trường hợp ứng với $\Lambda$. Vậy $\Lambda$ phải thuộc mỗi $\mathcal{F}_t$.
3. Có, cả hai. Một họ bị chặn đều thì khả tích đều, nên @prop:ctm-convergence áp dụng được.
:::

::: answer chk:ctm-optional
1. Với $\mu = 0$, martingale là hằng số $1$.
2. Không. Nếu có, @cor:ctm-unbounded sẽ cho $1 = \mathbb{E}[B_\tau] = 0$.
3. Với $w = e^{2 \mu a}$, nó bằng $\frac{w - 1}{w - 1/w} = \frac{w}{w + 1} = \frac{1}{1 + e^{-2 \mu a}}$.
:::

::: answer chk:ctm-strong-markov
1. Có, theo chứng minh của @prop:ctm-hitting-times. Vì $B_\tau = 0$, phân phối của $B_{\tau + 1}$ là $N(0, 1)$.
2. Trong giới hạn $n \to \infty$. Ở đó chỉ cần tính liên tục phải tại các thời điểm $\tau + t_i$.
3. Không. Hầu chắc chắn $\tau < 1$, vì quỹ đạo đi ngược từ thời điểm $1$ lập tức nhận giá trị dương. Sau $\tau$, quỹ đạo không vượt quá $B_\tau$ cho đến thời điểm $1$, nhưng một chuyển động Brown thì lập tức nhận giá trị dương.
:::

::: answer chk:ctm-reflection
1. Nó bằng $\mathbb{P}(B_1 \ge 2) = 0.0228$.
2. Không. Các quỹ đạo của $M$ tăng, còn các quỹ đạo của $\lvert B \rvert$ thì không.
3. Xác suất đầu là $\frac2\pi \arcsin \frac12 = \frac13$. Vì $\frac2\pi \arcsin \frac{\sqrt3}{2} = \frac23$, giá trị thứ hai cũng bằng $\frac13$.
:::

::: answer chk:ctm-dynkin
1. Hàm $h$ không thuộc $C^2$ tại $0$ với $d = 1$, và không xác định tại $0$ với $d \ge 2$. Khi $r > 0$, ta có thể sửa hàm này để nó triệt tiêu gần $0$.
2. Nó bằng $(1/2)^{3 - 2} = \frac12$.
3. Không: vế trái bằng $1$ và vế phải bằng $0$. Hàm này không có giá compact, và $\mathbb{E}[T_1] = \infty$.
:::

## Bài tập

::: solution exr:ctm-max-numbers
Theo @cor:ctm-maximum, hai xác suất đầu là $2(1 - \Phi(1)) = 0.3173$ và $2(1 - \Phi(\frac12)) = 0.6171$. Theo @eq:ctm-bridge, xác suất cuối là $e^{-2} = 0.1353$.
:::

::: solution exr:ctm-exit-numbers
Ở đây $\mu = 1$, $a = 2$ và $b = 1$. Vậy $q = \frac{e^2 - 1}{e^2 - e^{-4}} = 0.8668$ và $\mathbb{E}[\tau] = 3q - 1 = 1.6004$. Khi không có độ trôi, nó bằng $ab = 2$.
:::

::: solution exr:ctm-one-martingale
Dùng $e^{-2 \mu X_t}$ như trong @prop:ctm-wald. Phương trình $q e^{-2 \mu a} + (1 - q) e^{2 \mu b} = 1$ trở thành $0 = 0$ khi $\mu = 0$. Vì thế trước hết ta trừ $1$ rồi chia cho $2 \mu$. Khi đó $\mu \to 0$ cho $-qa + (1 - q) b = 0$, và đây là phương trình của martingale $B_t$. Khi $b \to \infty$, $q \to 1$ nếu $\mu > 0$, và $q \to e^{2 \mu a}$ nếu $\mu < 0$.
:::

::: solution exr:ctm-hitting
1. Các tập $F_n$ đóng và tăng tới $G$, nên các $T_{F_n}$ giảm và ít nhất bằng $T_G$. Nếu $t > T_G$, thì có một $s < t$ với $X_s \in G$. Khi đó $X_s \in F_n$ với $n$ lớn, nên $T_{F_n} < t$. Do đó $\{T_G < t\} = \bigcup_n \{T_{F_n} < t\} \in \mathcal{F}_t$.
2. Xét lớp các tập $A \subseteq \Omega$ sao cho hai quỹ đạo trùng nhau trên $[0, 1]$ thì cùng thuộc $A$ hoặc cùng nằm ngoài tập đó. Lớp này là một σ-đại số và chứa $\{X_u \in C\}$ với $u \le 1$, nên nó chứa $\mathcal{F}_1$. Hai quỹ đạo $w(s) = s$ và $w'(s) = 1 - \lvert s - 1 \rvert$ trùng nhau trên $[0, 1]$. Nhưng $T_{(1, \infty)}(w) = 1$ và $T_{(1, \infty)}(w') = \infty$. Vậy $\{T_{(1, \infty)} \le 1\} \notin \mathcal{F}_1$.
:::

::: solution exr:ctm-drift-passage
1. Gọi $\tau_b$ là thời điểm thoát khỏi $(-b, a)$. Khi $b \to \infty$, $\tau_b$ tăng tới $T$, vì quỹ đạo bị chặn trên các khoảng bị chặn. Với $q$ từ @eq:ctm-drift-exit, $\mu \, \mathbb{E}[\tau_b] = a - (a + b)(1 - q)$ và $1 - q = \frac{1 - e^{-2 \mu a}}{e^{2 \mu b} - e^{-2 \mu a}}$. Vậy $(a + b)(1 - q) \to 0$, và định lý hội tụ đơn điệu cho $\mathbb{E}[T] = a / \mu$.
2. Đặt $\theta = \sqrt{\mu^2 + 2 \lambda} - \mu \ge 0$. Khi đó $\theta \mu + \frac{\theta^2}{2} = \lambda$, nên $e^{\theta X_t - \lambda t} = e^{\theta B_t - \theta^2 t/2}$ là một martingale. Với $t \le T$, nó không vượt quá $e^{\theta a}$, và $T < \infty$ hầu chắc chắn. Theo @cor:ctm-unbounded, $1 = \mathbb{E}[e^{\theta a - \lambda T}]$.
3. Đặt $\psi(\lambda) = -a(\sqrt{\mu^2 + 2 \lambda} - \mu)$. Khi $\lambda \downarrow 0$, $\psi''(\lambda) = a (\mu^2 + 2 \lambda)^{-3/2}$ tiến tới phương sai, nhờ sự hội tụ đơn điệu của hai mômen đầu tiên. Vậy $\operatorname{Var}(T) = a/\mu^3$.
:::

::: solution exr:ctm-maximum-process
1. Biến $M_t$ có phân phối của $\lvert B_t \rvert$, nên $\mathbb{E}[M_t] = \sqrt{2t/\pi}$ và $\operatorname{Var}(M_t) = t (1 - \frac2\pi)$.
2. Đặt $\hat B_s = B_{t-s} - B_t$ với $s \le t$. Đây là một quá trình Gauss với trung bình $0$ và hiệp phương sai $\min(s, s')$, và các quỹ đạo của nó liên tục. Vậy nó là một chuyển động Brown trên $[0, t]$, và $M_t - B_t = \max_{s \le t} \hat B_s$ có phân phối của $\lvert B_t \rvert$.
3. Theo phần 2, $t = \mathbb{E}[(M_t - B_t)^2] = t - 2 \, \mathbb{E}[M_t B_t] + t$, nên $\mathbb{E}[M_t B_t] = \frac t2$ và $\mathbb{E}[M_t (M_t - B_t)] = \frac t2$. Tích của hai trung bình là $\frac{2t}{\pi} \ne \frac t2$. Hai biến này không độc lập.
:::

::: solution exr:ctm-cauchy
1. Theo @prop:ctm-first-passage, $T + T'$ có phân phối của $T_2$, tức là phân phối của $4 T_1$. Tương tự, trung bình của $n$ bản sao có phân phối của $\frac1n T_n$, tức là phân phối của $n T_1$. Nó tiến tới $\infty$ theo xác suất.
2. Thời điểm $T_a$ là một hàm của $X$, nên nó độc lập với $Y$. Theo định lý Fubini và với $u = \frac1t$, mật độ tại $y$ là
$$ \int_0^\infty \frac{e^{-y^2/(2t)}}{\sqrt{2 \pi t}} \cdot \frac{a \, e^{-a^2/(2t)}}{\sqrt{2 \pi t^3}} \, dt = \frac{a}{2 \pi} \int_0^\infty e^{-(a^2 + y^2) u/2} \, du = \frac{a}{\pi (a^2 + y^2)} . $$
:::

::: solution exr:ctm-next-zero
1. Quá trình $t^{-1/2} B_{tu}$, $u \ge 0$, là một chuyển động Brown. Quỹ đạo $B$ không triệt tiêu trong $[s, t]$ khi và chỉ khi không điểm cuối cùng của quá trình này trước $1$ nhỏ hơn $\frac st$. Dùng @prop:ctm-arcsine-last-zero.
2. Với $t > 1$, $\{d_1 > t\}$ nói rằng quỹ đạo không triệt tiêu trong $[1, t]$. Vậy $\mathbb{P}(1/d_1 < s) = \frac2\pi \arcsin \sqrt s$ với $s = \frac1t$, và $1/d_1$ tuân theo luật arcsin. Vì $\arcsin x \ge x$, $\mathbb{E}[d_1] \ge \int_1^\infty \frac2\pi t^{-1/2} \, dt = \infty$. Nó là một thời điểm dừng, theo chứng minh của @prop:ctm-hitting-times trên $[1, t]$.
:::

::: solution exr:ctm-optional-ui
1. Theo @prop:ctm-convergence, $M_t = \mathbb{E}[M_\infty \mid \mathcal{F}_t]$. Theo @thm:ctm-optional-stopping, $M_{\tau \wedge n} = \mathbb{E}[M_n \mid \mathcal{F}_{(\tau \wedge n)+}]$, nên $\mathbb{E} \lvert M_{\tau \wedge n} \rvert \le \mathbb{E} \lvert M_\infty \rvert$, và $M_\tau$ khả tích theo bổ đề Fatou. Cho $A \in \mathcal{F}_{\tau+}$ và $A_n = A \cap \{\tau < n\}$. Biến cố này thuộc $\mathcal{F}_n$ và thuộc $\mathcal{F}_{(\tau \wedge n)+}$, nên
$$ \mathbb{E}[M_\tau ; A_n] = \mathbb{E}[M_{\tau \wedge n} ; A_n] = \mathbb{E}[M_n ; A_n] = \mathbb{E}[M_\infty ; A_n] . $$
Cho $n \to \infty$, rồi cộng $\mathbb{E}[M_\infty ; A \cap \{\tau = \infty\}]$ vào cả hai vế: $\mathbb{E}[M_\tau ; A] = \mathbb{E}[M_\infty ; A]$. Vậy $M_\tau = \mathbb{E}[M_\infty \mid \mathcal{F}_{\tau+}]$, và điều tương tự đúng với $\sigma$. Quy tắc tháp cho khẳng định.
2. Cho $s < t$ và $A \in \mathcal{F}_s$. Thời điểm $\tau$ bằng $s$ trên $A$ và bằng $t$ ở ngoài tập đó là một thời điểm dừng, và hằng số $t$ cũng vậy. Vậy $\mathbb{E}[X_s ; A] + \mathbb{E}[X_t ; A^c] = \mathbb{E}[X_0] = \mathbb{E}[X_t]$. Do đó $\mathbb{E}[X_s ; A] = \mathbb{E}[X_t ; A]$.
:::

::: solution exr:ctm-not-strong
1. Trên $\{X_s > 0\}$, ta có $X_t = X_s + t - s$. Trên $\{X_s = 0\} = \{\xi \ge s\}$, mọi $X_u$ với $u \le s$ đều bằng $0$, nên $\mathcal{F}_s$ chỉ cho biết biến cố này. Phân phối mũ không có trí nhớ, nên ở đó $X_t$ có phân phối của $\max(t - s - \xi, 0)$.
2. Ta có $\{\xi < t\} = \{X_t > 0\} \in \mathcal{F}_t$. Ta cũng có $X_\xi = 0$ và $X_{\xi + u} = u$ với mọi $u \ge 0$. Một khởi đầu mới từ $0$ thì sẽ phải chờ một khoảng thời gian có phân phối mũ.
3. Bước qua giới hạn. Với $\tau_n > \xi$, trạng thái $X_{\tau_n}$ dương, và tương lai là đường thẳng $X_{\tau_n} + u$. Khi $n \to \infty$, trạng thái tiến tới $0$, nhưng phân phối của tương lai không tiến tới phân phối khi xuất phát từ $0$. Trong chứng minh cho $B$, phân phối của $W^n$ không phụ thuộc vào trạng thái, nên khó khăn này không xuất hiện.
:::

::: solution exr:ctm-two-levels
1. Hiệu $T - T_a$ là thời điểm đầu tiên mà $W$ bằng $-(a + b)$. Nó độc lập với $T_a$ và có phân phối của $T_{a+b}$, nên $T$ có phân phối của $T_{2a+b}$ theo @prop:ctm-first-passage. Quỹ đạo phản xạ tại $T_a$ ở mức $2a + b$ lần đầu tiên tại $T$, và điều này cho cùng kết quả.
2. Gọi $E$ và $E'$ lần lượt là các biến cố $B$ đạt tới $a$ và đạt tới $-a$ không muộn hơn thời điểm $t$. Cả hai có xác suất $\mathbb{P}(M_t \ge a)$, và biến cố ở giữa là $E \cup E'$. Điều này cho cận trên. Trên $E \cap E'$, quỹ đạo đi từ mức này đến mức kia không muộn hơn thời điểm $t$. Áp dụng phần 1 với $b = a$ cho cả hai thứ tự, ta được $\mathbb{P}(E \cap E') \le 2 \, \mathbb{P}(M_t \ge 3a)$.
3. Hai cận là $4 (1 - \Phi(1)) = 0.6346$ và $4 (1 - \Phi(1)) - 4 (1 - \Phi(3)) = 0.6292$.
:::

::: solution exr:ctm-closest
1. Hầu chắc chắn $\lvert B_t \rvert \to \infty$, nên infimum được đạt tới. Với $0 < r < \lvert x \rvert$, nó không vượt quá $r$ khi và chỉ khi $S_r < \infty$, và biến cố này có xác suất $r / \lvert x \rvert$.
2. Đặt $\tau = S_r \wedge S_R$ và $q = \mathbb{P}_x(S_r < S_R)$. Áp dụng công thức Dynkin cho $\lvert y \rvert^2$, được làm triệt tiêu dần ở ngoài hình tròn bán kính $R$. Ta được $2 \, \mathbb{E}_x[\tau] = \mathbb{E}_x \lvert B_\tau \rvert^2 - \lvert x \rvert^2 \ge (1 - q) R^2 - \lvert x \rvert^2$. Vì $1 - q = \frac{\ln \lvert x \rvert - \ln r}{\ln R - \ln r}$, cận này tiến tới $\infty$ cùng với $R$, và $S_r \ge \tau$.
3. Dùng phần 2 của @prop:ctm-recurrence cho các tập mở $\{\lvert y \rvert < \frac1n\}$ và $\{\lvert y \rvert > n\}$.
:::

::: solution exr:ctm-hunt
1. Đây là một bài tập đọc tài liệu. Hãy so sánh với các thời điểm và σ-đại số $\mathcal{F}_{\tau+}$ của @thm:ctm-strong-markov.
2. Với $r$ cố định, quá trình $(X_{r+t} - X_r)_t$ có số gia độc lập với cùng phân phối như các số gia của $X$, nên nó có phân phối của $X$. Nó độc lập với $\mathcal{F}_r$. Thật vậy, do các số gia độc lập, nó độc lập với $X_{u_1}, \ldots, X_{u_k}$ với mọi $u_i \le r$, và các biến cố như vậy tạo thành một π-hệ. Vậy @eq:ctm-strong-grid đúng với $X$ thay cho $B$. Khi qua giới hạn, $\tau_n > \tau$ và $\tau_n \to \tau$, nên tính liên tục phải cho $X_{\tau_n + t} - X_{\tau_n} \to X_{\tau + t} - X_\tau$. Phần còn lại của chứng minh không thay đổi.
3. Ta có $\{J \le t\} = \{N_t \ge 1\}$, nên $J$ là một thời điểm dừng. Sau $J$, một quá trình Poisson mới bắt đầu, độc lập với $J$. Bước nhảy cuối cùng trước $1$, với giá trị $1$ nếu không có bước nhảy nào, không phải là một thời điểm dừng: không có bước nhảy nào sau nó cho đến thời điểm $1$.
:::

::: solution exr:ctm-kakutani
1. Gọi $\sigma$ là thời điểm thoát khỏi một hình tròn đóng trong $U$ có tâm $z$. Quỹ đạo sau $\sigma$ là một chuyển động Brown xuất phát từ $B_\sigma$, và nó rời $U$ tại cùng điểm với quỹ đạo ban đầu. Vậy $\omega(z) = \mathbb{E}_z[\omega(B_\sigma)]$ theo tính Markov mạnh và định lý Fubini. Theo @prop:bmc-rotation, $B_\sigma$ có phân phối đều trên đường tròn. Lấy trung bình theo các bán kính, ta thấy $\omega(z)$ là trung bình của $\omega$ trên hình tròn. Các hình tròn cùng bán kính có tâm $z$ và $z'$ khác nhau một tập có diện tích tiến tới $0$ khi $z' \to z$, và $0 \le \omega \le 1$. Vậy $\omega$ liên tục.
2. Nếu $\omega(z) = 0$, thì trung bình của hàm liên tục $\omega \ge 0$ trên một hình tròn quanh $z$ bằng $0$, nên $\omega = 0$ trên hình tròn này. Do đó $\{\omega = 0\}$ là tập mở. Do tính liên tục, nó đóng trong $U$. Vì $U$ liên thông, nó là tập rỗng hoặc là $U$.
3. Theo @prop:ctm-recurrence, $\omega(z) = \frac{\ln R - \ln \lvert z \rvert}{\ln R - \ln r}$. Khi $r \to 0$, nó tiến tới $0$: quỹ đạo không nhìn thấy một điểm đơn lẻ.
4. Đây là một bài tập đọc tài liệu. Ta giả thiết $U$ bị chặn để có $\mathbb{E}_z[\tau] < \infty$ theo @ex:ctm-ball.
:::

::: solution exr:ctm-compute
Với hạt giống $6$, các tỉ lệ trong mười lớp là

| lớp | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mô phỏng | 0.2061 | 0.0912 | 0.0738 | 0.0665 | 0.0635 | 0.0642 | 0.0666 | 0.0741 | 0.0914 | 0.2028 |
| chính xác | 0.2048 | 0.0903 | 0.0738 | 0.0669 | 0.0641 | 0.0641 | 0.0669 | 0.0738 | 0.0903 | 0.2048 |

Khi chỉ đếm các lần đổi dấu, lớp đầu tiên nhận $0.2511$ và lớp cuối cùng nhận $0.1636$. Một cặp không điểm giữa hai thời điểm lưới không tạo ra lần đổi dấu nào. Vậy lần đổi dấu cuối cùng đến quá sớm, và các lớp bên trái tăng thêm.
:::

::: solution exr:ctm-lean
Bổ đề `IsBrownianReal.neg` của Mathlib chính là phát biểu này. Chứng minh của nó dùng hai điều. Thứ nhất, các phân phối hữu hạn chiều là phân phối Gauss với cùng các hiệp phương sai. Thứ hai, $-B$ có quỹ đạo liên tục nếu $B$ cũng vậy.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) :
    IsBrownianReal (-B) P :=
  hB.neg
```
:::

::: solution exr:ctm-enlarge
Cho $s < s_n < t$ với $s_n \downarrow s$, và cho $A \in \mathcal{F}_{s+}$. Khi đó $A \in \mathcal{F}_{s_n}$, nên $\mathbb{E}[M_t ; A] = \mathbb{E}[M_{s_n} ; A]$. Các biến $M_{s_n} = \mathbb{E}[M_t \mid \mathcal{F}_{s_n}]$ khả tích đều (P3, @prop:mconv-cexp-ui) và tiến tới $M_s$, nên chúng hội tụ trong $L^1$. Do đó $\mathbb{E}[M_t ; A] = \mathbb{E}[M_s ; A]$, và $M_s$ là $\mathcal{F}_{s+}$-đo được. Một tập của $\bar{\mathcal{F}}_s$ sai khác một $A$ như vậy một tập có độ đo không, và tập này không làm thay đổi trung bình nào trong hai trung bình đó.
:::

::: solution exr:ctm-second-moment
1. Đặt $D = B_t - B_s$ với $s < t$. Biến này độc lập với $\mathcal{F}_s$, có $\mathbb{E}[D^2] = t - s$ và $\mathbb{E}[D^4] = 3 (t - s)^2$. Vậy trung bình có điều kiện của $B_t^4 - 6 t B_t^2 + 3 t^2$ là
$$ B_s^4 + 6 (t - s) B_s^2 + 3 (t - s)^2 - 6t (B_s^2 + t - s) + 3 t^2 = B_s^4 - 6 s B_s^2 + 3 s^2 . $$
2. Như trong @prop:ctm-wald, $\mathbb{P}(\tau > n)$ giảm ít nhất với tốc độ hình học, nên $\mathbb{E}[\tau^2] < \infty$. Martingale dừng tại $\tau$ có giá trị tuyệt đối không vượt quá $a^4 + 6 a^2 \tau + 3 \tau^2$. Theo định lý hội tụ bị trội, $a^4 - 6 a^2 \, \mathbb{E}[\tau] + 3 \, \mathbb{E}[\tau^2] = 0$. Cùng với $\mathbb{E}[\tau] = a^2$, điều này cho $\mathbb{E}[\tau^2] = \frac53 a^4$ và $\operatorname{Var}(\tau) = \frac23 a^4$.
:::
