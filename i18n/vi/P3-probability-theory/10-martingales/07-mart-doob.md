---
title: Phân tích Doob và các bất đẳng thức Doob
source: content/P3-probability-theory/10-martingales/07-mart-doob.md
source_hash: "aad24448"
translator: agent
reviewed_by: ""
---

Một martingale dưới là một martingale cộng với một độ trôi đã biết trước một bước, và một martingale không thể đi xa trừ khi nó kết thúc ở xa.

## Phân tích Doob

::: theorem thm:mart-doob-decomposition (Phân tích Doob)
Cho $(X_n)$ thích nghi và khả tích. Khi đó $X_n = X_0 + M_n + A_n$, trong đó $(M_n)$ là một martingale với $M_0 = 0$ và $(A_n)$ khả đoán với $A_0 = 0$. Phân tích này duy nhất sai khác các tập có độ đo không, và
$$ A_n = \sum_{k=1}^n \mathbb{E}[X_k - X_{k-1} \mid \mathcal{F}_{k-1}] . $$ {#eq:mart-compensator}
$(X_n)$ là một martingale dưới khi và chỉ khi $A_n \le A_{n+1}$ hầu chắc chắn với mọi $n$.
:::

::: proof
Định nghĩa $A_n$ bởi @eq:mart-compensator. Mỗi số hạng là $\mathcal{F}_{k-1}$-đo được và khả tích, nên $A$ khả đoán. Đặt $M_n = X_n - X_0 - A_n$. Khi đó $M_n$ thích nghi và khả tích, và
$$ \mathbb{E}[M_k - M_{k-1} \mid \mathcal{F}_{k-1}] = \mathbb{E}[X_k - X_{k-1} \mid \mathcal{F}_{k-1}] - (A_k - A_{k-1}) = 0 , $$
vì $A_k - A_{k-1}$ là $\mathcal{F}_{k-1}$-đo được. Về tính duy nhất, cho $X_0 + M + A = X_0 + M' + A'$ là hai phân tích như vậy. Khi đó $D = M - M' = A' - A$ là một martingale khả đoán với $D_0 = 0$, nên $D_n = \mathbb{E}[D_n \mid \mathcal{F}_{n-1}] = D_{n-1}$, và $D_n = 0$ theo quy nạp. Cuối cùng, $A_{n+1} - A_n = \mathbb{E}[X_{n+1} - X_n \mid \mathcal{F}_n]$ là $\ge 0$ khi và chỉ khi bất đẳng thức martingale dưới đúng tại thời điểm $n$.
:::

::: lean thm:mart-doob-decomposition
:::

Đây là **phân tích Doob** của $X$, và $A$ là quá trình bù của nó. Với một martingale $M$ có mỗi $M_n \in L^2$, martingale dưới $M_n^2$ có quá trình bù
$$ \langle M \rangle_n = \sum_{k=1}^n \mathbb{E}\big[(M_k - M_{k-1})^2 \bigm| \mathcal{F}_{k-1}\big] , $$
vì $\mathbb{E}[M_k^2 - M_{k-1}^2 \mid \mathcal{F}_{k-1}] = \mathbb{E}[(M_k - M_{k-1})^2 \mid \mathcal{F}_{k-1}]$, bằng cách khai triển $M_k^2 = \big(M_{k-1} + (M_k - M_{k-1})\big)^2$. Đây là biến phân bậc hai khả đoán, và $\mathbb{E}[M_n^2] = \mathbb{E}[M_0^2] + \mathbb{E}[\langle M \rangle_n]$. Với bước ngẫu nhiên công bằng, $\langle S \rangle_n = n$.

Với martingale dưới $\lvert S_n \rvert$ của bước ngẫu nhiên công bằng, bước đi từ $\lvert S_{k-1} \rvert$ có kỳ vọng có điều kiện $0$ khi $S_{k-1} \ne 0$, và bằng $+1$ khi $S_{k-1} = 0$. Vậy
$$ A_n = \#\{k < n : S_k = 0\} , \qquad \mathbb{E}\lvert S_n \rvert = \sum_{k=0}^{n-1} \mathbb{P}(S_k = 0) . $$
Khoảng cách trung bình tới $0$ bằng số lần trung bình đã ghé thăm $0$ trước đó, và hàm Go `AbsMeanWalk` tính được $\mathbb{E}\lvert S_{100} \rvert = 7.9589$.

## Bất đẳng thức cực đại

Chứng minh bất đẳng thức cực đại Kolmogorov (@thm:slaw-maximal) đã dừng tổng khi nó lần đầu rời khỏi một dải. Cùng chứng minh đó cho **bất đẳng thức cực đại Doob** với mọi martingale dưới.

::: theorem thm:mart-doob-maximal (Bất đẳng thức cực đại Doob)
Cho $(X_n)$ là một martingale dưới, $\lambda > 0$, và $\bar X_n = \max_{k \le n} X_k$. Khi đó
$$ \lambda \, \mathbb{P}(\bar X_n \ge \lambda) \le \mathbb{E}\big[X_n \mathbf{1}\{\bar X_n \ge \lambda\}\big] \le \mathbb{E}[X_n^+] . $$
:::

::: proof
Đặt $A = \{\bar X_n \ge \lambda\}$, và đặt $\tau = \min\{k : X_k \ge \lambda\} \wedge n$, một thời điểm dừng với $\tau \le n$. Trên $A$, $X_\tau \ge \lambda$. Ngoài $A$, $\tau = n$ và $X_\tau = X_n$. Phần 1 của @thm:mart-optional-stopping cho
$$ \mathbb{E}[X_n] \ge \mathbb{E}[X_\tau] = \mathbb{E}[X_\tau \mathbf{1}_A] + \mathbb{E}[X_n \mathbf{1}_{A^c}] \ge \lambda \, \mathbb{P}(A) + \mathbb{E}[X_n \mathbf{1}_{A^c}] . $$
Trừ $\mathbb{E}[X_n \mathbf{1}_{A^c}]$ khỏi hai vế. Cận cuối cùng đúng vì $X_n \le X_n^+$.
:::

::: lean thm:mart-doob-maximal
:::

Với một martingale $(M_n)$ và $p \ge 1$ thỏa $\mathbb{E}\lvert M_n \rvert^p < \infty$ với mọi $n$, quá trình $\lvert M_n \rvert^p$ là một martingale dưới (@prop:mart-convex). Định lý cho
$$ \mathbb{P}\Big(\max_{k \le n} \lvert M_k \rvert \ge \lambda\Big) \le \frac{\mathbb{E}\lvert M_n \rvert^p}{\lambda^p} . $$ {#eq:mart-maximal-p}
Với $p = 2$, đây là bất đẳng thức Kolmogorov, giờ không cần tính độc lập. Lấy cực đại trên cả quỹ đạo không tốn gì so với bất đẳng thức Chebyshev cho điểm cuối.

Hàm Go `MaxAbsWalk` chạy $200\,000$ bước ngẫu nhiên công bằng gồm $100$ bước với hạt giống $5$. Bảng so sánh $\mathbb{P}(\max_{k \le 100} \lvert S_k \rvert \ge l)$ với @eq:mart-maximal-p cho $p = 1$, tức cận $7.9589 / l$, và cho $p = 2$, tức cận Kolmogorov $100 / l^2$.

| $l$ | $10$ | $15$ | $20$ | $25$ | $30$ |
| --- | --- | --- | --- | --- | --- |
| mô phỏng | $0.63445$ | $0.26656$ | $0.09231$ | $0.02428$ | $0.00529$ |
| $p = 1$ | $0.7959$ | $0.5306$ | $0.3979$ | $0.3184$ | $0.2653$ |
| $p = 2$ | $1.0000$ | $0.4444$ | $0.2500$ | $0.1600$ | $0.1111$ |

Gần $\sqrt{100} = 10$, cận với $p = 1$ tốt hơn, và từ $l = 15$ trở đi, $p = 2$ tốt hơn. Đuôi thực sự giảm như một đuôi Gauss, điều mà @sec:mart-azuma nắm bắt được. @fig:mart-doob-maximal cho thấy một quỹ đạo và đuôi.

::: figure fig:mart-doob-maximal {fig=p3-mart-doob-maximal width=1.0 panels=2}
Bất đẳng thức cực đại Doob cho một bước ngẫu nhiên công bằng gồm $100$ bước. (a) Một quỹ đạo của $\lvert S_k \rvert$ và cực đại tích lũy của nó, hạt giống numpy $10$. (b) Đuôi $\mathbb{P}(\max_{k \le 100} \lvert S_k \rvert \ge l)$ trên thang lôgarit, từ $20\,000$ bước ngẫu nhiên với hạt giống numpy $11$ (các chấm), cùng với cận $\mathbb{E}\lvert S_{100} \rvert / l$ của Doob và cận $100 / l^2$ của Kolmogorov.
:::

## Bất đẳng thức $L^p$

Lấy tích phân theo $\lambda$, bất đẳng thức cực đại cho **bất đẳng thức $L^p$ của Doob** cho các mômen của cực đại.

::: theorem thm:mart-doob-lp (Bất đẳng thức $L^p$ của Doob) {lean="none: Mathlib có bất đẳng thức cực đại của Doob, nhưng không có bất đẳng thức của ông cho các lũy thừa, và thư viện này chưa chứng minh nó"}
Cho $p > 1$, và cho $(X_n)$ là một martingale dưới không âm với $\mathbb{E}[X_k^p] < \infty$ với mọi $k$. Khi đó
$$ \mathbb{E}\Big[\max_{k \le n} X_k^p\Big] \le \Big(\frac{p}{p - 1}\Big)^p \, \mathbb{E}[X_n^p] . $$
Với một martingale $(M_n)$ có mỗi $M_k \in L^p$, kết quả tương tự đúng với $\lvert M_k \rvert$ thay cho $X_k$.
:::

::: proof
Đặt $Y = \bar X_n = \max_{k \le n} X_k$. Khi đó $Y^p \le \sum_{k \le n} X_k^p$, nên $\mathbb{E}[Y^p] < \infty$. Công thức bánh nhiều tầng (N6, @prop:fub-layer-cake) với phép đổi biến $t = \lambda^p$, rồi @thm:mart-doob-maximal và định lý Tonelli (N6, @thm:fub-tonelli), cho
$$ \mathbb{E}[Y^p] = \int_0^\infty p \lambda^{p-1} \, \mathbb{P}(Y > \lambda) \, d\lambda \le \int_0^\infty p \lambda^{p-2} \, \mathbb{E}\big[X_n \mathbf{1}\{Y \ge \lambda\}\big] \, d\lambda = \frac{p}{p - 1} \mathbb{E}[X_n Y^{p-1}] . $$
Theo bất đẳng thức Hölder (N6, @thm:lsp-holder) với các số mũ $p$ và $\frac{p}{p - 1}$,
$$ \mathbb{E}[X_n Y^{p-1}] \le \mathbb{E}[X_n^p]^{1/p} \, \mathbb{E}[Y^p]^{(p-1)/p} . $$
Nếu $\mathbb{E}[Y^p] = 0$ thì không có gì phải chứng minh. Nếu không, chia cho $\mathbb{E}[Y^p]^{(p-1)/p}$, đại lượng này hữu hạn, rồi nâng lên lũy thừa $p$. Với một martingale, $\lvert M_n \rvert$ là một martingale dưới không âm theo @prop:mart-convex.
:::

Với $p = 2$, hằng số bằng $4$: $\mathbb{E}[\max_{k \le n} M_k^2] \le 4 \, \mathbb{E}[M_n^2]$. Với bước ngẫu nhiên công bằng, lần chạy với hạt giống $5$ cho $\mathbb{E}[\max_{k \le 100} S_k^2] = 171.433$, so với cận $400$. Với $p = 1$ không có bất đẳng thức như vậy (@exr:mart-doob-l1). Chương 11 dùng bất đẳng thức $L^p$ để chứng minh rằng các martingale bị chặn trong $L^p$ hội tụ trong $L^p$.

::: check chk:mart-doob
1. Tìm phân tích Doob của $S_n^2$ cho một bước ngẫu nhiên có các bước độc lập với kỳ vọng $\mu$ và phương sai $\sigma^2$.
2. Cho $(M_n)$ là một martingale với $\mathbb{E}[M_n^2] \le 1$ với mọi $n$. Chặn trên $\mathbb{P}(\max_{k \le n} \lvert M_k \rvert \ge 10)$ và $\mathbb{E}[\max_{k \le n} M_k^2]$.
3. Kiểm tra công thức của $\mathbb{E}\lvert S_n \rvert$ với $n = 1, 2, 3$ bằng cách liệt kê các quỹ đạo.
:::
