---
title: "Lấy mẫu lát cắt"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/06-mhgs-slice.md
source_hash: "c256bc03"
translator: agent
reviewed_by: ""
---

Bổ sung dữ liệu cần một phân phối đồng thời có các phân phối có điều kiện đơn giản. Với mọi mật độ đều có một phân phối như vậy: phân phối đều trên miền nằm dưới đồ thị của nó. Bộ lấy mẫu Gibbs cho phân phối này là bộ lấy mẫu lát cắt.

## Bộ lấy mẫu lát cắt

Cho $f : E \to [0, \infty)$ đo được với $0 < Z = \int f \, d\lambda < \infty$, và cho $\pi = f/Z$. Chương trình chỉ cần $f$, không cần $Z$. Với $u > 0$, *lát cắt* tại mức $u$ là $S(u) = \{z \in E : f(z) > u\}$. Theo bất đẳng thức Markov, $\lambda(S(u)) \le Z/u < \infty$.

::: definition def:mhgs-slice-sampler (Bộ lấy mẫu lát cắt) {lean="none: Mathlib has no slice sampler"}
**Bộ lấy mẫu lát cắt** (slice sampler) cho $f$ thực hiện một bước từ $x$ có $f(x) > 0$ bằng hai lần rút:

1. rút $U$ đều trên $(0, f(x))$;
2. rút $X'$ đều trên lát cắt $S(U)$, tức là từ phân phối $\lambda(\cdot \cap S(U))/\lambda(S(U))$.
:::

Lần rút thứ hai cần $\lambda(S(U)) > 0$. Điều này đúng với xác suất $1$ khi $X$ có phân phối $\pi$, như chứng minh dưới đây chỉ ra.

::: proposition prop:mhgs-slice-invariant (Bộ lấy mẫu lát cắt là khả nghịch) {lean="none: Mathlib has no slice sampler"}
Cho $\psi(x, u) = \mathbf{1}\{0 < u < f(x)\}/Z$ trên $E \times (0, \infty)$, đối với $\lambda \otimes \text{Leb}$. Khi đó $\psi$ là một mật độ xác suất có biên theo $x$ là $\pi$, và bộ lấy mẫu lát cắt là xích bổ sung dữ liệu cho $\pi$ với phép bổ sung $\psi$. Vậy nó khả nghịch đối với $\pi$, và $\langle \varphi, P\varphi \rangle_\pi \ge 0$ với mọi $\varphi \in L^2(\pi)$.
:::

::: proof
Theo định lý Tonelli, $\int_0^\infty \psi(x, u) \, du = f(x)/Z = \pi(x)$, nên $\psi$ là một mật độ xác suất có biên theo $x$ là $\pi$. Biên theo $u$ của nó là $\psi_U(u) = \lambda(S(u))/Z$. Tập các $u$ có $\lambda(S(u)) = 0$ có $\psi_U = 0$, nên nó không mang khối lượng nào dưới $\psi$. Theo @eq:mhgs-conditional, với $f(x) > 0$, mật độ có điều kiện của $u$ khi biết $x$ là $\psi(x, u)/\pi(x) = \mathbf{1}\{0 < u < f(x)\}/f(x)$, tức là phân phối đều trên $(0, f(x))$. Với $0 < \lambda(S(u)) < \infty$, mật độ có điều kiện của $x$ khi biết $u$ là $\psi(x, u)/\psi_U(u) = \mathbf{1}_{S(u)}(x)/\lambda(S(u))$, tức là phân phối đều trên $S(u)$. Vậy hai lần rút của @def:mhgs-slice-sampler là hai lần rút của @def:mhgs-data-augmentation, và @thm:mhgs-two-block cho phần còn lại.
:::

## Phân phối mũ

Cho $f(x) = e^{-x}$ trên $(0, \infty)$, nên $\pi$ là phân phối mũ với kỳ vọng $1$. Với $0 < u < 1$, lát cắt là $S(u) = (0, -\log u)$. Từ $x$, viết $U = e^{-x} V$ với $V$ đều trên $(0, 1)$. Khi đó $-\log U = x + T$ với $T = -\log V$, và $T$ có phân phối $\pi$. Vậy một bước là
$$ X' = W \, (x + T) , $$ {#eq:mhgs-slice-exp}
với $W$ đều trên $(0, 1)$ và độc lập với $T$ (@fig:mhgs-slice cho thấy một bước với một mật độ khác). Do đó $\mathbb{E}[X' \mid X = x] = (x + 1)/2$, và bằng quy nạp $\mathbb{E}[X_k \mid X_0] = 1 + 2^{-k}(X_0 - 1)$. Nếu $X_0$ có phân phối $\pi$, thì $\operatorname{Cov}(X_0, X_k) = 2^{-k} \operatorname{Var}(X_0) = 2^{-k}$. Chuỗi của @eq:mhgs-gibbs-variance trở thành $1 + 2 \sum_{k \ge 1} 2^{-k} = 3$. Một quỹ đạo $n$ bước có giá trị bằng khoảng $n/3$ lần rút độc lập.

::: figure fig:mhgs-slice {fig=c13-mhgs-slice width=0.85}
Một bước của bộ lấy mẫu lát cắt với một mật độ có hai mốt. Từ điểm hiện tại $x$, mức $u$ đều trên $(0, f(x))$. Lát cắt $S(u)$, tức là các đoạn đậm trên trục, có hai mảnh, và điểm mới $x'$ đều trên nó. Ở đây $x'$ nằm ở mốt kia.
:::

Chương trình chạy $10^6$ bước của @eq:mhgs-slice-exp từ $x = 1$ với hạt giống $(2026, 76)$. Với $100$ trung bình theo lô, trung bình là $0.9985$ với sai số chuẩn $0.0016$. Các tự tương quan mẫu tại các độ trễ $1$, $2$ và $3$ là $0.497$, $0.248$ và $0.124$, so với $0.5$, $0.25$ và $0.125$. Mỗi giá trị có sai số chuẩn khoảng $0.002$, theo phương pháp của @sec:mhgs-data-augmentation. Ước lượng theo trung bình theo lô của phương sai tiệm cận là $2.71$, với sai số chuẩn khoảng $0.39$, so với $3$.

## Mở rộng dần và thu hẹp

Trong phần lớn các bài toán, lát cắt không phải là một khoảng mà ta tính được. Neal đã đưa ra các thủ tục cho một tọa độ chỉ cần các giá trị của $f$ [@neal2003]. Cố định một độ rộng $w > 0$ và một số nguyên $m \ge 1$.

1. *Mở rộng dần.* Đặt một khoảng $(L, R)$ có độ dài $w$ một cách ngẫu nhiên sao cho nó chứa $x$. Chia ngẫu nhiên $m - 1$ bước thành $J$ bước sang trái và $K$ bước sang phải. Dời $L$ sang trái một khoảng $w$ chừng nào $f(L) > u$ và vẫn còn bước sang trái, và dời $R$ theo cùng cách đó.
2. *Thu hẹp.* Rút $x_1$ đều trên $(L, R)$. Nếu $f(x_1) > u$, lấy $X' = x_1$. Nếu không, thay $L$ bởi $x_1$ khi $x_1 < x$, và thay $R$ bởi $x_1$ khi $x_1 > x$, rồi rút lại.

Điểm mới nằm trong lát cắt, nhưng nó không đều trên lát cắt, và nó phụ thuộc vào $x$. Neal chứng minh rằng cặp thủ tục này khả nghịch đối với phân phối đều trên $S(u)$ [@neal2003, Section 4.3 of the arXiv version]. Ở đây ta không chứng minh điều đó. Một bước như vậy vẫn cho một xích $\pi$-khả nghịch. Cho $R_u$ là một hạch trên $S(u)$ khả nghịch đối với phân phối đều ở đó. Khi đó $\pi(dx) P(x, dx') = Z^{-1} \int_0^\infty \mathbf{1}_{S(u)}(x) \, \lambda(dx) \, R_u(x, dx') \, du$, và với mỗi $u$, hàm dưới dấu tích phân là một độ đo đối xứng. Với phân phối mũ, $w = 1$, $m = 10$ và cùng hạt giống, chương trình nhận được ước lượng theo trung bình theo lô $5.48$ của phương sai tiệm cận. Sai số chuẩn của nó khoảng $0.78$. Riêng giá trị này là cao. Qua $30$ hạt giống từ $(2026, 76)$ đến $(2026, 105)$, các ước lượng có trung bình $3.96$ và độ lệch chuẩn $0.58$, nên trung bình có sai số chuẩn $0.11$. Các tự tương quan mẫu của quỹ đạo với hạt giống $(2026, 76)$ tại các độ trễ $1$, $2$ và $3$ là $0.598$, $0.360$ và $0.218$, gần với $0.6^k$. Một sự suy giảm hình học với công bội $0.6$ sẽ cho phương sai tiệm cận $(1 + 0.6)/(1 - 0.6) = 4$. Cái giá của một bước không cần công thức cho lát cắt là một phương sai gấp khoảng $1.3$ lần giá trị $3$ của bộ lấy mẫu lát cắt chính xác. @fig:mhgs-autocorrelation so sánh các tự tương quan.

::: figure fig:mhgs-autocorrelation {fig=c13-mhgs-autocorrelation width=0.8}
Các tự tương quan mẫu tại các độ trễ từ $0$ đến $20$ của ba xích, mỗi xích $10^5$ bước. Các chấm đặc là xích biên Gibbs cho phân phối chuẩn hai chiều với $\rho = 0.9$, và các chấm rỗng là bộ lấy mẫu lát cắt chính xác cho phân phối mũ. Các hình tam giác là bộ lấy mẫu lát cắt với mở rộng dần và thu hẹp. Các đường nét liền và nét đứt là các giá trị chính xác $0.81^k$ và $2^{-k}$ của hai xích đầu.
:::

::: check chk:mhgs-slice

1. Với $f(x) = \mathbf{1}_{(0, 1)}(x)$, một bước của bộ lấy mẫu lát cắt làm gì?
2. Với $f(x) = e^{-x^2/2}$ trên $\mathbb{R}$, lát cắt $S(u)$ với $0 < u < 1$ là gì?
3. Vì sao mức $u$ phải được rút lại ở mỗi bước, mà không được giữ cố định?
:::
