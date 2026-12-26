---
title: Một quá trình có bước nhảy
source: content/P6-stochastic-calculus/01-quadratic-variation/08-qvs-poisson.md
source_hash: "0c575172"
translator: agent
reviewed_by: ""
---

Mọi quá trình cho đến đây đều có quỹ đạo liên tục. Mục này xét một quá trình có bước nhảy, để thấy những phần nào của lý thuyết cần tính liên tục. Chỉ riêng trong mục này, $N$ là một [[poisson-process|quá trình Poisson]] cường độ $\lambda$ (@def:mkv-poisson-process), và $\mathcal{F}_t = \sigma(N_s : s \le t)$. Cho $s < t$. Theo các mục 2 và 3 của @def:mkv-poisson-process, $N_t - N_s$ độc lập với $(N_{s_1}, \ldots, N_{s_k})$ với mọi $s_1 < \cdots < s_k \le s$, nên nó độc lập với $\mathcal{F}_s$ theo @thm:salg-pi-lambda. Nó có phân phối Poisson với trung bình $\lambda (t - s)$, và phương sai của phân phối này cũng là $\lambda (t - s)$. Quá trình Poisson bù là $M_t = N_t - \lambda t$.

::: proposition prop:qvs-poisson-brackets (Hai móc của quá trình Poisson bù)
1. $M$ là một martingale, và $M_t^2 - \lambda t$ cũng vậy.
2. Hầu chắc chắn, với mỗi $t$ và mọi phân hoạch $\pi$ của $[0, t]$ có đường kính dần tới $0$, $Q(M, \pi) \to N_t$.
3. $M_t^2 - N_t$ là một martingale.
:::

::: proof
1. Mỗi $N_t$ có mọi mômen. Với $s < t$, số gia $M_t - M_s = (N_t - N_s) - \lambda (t - s)$ độc lập với $\mathcal{F}_s$, có trung bình $0$ và phương sai $\lambda (t - s)$. Vậy $\mathbb{E}[M_t - M_s \mid \mathcal{F}_s] = 0$, và
$$ \mathbb{E}[M_t^2 - M_s^2 \mid \mathcal{F}_s] = \mathbb{E}[(M_t - M_s)^2 \mid \mathcal{F}_s] + 2 M_s \, \mathbb{E}[M_t - M_s \mid \mathcal{F}_s] = \lambda (t - s) . $$
2. Theo @def:mkv-poisson-process, hầu chắc chắn mọi quỹ đạo có hữu hạn bước nhảy trên mỗi đoạn $[0, t]$, tất cả có độ lớn $1$, và không có bước nhảy nào tại thời điểm $0$. Cố định một quỹ đạo như vậy và $t$, và cho $g > 0$ là khoảng cách nhỏ nhất giữa hai thời điểm nhảy trong $[0, t]$ ($g = t$ nếu có ít hơn hai thời điểm nhảy). Cho $\pi$ có đường kính nhỏ hơn $g$, với các đoạn $(t_{k-1}, t_k]$ có độ dài $h_k$. Mỗi đoạn chứa nhiều nhất một bước nhảy, nên $\Delta_k N = N_{t_k} - N_{t_{k-1}}$ là $0$ hoặc $1$, và $(\Delta_k N)^2 = \Delta_k N$. Do đó
$$ Q(M, \pi) = \sum_k (\Delta_k N - \lambda h_k)^2 = N_t - 2\lambda \sum_k h_k \, \Delta_k N + \lambda^2 \sum_k h_k^2 . $$
Tổng ở giữa không vượt quá $\lvert \pi \rvert N_t$ và tổng cuối không vượt quá $\lvert \pi \rvert t$, nên cả hai dần tới $0$.
3. $M_t^2 - N_t = (M_t^2 - \lambda t) - (N_t - \lambda t)$ là một hiệu của hai martingale, theo phần 1.
:::

Viết $[M]_t = N_t$ cho giới hạn của các tổng bình phương, và $\langle M \rangle_t = \lambda t$ cho quá trình tăng liên tục làm cho $M^2 - \langle M \rangle$ thành một martingale. Với một martingale địa phương liên tục, @thm:qvs-bracket nói rằng chúng là cùng một quá trình. Khi có bước nhảy, chúng khác nhau: $[M]$ nhảy ở chỗ $M$ nhảy, còn $\langle M \rangle$ liên tục. Cả $M^2 - [M]$ và $M^2 - \langle M \rangle$ đều là martingale, và hiệu của chúng $N_t - \lambda t = M_t$ là một martingale có biến phân hữu hạn nhưng không phải là hằng. Vậy @thm:qvs-fv-constant sai khi không có tính liên tục, và cùng với nó là tính duy nhất trong @thm:qvs-bracket. @fig:qvs-poisson cho thấy hai móc trên một quỹ đạo.

::: figure fig:qvs-poisson {fig=p6-qvs-poisson width=0.95}
Một quỹ đạo của quá trình Poisson bù $M_t = N_t - 2t$ cường độ $2$ trên $[0, 1]$ (nét liền), nhảy lên $1$ đơn vị tại mỗi bước nhảy và giảm với độ dốc $2$ giữa các bước nhảy. Hàm bậc thang $[M]_t = N_t$ (nét đứt) nhảy cùng với $M$, còn $\langle M \rangle_t = 2t$ (nét chấm) là một đường thẳng.
:::

::: example ex:qvs-poisson-rate-two (Cường độ 2 trên đoạn đơn vị)
Cho $\lambda = 2$ và $t = 1$. Khi đó $\langle M \rangle_1 = 2$ là một số, còn $[M]_1 = N_1$ là ngẫu nhiên, với trung bình $2$ và phương sai $2$. Trên một quỹ đạo từ gói Go (hạt giống $11$, một lưới gồm $100000$ bước) có $N_1 = 5$ bước nhảy. Các tổng bình phương dọc theo các phân hoạch thành $n = 10$, $100$, $1000$ và $100000$ đoạn bằng nhau là $3.4000$, $4.8400$, $4.9840$ và $4.9998$. Ngay với $n = 10$, mỗi bước nhảy đã rơi vào một đoạn riêng, và khi đó công thức trong chứng minh cho chính xác $5 - 2 \cdot 2 \cdot 5 / n + 4 / n = 5 - 16 / n$, tức là $3.4$, $4.84$ và $4.984$ với $n = 10$, $100$ và $1000$. Trên $100000$ quỹ đạo, các giá trị của $N_1$ có trung bình $2.0013$ và phương sai $1.9937$.
:::

Các bước nhảy không chỉ làm thay đổi móc. Tích phân của Chương 2 theo $M$ cần những hàm dưới dấu tích phân không nhìn thấy một bước nhảy trước khi nó xảy ra, và công thức Itô của Chương 3 có thêm một tổng trên các bước nhảy. Lý thuyết về các semimartingale có bước nhảy xử lý điều này bằng các quá trình khả đoán, và nó dài hơn ở mọi bước. Các phương trình có nhiễu là một chuyển động Brown, là chủ đề của cuốn sách này, chỉ cần các quá trình liên tục. Vì vậy từ Chương 2 trở đi, mọi quá trình đều liên tục, và $\langle M \rangle$ là móc duy nhất.

::: check chk:qvs-poisson
1. Với cường độ $\lambda = 2$, hãy tìm $\operatorname{Var}(M_1)$ và $\mathbb{E}[N_1^2]$.
2. Trên một quỹ đạo với $N_1 = 4$, giới hạn của $Q(M, \pi)$ dọc theo các phân hoạch của $[0, 1]$ có đường kính dần tới $0$ là gì?
:::
