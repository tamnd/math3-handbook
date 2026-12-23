---
title: Các dãy ngẫu nhiên trong ứng dụng
source: content/P4-stochastic-processes/01-kolmogorov-extension/08-kext-uses.md
source_hash: "4415ccf2"
translator: agent
reviewed_by: ""
---

@cor:kext-existence và @thm:kext-ionescu-tulcea dựng nên các dãy ngẫu nhiên chính của cuốn sách này. Luật 0-1 Kolmogorov (@thm:indep-kolmogorov-01) đúng với mọi phân phối tích trên $\mathbb{R}^{\mathbb{N}}$. Khi mọi thừa số đều bằng nhau, luật Hewitt-Savage (@thm:indep-hewitt-savage) cũng đúng. Hiệp phương sai $e^{-\lvert s - t \rvert}$ cho quá trình Ornstein-Uhlenbeck dừng, mà Chương 9 nghiên cứu. Chương 2 bắt đầu từ các xích của @thm:kext-ionescu-tulcea. Ở đây ta xét thêm một loại dãy nữa.

## Các dãy hoán đổi được

Một dãy $(X_n)_{n \ge 1}$ nhận giá trị trong một không gian Ba Lan $S$ là hoán đổi được khi $(X_{\sigma(1)}, \ldots, X_{\sigma(n)})$ có cùng phân phối với $(X_1, \ldots, X_n)$ với mỗi $n$ và mỗi hoán vị $\sigma$ của $\{1, \ldots, n\}$. Các dãy gồm các số hạng độc lập cùng một phân phối là hoán đổi được. Các hỗn hợp của chúng cũng vậy: rút ngẫu nhiên một phân phối $\lambda$, rồi lấy các số hạng độc lập với phân phối $\lambda$.

Bình Pólya của @ex:kext-polya-kernels là một hỗn hợp như vậy. Ở đây $X_n$ là lần rút thứ $n$, nên lần rút đầu tiên là $X_1$. Ví dụ đó bắt đầu từ thời điểm $0$ và gọi lần rút này là $X_0$. Các lần rút của nó hoán đổi được, vì một dãy $n$ lần rút với $k$ lần ra bi đỏ có xác suất $k! \, (n - k)! / (n + 1)!$ theo mọi thứ tự. Theo @eq:mconv-beta-binomial, tỉ lệ bi đỏ dần tới một giới hạn $\Theta$ có phân phối đều. Khi biết $\Theta = \theta$, các lần rút là các đồng xu độc lập với xác suất ra đỏ bằng $\theta$ (@eq:mconv-mixture). @fig:kext-exchangeable vẽ tỉ lệ này cho mười lần chạy và phân phối của giới hạn của nó.

::: figure fig:kext-exchangeable {fig=p4-kext-exchangeable width=1.0 panels=2}
Các lần chạy mô phỏng của bình Pólya xuất phát từ một bi đỏ và một bi đen, từ hạt giống numpy $5$. (a) Tỉ lệ bi đỏ qua $2000$ lần rút trong mười lần chạy, mỗi lần chạy ổn định tại giới hạn ngẫu nhiên riêng của nó. (b) Biểu đồ tần suất của tỉ lệ sau $2000$ lần rút trong $5000$ lần chạy, cùng hàm mật độ đều.
:::

Hàm Go `PolyaFraction` chạy bình, và `KSUniform` tính khoảng cách Kolmogorov $\sup_x \lvert F_n(x) - x \rvert$ giữa một hàm phân phối thực nghiệm $F_n$ và phân phối đều. Trong $10^4$ lần chạy, mỗi lần $10^5$ lần rút, với hạt giống $1$, năm tỉ lệ đầu tiên là $0.1253$, $0.5438$, $0.0893$, $0.6746$ và $0.4954$. Khoảng cách Kolmogorov giữa $10^4$ tỉ lệ đó và phân phối đều là $0.0057$.

Định lý de Finetti nói rằng mọi dãy hoán đổi được đều là một hỗn hợp như vậy. P3 đã phác thảo chứng minh cho các giá trị trong $\{0, 1\}$ (@prop:mconv-de-finetti). Sau đây là dạng cho các không gian Ba Lan. Với mỗi $\omega$, cho $\Lambda_\omega$ là một phân phối trên $S$, và viết $\Lambda(B)$ cho biến ngẫu nhiên $\omega \mapsto \Lambda_\omega(B)$.

::: proposition prop:kext-de-finetti (Định lý de Finetti) {lean="none: Mathlib không có dãy khả hoán và không có định lý de Finetti"}
Cho $(X_n)_{n \ge 1}$ là một dãy hoán đổi được nhận giá trị trong một không gian Ba Lan $S$, và cho $\mathcal{E}_X$ là σ-đại số hoán đổi được của nó, định nghĩa như trong @def:indep-exchangeable. Khi đó có một họ $(\Lambda_\omega)$ các phân phối trên $S$, với $\Lambda(B)$ đo được đối với $\mathcal{E}_X$ với mỗi tập Borel $B$, sao cho với mỗi $n$ và mọi tập Borel $B_1, \ldots, B_n$,
$$ \mathbb{P}(X_1 \in B_1, \ldots, X_n \in B_n \mid \mathcal{E}_X) = \Lambda(B_1) \cdots \Lambda(B_n) \quad \text{hầu chắc chắn.} $$ {#eq:kext-de-finetti}
Với hầu hết $\omega$, $\Lambda_\omega$ là giới hạn yếu của các phân phối thực nghiệm $\frac1n \sum_{k \le n} \delta_{X_k(\omega)}$.
:::

Ta không chứng minh định lý này. Chứng minh dùng các martingale ngược của P3, Chương 11, như trong bản phác thảo của @prop:mconv-de-finetti [@durrett2019, Chapter 4]. Xét phân phối tích $\Lambda_\omega^{\otimes \mathbb{N}}$ của @cor:kext-existence trên các dãy. Theo @eq:kext-de-finetti, với hầu hết $\omega$, phân phối có điều kiện của dãy khi biết $\mathcal{E}_X$ có cùng các phân phối hữu hạn chiều với nó, và theo @prop:kext-fdd-determine hai phân phối này trùng nhau. Với một dãy độc lập có phân phối $\nu$, luật Hewitt-Savage làm cho $\mathcal{E}_X$ tầm thường, và khi đó $\Lambda_\omega = \nu$ với hầu hết $\omega$. Với bình Pólya, với hầu hết $\omega$, $\Lambda_\omega$ là đồng xu với xác suất ra đỏ bằng $\Theta(\omega)$.

::: check chk:kext-uses
1. Hãy tìm $\mathbb{P}(X_1 = 1, X_2 = 1)$ với bình Pólya, và chứng tỏ rằng hai lần rút đầu tiên không độc lập.
2. Cho $\lambda_1$ và $\lambda_2$ là các phân phối trên $S$. Rút $\lambda_1$ hoặc $\lambda_2$, mỗi phân phối với xác suất $\frac12$, rồi lấy các số hạng độc lập với phân phối đó. Hãy chứng tỏ rằng dãy này hoán đổi được.
3. Trong dãy của câu 2 với hai phân phối khác nhau, biến cố nào của $\mathcal{E}_X$ phân biệt $\lambda_1$ với $\lambda_2$?
:::
