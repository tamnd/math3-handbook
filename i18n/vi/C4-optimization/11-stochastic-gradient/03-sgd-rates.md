---
title: "Tốc độ hội tụ"
source: content/C4-optimization/11-stochastic-gradient/03-sgd-rates.md
source_hash: "eed792fd"
translator: agent
reviewed_by: ""
---

Ví dụ trung bình có các công thức chính xác. Với một tổng hữu hạn lồi tổng quát, ta chứng minh các cận, bằng cùng công cụ như cho phương pháp dưới gradient của Chương 10: một bước làm thay đổi bình phương khoảng cách tới $x^*$ một lượng được kiểm soát.

## Một bước

Ta giả sử một cận cho trung bình bình phương của các gradient ngẫu nhiên dọc theo lần chạy,
$$ \mathbb{E} \lVert \nabla f_{i_k}(x_k) \rVert^2 \le G^2 \quad \text{for all } k . $$ {#eq:sgd-bounded}
Theo @eq:sgd-variance-shortcut, vế trái là $\mathbb{E} \lVert \nabla f(x_k) \rVert^2 + \mathbb{E}\, \sigma^2(x_k)$: cận này bao gồm cả gradient lẫn nhiễu. Một hàm $f$ lồi mạnh có $\lVert \nabla f(x) \rVert \ge \mu \lVert x - x^* \rVert$, nên @eq:sgd-bounded không thể đúng với mọi điểm của $\mathbb{R}^d$. Nó đúng khi các điểm lặp nằm trong một tập bị chặn, chẳng hạn khi mỗi điểm lặp được chiếu lên một quả cầu chứa $x^*$. Phép chiếu không làm tăng khoảng cách tới $x^*$ (@prop:cvxs-nonexpansive), nên các chứng minh dưới đây vẫn đúng khi có nó.

::: proposition prop:sgd-one-step (Một bước của SGD) {lean="none: khẳng định nói về các kỳ vọng trên các dãy chỉ số ngẫu nhiên, điều cần xác suất dài để thiết lập trong Lean"}
Cho $f$ là một tổng hữu hạn @eq:sgd-finite-sum với một điểm cực tiểu $x^*$, và chạy SGD @eq:sgd-step. Khi đó
$$ \mathbb{E} \lVert x_{k+1} - x^* \rVert^2 = \mathbb{E} \lVert x_k - x^* \rVert^2 - 2 \alpha_k \mathbb{E} \langle \nabla f(x_k), x_k - x^* \rangle + \alpha_k^2 \mathbb{E} \lVert \nabla f_{i_k}(x_k) \rVert^2 . $$ {#eq:sgd-one-step-identity}
Nếu $f$ lồi và @eq:sgd-bounded đúng, thì
$$ \mathbb{E} \lVert x_{k+1} - x^* \rVert^2 \le \mathbb{E} \lVert x_k - x^* \rVert^2 - 2 \alpha_k \big( \mathbb{E} f(x_k) - f^* \big) + \alpha_k^2 G^2 . $$ {#eq:sgd-one-step}
Nếu $f$ lồi mạnh với môđun $\mu$ và @eq:sgd-bounded đúng, thì
$$ \mathbb{E} \lVert x_{k+1} - x^* \rVert^2 \le (1 - 2 \alpha_k \mu) \, \mathbb{E} \lVert x_k - x^* \rVert^2 + \alpha_k^2 G^2 . $$ {#eq:sgd-one-step-strong}
:::

::: proof
Khai triển $\lVert x_k - \alpha_k g_k - x^* \rVert^2$ với $g_k = \nabla f_{i_k}(x_k)$:
$$ \lVert x_{k+1} - x^* \rVert^2 = \lVert x_k - x^* \rVert^2 - 2 \alpha_k \langle g_k, x_k - x^* \rangle + \alpha_k^2 \lVert g_k \rVert^2 . $$
Lấy trung bình. Vectơ $x_k - x^*$ chỉ phụ thuộc vào $i_0, \dots, i_{k-1}$, nên @eq:sgd-last-index thay $g_k$ bằng $\nabla f(x_k)$ trong số hạng ở giữa. Điều này cho @eq:sgd-one-step-identity. Với $f$ lồi, điều kiện bậc nhất @eq:cvxf-first-order tại $x_k$ với điểm $x^*$ cho $\langle \nabla f(x_k), x_k - x^* \rangle \ge f(x_k) - f^*$, và điều này cho @eq:sgd-one-step. Với $f$ lồi mạnh, viết @eq:cvxf-strong-lower tại $x$ với điểm $x^*$ và tại $x^*$ với điểm $x$, rồi cộng lại. Vì $\nabla f(x^*) = 0$, ta được $\langle \nabla f(x), x - x^* \rangle \ge \mu \lVert x - x^* \rVert^2$, và @eq:sgd-one-step-strong suy ra.
:::

Bất đẳng thức @eq:sgd-one-step là @eq:prox-subgradient-one-step của phương pháp dưới gradient với các trung bình thay cho các số. Số hạng ở giữa kéo điểm lặp về phía $x^*$ tỉ lệ với $\alpha_k$, và số hạng cuối đẩy nó ra xa tỉ lệ với $\alpha_k^2$.

## Hàm lồi

::: theorem thm:sgd-convex-rate (Tốc độ của SGD cho hàm lồi) {lean="none: Mathlib không có tốc độ hội tụ cho hạ gradient ngẫu nhiên"}
Cho $f$ là một tổng hữu hạn lồi với một điểm cực tiểu $x^*$, cho $\lVert x_0 - x^* \rVert \le R$, và cho @eq:sgd-bounded đúng. Cố định một số bước $K$, chạy SGD với bước hằng $\alpha = R/(G \sqrt{K})$, và đặt $\bar x_K = \frac1K (x_0 + \dots + x_{K-1})$. Khi đó
$$ \mathbb{E} f(\bar x_K) - f^* \le \frac{RG}{\sqrt{K}} . $$ {#eq:sgd-convex-rate}
:::

Kế hoạch chứng minh gồm hai bước, và @exr:sgd-convex-rate-proof yêu cầu các chi tiết.

1. Lấy tổng @eq:sgd-one-step theo $k = 0, \dots, K - 1$. Các khoảng cách triệt tiêu trong tổng, và với $\mathbb{E} \lVert x_K - x^* \rVert^2 \ge 0$ tổng này cho $\frac1K \sum_k (\mathbb{E} f(x_k) - f^*) \le R^2/(2 \alpha K) + \alpha G^2/2$. Bước $\alpha$ làm cho cả hai số hạng bằng $RG/(2\sqrt{K})$.
2. Theo bất đẳng thức Jensen @eq:cvxf-jensen, $f(\bar x_K) \le \frac1K \sum_k f(x_k)$ với mỗi lần chạy. Lấy trung bình trên các lần chạy.

Cận này là cận của @thm:prox-subgradient-rate. Phương pháp trả về trung bình của các điểm lặp chứ không phải điểm lặp tốt nhất, vì các giá trị $f(x_k)$ tốn kém để tính ngang với gradient của $f$. Nemirovski và Yudin đã chỉ ra rằng không phương pháp nào chỉ thấy các gradient ngẫu nhiên có thể vượt qua bậc $RG/\sqrt{K}$ trên lớp bài toán này [@nemirovski1983].

Khác biệt so với Chương 10 nằm ở chi phí. Để đạt khoảng cách giá trị $\varepsilon$, SGD cần $(RG/\varepsilon)^2$ gradient của các số hạng, một con số không phụ thuộc vào $n$. Phương pháp hạ gradient trên một hàm $f$ L-trơn cần $LR^2/(2\varepsilon)$ bước (@thm:gdes-convex-rate), mỗi bước tốn $n$ gradient của các số hạng. Khi $n$ lớn và $\varepsilon$ vừa phải, SGD rẻ hơn. Đây là trường hợp trong học máy: rủi ro thực nghiệm là một ước lượng của mất mát trung bình trên toàn bộ dữ liệu, với sai số cỡ $1/\sqrt{n}$, và một $\varepsilon$ nhỏ hơn mang lại rất ít lợi ích [@bottou2018].

## Hàm lồi mạnh

Với một hàm $f$ lồi mạnh, các bước có thể giảm như $1/k$, như trong ví dụ trung bình.

::: theorem thm:sgd-strong-rate (Tốc độ của SGD cho hàm lồi mạnh) {lean="none: Mathlib không có tốc độ hội tụ cho hạ gradient ngẫu nhiên"}
Cho $f$ là một tổng hữu hạn lồi mạnh với môđun $\mu$, với điểm cực tiểu $x^*$, và cho @eq:sgd-bounded đúng. Chạy SGD với các bước $\alpha_k = 1/\big(\mu (k + k_0)\big)$ với một số $k_0 \ge 1$. Khi đó với mỗi $k \ge 1$
$$ \mathbb{E} \lVert x_k - x^* \rVert^2 \le \frac{C}{k + k_0 - 1} , \qquad C = \max\Big( (k_0 - 1) \lVert x_0 - x^* \rVert^2 , \frac{G^2}{\mu^2} \Big) . $$ {#eq:sgd-strong-rate}
Với $k_0 = 1$, cận này là $G^2/(\mu^2 k)$. Nếu $f$ còn L-trơn, thì $\mathbb{E} f(x_k) - f^* \le \frac{L}{2} \mathbb{E} \lVert x_k - x^* \rVert^2$.
:::

Kế hoạch chứng minh (chi tiết trong @exr:sgd-strong-rate-proof):

1. Đặt $E_k = \mathbb{E} \lVert x_k - x^* \rVert^2$ và $t = k + k_0$. Khi đó @eq:sgd-one-step-strong trở thành $E_{k+1} \le (1 - 2/t) E_k + G^2/(\mu^2 t^2)$. Với $t < 2$, hệ số đầu tiên âm, và cận $E_{k+1} \le G^2/(\mu^2 t^2) \le C/t$ suy ra. Điều này bao gồm bước đầu tiên khi $k_0 < 2$.
2. Với $t \ge 2$, giả sử $E_k \le C/(t - 1)$, điều này đúng với $k = 0$ khi $k_0 > 1$. Khi đó $E_{k+1} \le C \big( \frac{t-2}{t(t-1)} + \frac{1}{t^2} \big)$, và $\frac{t-2}{t-1} + \frac1t \le 1$ cho $E_{k+1} \le C/t$. Cận cho khoảng cách giá trị suy ra từ @eq:cvxf-descent tại $x^*$, nơi $\nabla f(x^*) = 0$.

Tốc độ $1/k$ tốt hơn tốc độ $1/\sqrt{k}$ của trường hợp lồi, nhưng nó cần biết $\mu$. Một bước $\theta/(k + 1)$ với $\theta \mu < \frac12$ có thể cho một sai số chỉ giảm như $k^{-2\theta\mu}$. Các bước dài hơn kèm lấy trung bình, như trong @sec:sgd-minibatch, tránh được điều này [@nemirovski2009]. @exr:sgd-fragile-steps tính tốc độ chậm này trên ví dụ trung bình.

## Bước hằng

Một bước hằng không hội tụ, nhưng nó là lựa chọn thông dụng trong thực hành.

::: theorem thm:sgd-constant-step (SGD với bước hằng) {lean="none: Mathlib không có tốc độ hội tụ cho hạ gradient ngẫu nhiên"}
Cho $f$ là một tổng hữu hạn lồi mạnh với môđun $\mu$, với điểm cực tiểu $x^*$, và cho @eq:sgd-bounded đúng. Chạy SGD với một bước hằng $0 < \alpha \le 1/(2\mu)$. Khi đó với mỗi $k \ge 0$
$$ \mathbb{E} \lVert x_k - x^* \rVert^2 \le (1 - 2 \alpha \mu)^k \lVert x_0 - x^* \rVert^2 + \frac{\alpha G^2}{2 \mu} . $$ {#eq:sgd-constant-step}
:::

Kế hoạch chứng minh (chi tiết trong @exr:sgd-constant-step-proof):

1. Số $\alpha G^2/(2\mu)$ là điểm bất động của ánh xạ $E \mapsto (1 - 2\alpha\mu) E + \alpha^2 G^2$. Trừ nó ở cả hai vế của @eq:sgd-one-step-strong.
2. Hệ số $1 - 2\alpha\mu$ nằm trong $[0, 1)$, nên hiệu số co lại theo thừa số này ở mỗi bước. Quy nạp cho @eq:sgd-constant-step.

Đây là bức tranh của ví dụ trung bình: một giai đoạn tuyến tính, rồi một mức nền tỉ lệ với $\alpha$. @fig:sgd-rates cho thấy điều này trên bài toán bình phương tối thiểu của @fig:sgd-opening. Bước hằng nhỏ hơn đạt tới mức nền của nó muộn hơn khoảng mười lần, và các bước $1/\big(\mu (k + 480)\big)$, bắt đầu từ $0.1$, đi theo tốc độ $1/k$ của @thm:sgd-strong-rate.

::: figure fig:sgd-rates {fig=c4-sgd-rates width=1}
Khoảng cách giá trị trung bình $\mathbb{E} f(x_k) - f^*$ trên $100$ lần chạy SGD trên bài toán bình phương tối thiểu của @fig:sgd-opening, theo $k$ trên thang lôgarit. Bước hằng $0.1$ dừng gần $2.0 \cdot 10^{-3}$ và bước $0.01$ dừng gần $2.0 \cdot 10^{-4}$. Các bước $\alpha_k = 1/\big(\mu (k + 480)\big)$ cho các khoảng cách giá trị $3.8 \cdot 10^{-3}$, $1.34 \cdot 10^{-4}$ và $1.19 \cdot 10^{-5}$ tại $k = 10^3$, $10^4$ và $10^5$. Đường nét đứt có độ dốc $-1$ của tốc độ $1/k$.
:::

Để đạt $\mathbb{E} \lVert x_k - x^* \rVert^2 \le \varepsilon$ với một bước hằng, chọn $\alpha = \varepsilon \mu/G^2$, để mức nền là $\varepsilon/2$. Việc này mất khoảng $\frac{G^2}{2\mu^2 \varepsilon} \log \frac{2 \lVert x_0 - x^* \rVert^2}{\varepsilon}$ bước. Phương pháp hạ gradient cần khoảng $\frac{L}{\mu} \log \frac{1}{\varepsilon}$ bước, mỗi bước tốn $n$ gradient (@thm:gdes-strong-rate). Với $\varepsilon$ nhỏ, lôgarit của nó thắng thừa số $1/\varepsilon$ của SGD, như trong @fig:sgd-opening.

::: check chk:sgd-rates
Trong @thm:sgd-convex-rate, cho $R = 1$ và $G = 10$. Bao nhiêu bước cho cận $0.01$, và bước là bao nhiêu? Trong @thm:sgd-strong-rate với $k_0 = 1$, cho $\mu = 0.1$ và $G = 1$. Sau bao nhiêu bước thì $\mathbb{E} \lVert x_k - x^* \rVert^2 \le 0.01$? @thm:sgd-constant-step cho gì với bước $\alpha = 1/(2\mu)$?
:::
