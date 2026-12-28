---
title: "Nên đầu tư bao nhiêu vào cổ phiếu?"
source: content/P6-stochastic-calculus/10-stochastic-control/01-hjb-opening.md
source_hash: "469d2089"
translator: agent
reviewed_by: ""
---

Một nhà đầu tư có tài sản $x > 0$. Một trái phiếu trả lãi suất $r = 0.02$. Một cổ phiếu có giá $S$ với $dS = S (\mu \, dt + \sigma \, dB)$, một chuyển động Brown hình học có $\mu = 0.08$ và $\sigma = 0.2$ (@prop:ssde-gbm). Nhà đầu tư giữ tỉ lệ $\pi$ tài sản của mình trong cổ phiếu và phần còn lại trong trái phiếu, và giao dịch liên tục để giữ tỉ lệ này cố định. Khi đó tài sản của nhà đầu tư thỏa mãn
$$ dX_t = X_t \big( r + \pi (\mu - r) \big) \, dt + X_t \pi \sigma \, dB_t , $$ {#eq:hjb-wealth}
và đây lại là một chuyển động Brown hình học. Theo @prop:ssde-gbm, $X_T = x \exp\big( (r + \pi(\mu - r) - \pi^2 \sigma^2/2) T + \pi \sigma B_T \big)$.

Nhà đầu tư đánh giá một tài sản cuối $y$ bằng độ thỏa dụng $\Psi(y) = y^{1 - \gamma}/(1 - \gamma)$ với hệ số ngại rủi ro $\gamma = 2$, nên $\Psi(y) = -1/y$. Hệ số $\gamma$ càng lớn thì tài sản nhỏ càng bị phạt nặng. Biến $B_T$ có phân phối chuẩn với trung bình $0$ và phương sai $T$, nên việc đưa về bình phương đủ trong số mũ của mật độ, $c y - y^2/(2T) = c^2 T/2 - (y - cT)^2/(2T)$, cho $\mathbb{E} e^{c B_T} = e^{c^2 T/2}$ với mọi số thực $c$. Lấy $c = (1 - \gamma) \pi \sigma$, ta được
$$ \mathbb{E} \, \Psi(X_T) = \Psi(x) \exp\Big( (1 - \gamma) T \Big( r + \pi (\mu - r) - \frac{\gamma}{2} \pi^2 \sigma^2 \Big) \Big) . $$ {#eq:hjb-fixed-utility}
Với $\gamma \ne 1$, thừa số $(1 - \gamma) \Psi(x) = x^{1 - \gamma}$ dương, nên trung bình lớn nhất khi biểu thức trong ngoặc lớn nhất.

::: example ex:hjb-fraction (Tỉ lệ 0.75)
Biểu thức trong ngoặc $r + \pi(\mu - r) - \gamma \pi^2 \sigma^2/2 = 0.02 + 0.06 \pi - 0.04 \pi^2$ là một parabol lõm theo $\pi$. Nó đạt cực đại tại
$$ \pi^* = \frac{\mu - r}{\gamma \sigma^2} = \frac{0.06}{2 \cdot 0.04} = 0.75 , $$
với giá trị $0.0425$. Vậy tỉ lệ cố định tốt nhất là $0.75$, với mọi thời hạn $T$ và mọi điểm xuất phát $x$ (@fig:hjb-fraction). Với $\pi = 0$, biểu thức trong ngoặc bằng $0.02$, và với $\pi = 1.5$ nó lại bằng $0.02$: gấp đôi tỉ lệ tốt nhất cũng tệ như không giữ cổ phiếu nào. Hàm `MertonFraction` của `examples/P6/control` trả về $0.75$.
:::

Nhà đầu tư có thể làm nhiều hơn là cố định một tỉ lệ. Người đó có thể đổi $\pi$ theo thời gian và theo tài sản của mình, bằng một quy tắc bất kỳ chỉ dùng quá khứ. Một quy tắc như vậy có thể tốt hơn $0.75$ không? Mục 10.6 trả lời câu hỏi này bằng các công cụ của chương: không quy tắc nào tốt hơn, và hàm giá trị là $e^{\lambda (T - t)} \Psi(x)$ với một $\lambda$ tường minh.

::: check chk:hjb-opening
1. Tìm tỉ lệ cố định tốt nhất với $\gamma = 4$, các số khác giữ như trên.
2. Với $\gamma = 2$, vì sao một tỉ lệ $\pi > 1$ vẫn có nghĩa, và nó có nghĩa gì đối với trái phiếu?
:::
