---
title: Nghiệm yếu
source: content/P6-stochastic-calculus/06-martingale-problem/02-wsol-weak.md
source_hash: "7fbe6b95"
translator: agent
reviewed_by: ""
---

Một nghiệm mạnh theo nghĩa của @def:ssde-strong-solution sống trên một không gian có bộ lọc được chọn trước, với một chuyển động Brown $B$ và một giá trị ban đầu $\xi$ được chọn trước. Với nghiệm yếu, ta được tự chọn cả ba.

::: definition def:wsol-weak-solution (Nghiệm yếu)
Cho $\mu$ là một phân phối trên $\mathbb{R}^d$. Một nghiệm yếu của @eq:wsol-sde với phân phối ban đầu $\mu$ gồm một không gian xác suất có bộ lọc $(\Omega, \mathcal{F}, (\mathcal{F}_t), \mathbb{P})$, một chuyển động Brown $B$ trong $\mathbb{R}^m$ đối với $(\mathcal{F}_t)$ và một quá trình $X$ liên tục và thích nghi trong $\mathbb{R}^d$. Ta đòi hỏi rằng $X_0$ có phân phối $\mu$, rằng hầu chắc chắn $\int_0^t ( \lvert b(X_s) \rvert + \lvert \sigma(X_s) \rvert^2 ) \, ds < \infty$ với mọi $t$, và rằng
$$ X_t = X_0 + \int_0^t b(X_s) \, ds + \int_0^t \sigma(X_s) \, dB_s \qquad \text{với mọi } t \ge 0 , \text{ hầu chắc chắn.} $$ {#eq:wsol-integral}
:::

Một bộ ba như vậy là một **nghiệm yếu** của @eq:wsol-sde. Ta viết nó là $(X, B)$ và hiểu ngầm không gian. Khi $\mu = \delta_x$, nó là một nghiệm yếu xuất phát từ $x$. Nói cách khác, $X$ là một nghiệm mạnh xuất phát từ $\xi = X_0$ trên không gian đi kèm với nó, và mọi nghiệm mạnh đều là nghiệm yếu. @fig:wsol-weak-strong so sánh hai khái niệm. Với phương trình Tanaka, Mục 6.1 đã tìm được một nghiệm yếu bằng cách chọn $X$ trước và $B$ sau.

Vì không gian không cố định, ta chỉ có thể so sánh hai nghiệm yếu qua cái không phụ thuộc vào không gian: phân phối của $X$ trên $(C^d, \mathcal{C})$.

::: definition def:wsol-uniqueness-in-law (Tính duy nhất theo phân phối)
Lấy hai nghiệm yếu bất kỳ $(X, B)$ và $(X', B')$ của @eq:wsol-sde có cùng phân phối ban đầu, có thể trên các không gian khác nhau. Phương trình có tính duy nhất theo phân phối nếu với mọi cặp nghiệm như vậy, các quá trình $X$ và $X'$ có cùng phân phối trên $C^d$.
:::

Tính chất này là **tính duy nhất theo phân phối**. Tính duy nhất theo quỹ đạo (@def:ssde-pathwise-uniqueness) so sánh hai nghiệm mạnh trên cùng một không gian, với cùng một chuyển động Brown. Hai nghiệm yếu $(X, B)$ và $(X', B)$ trên cùng một không gian có bộ lọc, với cùng một $B$ và với $X_0 = X'_0$, là các nghiệm mạnh trên không gian đó, nên định nghĩa áp dụng được cho chúng. Nó đòi hỏi nhiều hơn hẳn tính duy nhất theo phân phối: hai quỹ đạo phải trùng nhau, chứ không chỉ phân phối của chúng. Mục 6.3 chứng tỏ rằng tính duy nhất theo quỹ đạo kéo theo tính duy nhất theo phân phối, và Mục 6.8 chứng tỏ rằng chiều ngược lại không đúng.

::: example ex:wsol-indicator (Hai nghiệm xuất phát từ 0)
Xét $dX_t = \mathbf{1}_{\{X_t \ne 0\}} \, dB_t$ với $X_0 = 0$, trong đó $d = m = 1$ và $b = 0$. Trên mọi không gian có một chuyển động Brown $B$, quá trình $X = 0$ là một nghiệm, vì hàm dưới dấu tích phân của nó là $\mathbf{1}_{\{0 \ne 0\}} = 0$. Quá trình $X = B$ cũng là một nghiệm. Thật vậy, $B_t - \int_0^t \mathbf{1}_{\{B_s \ne 0\}} \, dB_s = \int_0^t \mathbf{1}_{\{B_s = 0\}} \, dB_s$ là một martingale địa phương liên tục với móc $\int_0^t \mathbf{1}_{\{B_s = 0\}} \, ds$, và theo định lý Fubini (@thm:fub-fubini), trung bình của móc này là $\int_0^t \mathbb{P}(B_s = 0) \, ds = 0$. Vậy móc bằng $0$, và tích phân triệt tiêu theo @cor:qvs-bracket-zero. Hai nghiệm này có phân phối khác nhau, nên không có tính duy nhất theo phân phối. Chúng sống trên cùng một không gian với cùng một $B$, nên cũng không có tính duy nhất theo quỹ đạo. @exr:wsol-indicator-family cho một nghiệm ứng với mỗi phân phối $N(0, 1 - s)$ của $X_1$ với $s \in [0, 1]$.
:::

Hàm dưới dấu tích phân $\mathbf{1}_{\{x \ne 0\}}$ triệt tiêu tại một điểm, và chừng đó đủ để phá vỡ tính duy nhất. Trong phương trình Tanaka, hàm dưới dấu tích phân $\operatorname{sgn}(x)$ không bao giờ triệt tiêu, và bình phương của nó là $1$. Ở đó mọi nghiệm đều là chuyển động Brown, nên có tính duy nhất theo phân phối (Mục 6.1), trong khi Mục 6.8 chứng tỏ rằng không có tính duy nhất theo quỹ đạo.

::: check chk:wsol-weak
1. Trong @ex:wsol-indicator, $X = -B$ có phải là một nghiệm với chuyển động Brown $B$ không?
2. Cho $(X, B)$ là một nghiệm yếu của $dX_t = dB_t$ xuất phát từ $0$. Phân phối của $X$ là gì, và phương trình có tính duy nhất theo quỹ đạo không?
:::
