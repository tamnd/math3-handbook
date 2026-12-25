---
title: Quá trình Ornstein-Uhlenbeck
source: content/P4-stochastic-processes/09-gaussian-processes/04-gpr-ou.md
source_hash: "cfa8d2c0"
translator: agent
reviewed_by: ""
---

Một hạt nhỏ trong chất lưu bị các phân tử va chạm từ mọi phía. Vận tốc của nó bị lực ma sát kéo về $0$ và bị các cú va chạm đẩy đi. Một mô hình đơn giản có kỳ vọng hằng bằng $0$, phương sai hằng, và một hiệp phương sai giảm theo hàm mũ.

::: definition def:gpr-ou (Quá trình Ornstein-Uhlenbeck)
Cho $\sigma > 0$ và $\lambda > 0$, và cho $T$ là $[0, \infty)$ hoặc $\mathbb{R}$. Một **quá trình Ornstein-Uhlenbeck** với phương sai $\sigma^2$ và tốc độ $\lambda$ là một quá trình Gauss quy tâm $(X_t)_{t \in T}$ với
$$ \operatorname{Cov}(X_s, X_t) = \sigma^2 e^{-\lambda |s - t|} . $$ {#eq:gpr-ou}
:::

::: lean def:gpr-ou
:::

Quá trình này là quá trình dừng theo @prop:gpr-stationary. Nhiều sách cũng cho quá trình xuất phát tại một điểm cố định $x_0$, và khi đó nó không dừng. Trong mục này, $\mathcal{F}_s = \sigma(X_u : u \in T, u \le s)$ là quá khứ của $X$ tại thời điểm $s$. Quá trình có tính chất Markov khi với mọi $s < t$ trong $T$, phân phối có điều kiện của $X_t$ khi biết $\mathcal{F}_s$ bằng phân phối có điều kiện khi biết $X_s$.

::: proposition prop:gpr-ou-time-change (Hai cách mô tả) {lean="none: thư viện này chỉ có hiệp phương sai, chưa có các quỹ đạo liên tục và phần 2"}
1. Cho $B$ là một chuyển động Brown, $\sigma > 0$ và $\lambda > 0$. Khi đó
$$ X_t = \sigma e^{-\lambda t} B(e^{2 \lambda t}) \qquad (t \in \mathbb{R}) $$
là một quá trình Ornstein-Uhlenbeck, và hầu chắc chắn các quỹ đạo của nó liên tục.
2. Cho $X$ là một quá trình Ornstein-Uhlenbeck trên $T$, cho $s \in T$ và $h > 0$. Khi đó
$$ X_{s+h} = e^{-\lambda h} X_s + W , \qquad W \sim \mathcal{N}\big( 0, \sigma^2 (1 - e^{-2 \lambda h}) \big) , $$ {#eq:gpr-ou-step}
trong đó $W$ độc lập với $\mathcal{F}_s$. Vậy phân phối có điều kiện của $X_{s+h}$ khi biết $\mathcal{F}_s$ chỉ phụ thuộc vào $X_s$, và $X$ có [[markov-property|tính chất Markov]].
:::

::: proof
1. Các giá trị của $X$ tại hữu hạn thời điểm là ảnh tuyến tính của một vectơ Gauss, nên $X$ là một quá trình Gauss quy tâm (@prop:lind-gaussian-linear). Với $s \le t$, hiệp phương sai của nó là $\sigma^2 e^{-\lambda(s + t)} \min(e^{2 \lambda s}, e^{2 \lambda t}) = \sigma^2 e^{-\lambda (t - s)}$. Các quỹ đạo liên tục ở những nơi các quỹ đạo của $B$ liên tục.

2. Đặt $W = X_{s+h} - e^{-\lambda h} X_s$. Với $u \le s$
$$ \operatorname{Cov}(W, X_u) = \sigma^2 \big( e^{-\lambda (s + h - u)} - e^{-\lambda h} e^{-\lambda (s - u)} \big) = 0 . $$
Với $u_1, \ldots, u_n \le s$, vectơ $(W, X_{u_1}, \ldots, X_{u_n})$ là vectơ Gauss, nên $W$ độc lập với $(X_{u_1}, \ldots, X_{u_n})$ (@prop:lind-uncorrelated-independent). Các biến cố được cho bởi hữu hạn biến $X_u$ với $u \le s$ tạo thành một π-hệ sinh ra $\mathcal{F}_s$. Theo @thm:indep-pi-system, $W$ độc lập với $\mathcal{F}_s$. Phương sai của nó là $\sigma^2 (1 - 2 e^{-2 \lambda h} + e^{-2 \lambda h})$.

Vì $X_s$ đo được theo $\mathcal{F}_s$ và $W$ độc lập với $\mathcal{F}_s$, phân phối có điều kiện của $X_{s+h}$ khi biết $\mathcal{F}_s$ là $\mathcal{N}(e^{-\lambda h} X_s, \sigma^2(1 - e^{-2 \lambda h}))$.
:::

Chứng minh của phần 2 dùng việc các biến không tương quan thì độc lập. Điều này đúng vì mọi biến đều là tọa độ của cùng một vectơ Gauss. Nó sai với các biến chuẩn không có phân phối Gauss đồng thời.

Hệ thức truy hồi @eq:gpr-ou-step cho một phép mô phỏng chính xác trên một lưới, không có sai số nào do độ dài $h$ của bước. Nó cũng mô tả quá trình xuất phát từ một điểm cố định. Nếu $X_0 = x_0$ và các biến $W$ như trước, thì $X_t \sim \mathcal{N}(e^{-\lambda t} x_0, \sigma^2 (1 - e^{-2 \lambda t}))$. Phân phối này tiến đến $\mathcal{N}(0, \sigma^2)$ (@fig:gpr-ou). Một điểm xuất phát có phân phối $\mathcal{N}(0, \sigma^2)$, độc lập với các biến $W$ về sau, cho quá trình dừng của @def:gpr-ou.

::: figure fig:gpr-ou {fig=p4-gpr-ou width=1.0}
Ba quỹ đạo mô phỏng của @eq:gpr-ou-step với $\sigma = \lambda = 1$, xuất phát tại $4$, $0$ và $-4$, lấy từ hạt giống numpy $4$. Các đường cong nét đứt là các kỳ vọng $\pm 4 e^{-t}$. Dải là khoảng $\pm 1.96$ của phân phối dừng.
:::

## Các quá trình Gauss dừng có tính chất Markov duy nhất

Các hàm mũ là những hàm liên tục duy nhất, ngoài hàm $0$, thỏa mãn $\rho(a + b) = \rho(a) \rho(b)$, và tính chất Markov buộc phương trình này phải đúng. Một quá trình $X$ liên tục theo xác suất khi $\mathbb{P}(|X_{t+h} - X_t| > \varepsilon) \to 0$ khi $h \to 0$, với mỗi $t$ và mỗi $\varepsilon > 0$.

::: proposition prop:gpr-doob (Các quá trình Gauss dừng có tính chất Markov) {lean="none: phương trình hàm cho hàm tương quan cần một lập luận về các nghiệm đo được, mà Lean chưa có"}
Cho $(X_t)_{t \ge 0}$ là một quá trình Gauss dừng, có tính chất Markov và liên tục theo xác suất. Khi đó có $\sigma \ge 0$ và $\lambda \ge 0$ với $\operatorname{Cov}(X_s, X_t) = \sigma^2 e^{-\lambda |s - t|}$ với mọi $s, t \ge 0$.
:::

::: proof
Kế hoạch: chứng tỏ hiệp phương sai liên tục, biến tính chất Markov thành một phương trình cho nó, rồi giải phương trình đó.

Ta trừ đi kỳ vọng hằng, việc này không thay đổi các giả thiết lẫn hiệp phương sai $r$. Nếu $r(0) = 0$, lấy $\sigma = 0$. Cho $r(0) > 0$ và $\rho = r / r(0)$.

*Tính liên tục.* Biến $X_h - X_0$ có phân phối chuẩn với kỳ vọng $0$ và phương sai $v_h = 2(r(0) - r(h))$. Với một biến chuẩn tắc $Z$, ta có $\mathbb{P}(|X_h - X_0| > \varepsilon) = \mathbb{P}(\sqrt{v_h} |Z| > \varepsilon)$, và đại lượng này chỉ tiến đến $0$ khi $v_h \to 0$. Vậy $r(h) \to r(0)$ khi $h \to 0$. Theo tính dừng và @lem:gpr-mean-square, $r$ liên tục trên $[0, \infty)$.

*Phương trình.* Cho $a, b > 0$. Tính chất Markov cho $\mathbb{E}[X_{a+b} \mid \mathcal{F}_a] = \mathbb{E}[X_{a+b} \mid X_a]$. Vế phải bằng $\rho(b) X_a$ theo @prop:cexp-gaussian, vì $\operatorname{Var} X_a = r(0) > 0$. Ta nhân với biến $X_0$, đo được theo $\mathcal{F}_a$, rồi lấy kỳ vọng. Điều này cho $r(a + b) = \rho(b) r(a)$, tức là
$$ \rho(a + b) = \rho(a) \rho(b) . $$

*Nghiệm.* Trước hết $\rho(a) = \rho(a/2)^2 \ge 0$. Nếu $\rho(a) = 0$ với một $a > 0$ nào đó thì $\rho(a / 2^n) = 0$ với mọi $n$, trái với $\rho(h) \to 1$. Vậy $\rho > 0$, và $q = -\ln \rho$ liên tục với $q(a + b) = q(a) + q(b)$. Do đó $q(a) = \lambda a$ với $\lambda = q(1)$, trước hết với $a$ hữu tỉ, rồi với mọi $a$. Vì $|\rho| \le 1$, ta có $\lambda \ge 0$. Lấy $\sigma^2 = r(0)$.
:::

Với $\sigma > 0$ và $\lambda > 0$, đây là quá trình Ornstein-Uhlenbeck. Với $\sigma > 0$ và $\lambda = 0$, ta có $\mathbb{E}[(X_t - X_0)^2] = 0$, nên $X_t = X_0$ hầu chắc chắn với mỗi $t$. Không thể bỏ giả thiết liên tục theo xác suất. Các biến độc lập của @pit:gpr-white-noise là dừng, Gauss và có tính chất Markov, nhưng hiệp phương sai của chúng không có dạng này.

Hiệp phương sai mũ bình phương với $\sigma^2 = 1$ là dừng, Gauss và liên tục theo xác suất, nhưng không có dạng hàm mũ. Vậy quá trình tương ứng không có tính chất Markov: giá trị tại $t$ không chứa hết những gì quá khứ cho biết về tương lai. Quá khứ của nó còn cho thấy cả độ dốc.

::: check chk:gpr-ou
1. Một quá trình Ornstein-Uhlenbeck với $\sigma = 1$ có $\operatorname{Cov}(X_0, X_1) = \frac12$. Hãy tìm $\lambda$, và phân phối của $X_2$ khi biết $X_1 = 1$ và $X_0 = 5$.
2. Hàm $r(h) = \frac12 (e^{-|h|} + e^{-2|h|})$ có phải là hiệp phương sai của một quá trình Gauss dừng có tính chất Markov không? Nó có phải là một hiệp phương sai không?
:::
