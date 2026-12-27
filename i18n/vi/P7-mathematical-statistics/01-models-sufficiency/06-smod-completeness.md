---
title: "Thống kê đầy đủ"
source: content/P7-mathematical-statistics/01-models-sufficiency/06-smod-completeness.md
source_hash: "d60f5b2a"
translator: agent
reviewed_by: ""
---

Một thống kê đủ có thể chứa một phần có phân phối không phụ thuộc vào $\theta$. Trong họ phân phối đều của @ex:smod-uniform-interval, khoảng biến thiên $R = X_{(n)} - X_{(1)}$ là một hàm của thống kê cực tiểu, và phân phối của nó là như nhau với mọi $\theta$. Khi đó với $n \ge 2$, hiệu $R - E_\theta R$ là một hàm của thống kê này có kỳ vọng $0$ với mọi $\theta$, và nó không bằng $0$. Một thống kê đầy đủ không có hàm nào như vậy.

::: definition def:smod-complete (Đầy đủ và đầy đủ bị chặn)
Cho $T$ là một thống kê nhận giá trị trong một không gian đo được $\mathcal{T}$. Nó là [[complete-statistic|đầy đủ]] cho mô hình nếu với mọi hàm đo được $\varphi \colon \mathcal{T} \to \mathbb{R}$ có $E_\theta \lvert \varphi(T) \rvert < \infty$ với mọi $\theta$
$$ \begin{aligned} & E_\theta \, \varphi(T) = 0 \ \text{ với mọi } \theta \\ \text{kéo theo} \quad & \varphi(T) = 0 \ P_\theta\text{-hầu chắc chắn với mọi } \theta . \end{aligned} $$ {#eq:smod-complete}
Nó là một **thống kê đầy đủ bị chặn** nếu @eq:smod-complete đúng với mọi hàm đo được bị chặn $\varphi$.
:::

Nếu $T$ là đầy đủ, thì hai hàm của $T$ có cùng kỳ vọng với mọi $\theta$ phải bằng nhau hầu chắc chắn. Chương 3 xây dựng các ước lượng không chệch tốt nhất dựa trên điều này.

## Những họ có một tập mở các tham số

::: lemma lem:smod-laplace (Các biến đổi trên một tập mở) {lean="none: Mathlib có MeasureTheory.Measure.ext_of_complexMGF_eq chỉ trên đường thẳng"}
Cho $\nu_1$ và $\nu_2$ là các độ đo trên các tập Borel của $\mathbb{R}^k$, và cho $O \subseteq \mathbb{R}^k$ mở và khác rỗng. Nếu
$$ \int e^{\langle \eta, t \rangle} \, \nu_1(dt) = \int e^{\langle \eta, t \rangle} \, \nu_2(dt) < \infty \qquad \text{với mọi } \eta \in O , $$
thì $\nu_1 = \nu_2$.
:::

::: proof
Chọn $\eta_0 \in O$ và $r > 0$ với $\eta_0 + u \in O$ khi $\lvert u \rvert < r$. Gọi $c$ là giá trị chung của các tích phân tại $\eta_0$. Nếu $c = 0$ thì cả hai độ đo bằng $0$. Nếu không, $Q_i(dt) = \frac1c e^{\langle \eta_0, t \rangle} \nu_i(dt)$ là các độ đo xác suất với
$$ \int e^{\langle u, t \rangle} \, Q_1(dt) = \int e^{\langle u, t \rangle} \, Q_2(dt) < \infty \qquad (\lvert u \rvert < r) . $$ {#eq:smod-tilt}
Cố định $u \ne 0$ bất kỳ trong $\mathbb{R}^k$ và xét biến thực $\langle u, t \rangle$ dưới $Q_1$ và dưới $Q_2$. Theo @eq:smod-tilt, hai hàm sinh mômen của nó hữu hạn và bằng nhau tại mọi $s$ với $\lvert s \rvert < r/\lvert u \rvert$. Theo @prop:chf-mgf-uniqueness, hai phân phối của $\langle u, t \rangle$ bằng nhau. Vậy các hàm đặc trưng của chúng trùng nhau tại $1$, tức là $\int e^{\mathrm{i}\langle u, t \rangle} dQ_1 = \int e^{\mathrm{i}\langle u, t \rangle} dQ_2$. Điều này đúng với mỗi $u$, nên $Q_1 = Q_2$ theo @prop:chf-vector-uniqueness. Mật độ $\frac1c e^{\langle \eta_0, t \rangle}$ là dương, nên $\nu_1 = \nu_2$.
:::

::: theorem thm:smod-full-rank-complete (Tính đầy đủ trong họ mũ) {lean="none: Mathlib không có thống kê đầy đủ"}
Cho $\{P_\eta : \eta \in \Xi_0\}$ là một họ mũ như trong @def:smod-exponential, và cho $\Xi_0$ chứa một tập mở khác rỗng $O$. Khi đó thống kê $T$ là đầy đủ.
:::

::: proof
Cho $E_\eta \varphi(T) = 0$ với mọi $\eta \in \Xi_0$, và gọi $\varphi^+$ và $\varphi^-$ là phần dương và phần âm của $\varphi$. Định nghĩa các độ đo trên $\mathbb{R}^k$ bởi $\nu_\pm(B) = \int \varphi^\pm(T) \, \mathbf{1}\{T \in B\} \, h \, d\mu$. Với $\eta \in O$, ta có
$$ \int e^{\langle \eta, t \rangle} \, \nu_+(dt) - \int e^{\langle \eta, t \rangle} \, \nu_-(dt) = e^{A(\eta)} E_\eta \varphi(T) = 0 , $$
và cả hai tích phân hữu hạn, vì $E_\eta \lvert \varphi(T) \rvert < \infty$. Vậy $\nu_+ = \nu_-$ theo @lem:smod-laplace. Nhưng $\nu_-$ bằng $0$ trên $\{\varphi > 0\}$ và $\nu_+$ bằng $0$ trên phần bù của nó. Do đó cả hai bằng $0$, và $\varphi(T) = 0$ ở ngoài một tập $N$ với $\int_N h \, d\mu = 0$, một tập không đáng kể đối với mọi $P_\eta$.
:::

Vậy tổng là đầy đủ cho một mẫu Poisson, một mẫu nhị thức hoặc một mẫu từ phân phối mũ, và $\big( \sum_i X_i, \sum_i X_i^2 \big)$ là đầy đủ cho các phân phối chuẩn với cả hai tham số chưa biết.

## Đầy đủ kéo theo cực tiểu

::: theorem thm:smod-bahadur (Bahadur) {lean="none: Mathlib không có thống kê đủ"}
Cho $T$ là một thống kê nhận giá trị trong $\mathbb{R}^k$. Nếu $T$ là đủ và đầy đủ bị chặn, thì $T$ là đủ cực tiểu.
:::

::: proof
Cho $U$ là một thống kê đủ, và đặt $Y = J(T)$ với $J$ từ @lem:smod-one-number, nên $0 < Y < 1$. Vì $U$ là đủ, $a(U) = E_\theta(Y \mid U)$ là cùng một hàm $a$ với mọi $\theta$, cụ thể là tích phân của $J(T)$ dưới hạch của $U$. Vì $T$ là đủ, $b(T) = E_\theta(a(U) \mid T)$ là cùng một hàm $b$ với mọi $\theta$. Khi đó
$$ E_\theta \big( b(T) - J(T) \big) = E_\theta \, a(U) - E_\theta Y = 0 \qquad \text{với mọi } \theta . $$
Hàm $b - J$ bị chặn, nên $b(T) = J(T) = Y$ hầu chắc chắn. Tính $E_\theta(Y a(U))$ theo hai cách, bằng cách lấy điều kiện theo $U$ và bằng cách lấy điều kiện theo $T$:
$$ E_\theta(Y a(U)) = E_\theta(a(U)^2) , \qquad E_\theta(Y a(U)) = E_\theta(Y b(T)) = E_\theta(Y^2) . $$
Do đó $E_\theta (Y - a(U))^2 = E_\theta Y^2 - 2 E_\theta(Y a(U)) + E_\theta(a(U)^2) = 0$, nên $Y = a(U)$ hầu chắc chắn dưới mỗi $P_\theta$. Khi đó $T = L(Y) = L(a(U))$, với ánh xạ $L$ của cùng bổ đề đó, được đặt bằng $0$ ở ngoài $(0, 1)$. Vậy $T$ là một hàm của $U$.
:::

Đây là **định lý Bahadur**. Điều ngược lại không đúng.

::: example ex:smod-minimal-not-complete (Cực tiểu và không đầy đủ bị chặn)
Theo @ex:smod-normal-curve, cặp $\big( \sum_i X_i, \sum_i X_i^2 \big)$ là cực tiểu cho $N(\theta, \theta^2)$ với $\theta > 0$ và $n \ge 2$. Ta có $E_\theta \sum_i X_i^2 = 2n\theta^2$ và $E_\theta \big( \sum_i X_i \big)^2 = n\theta^2 + n^2\theta^2$. Vậy $(n + 1) \sum_i X_i^2 - 2 \big( \sum_i X_i \big)^2$ có kỳ vọng $0$ với mọi $\theta$, và cặp này không đầy đủ. Hàm này không bị chặn. Nhưng đặt
$$ V = \frac{\big( \sum_i X_i \big)^2}{\sum_i X_i^2} , \qquad 0 \le V \le n . $$
Viết $X_i = \theta Z_i$ với $Z_i$ từ $N(1, 1)$. Nhân tử $\theta$ triệt tiêu trong $V$, nên phân phối của $V$ không phụ thuộc vào $\theta$. Hàm $V - E V$ bị chặn, nó có kỳ vọng $0$, và nó không bằng $0$. Vậy cặp này thậm chí không đầy đủ bị chặn.
:::

## Họ tất cả các phân phối có mật độ

::: theorem thm:smod-order-complete (Mẫu đã sắp xếp là đầy đủ) {lean="none: Mathlib không có thống kê đầy đủ"}
Cho $\mathcal{P}$ là một họ các phân phối trên $\mathbb{R}$ có mật độ đối với độ đo Lebesgue. Giả sử $\mathcal{P}$ chứa mọi phân phối $Q_\eta$, $\eta \in \mathbb{R}^n$, có mật độ tỉ lệ với
$$ \exp\big( \eta_1 x + \eta_2 x^2 + \cdots + \eta_n x^n - x^{2n} \big) . $$ {#eq:smod-power-family}
Với một mẫu cỡ $n$ từ một phân phối chưa biết trong $\mathcal{P}$, mẫu đã sắp xếp là đủ và đầy đủ.
:::

::: proof
Nó là đủ theo @ex:smod-ordered. Hàm trong @eq:smod-power-family khả tích với mọi $\eta$, vì $x^{2n}$ tăng nhanh hơn các số hạng khác. Vậy các mẫu từ các phân phối $Q_\eta$ tạo thành một họ mũ với tập tham số $\mathbb{R}^n$ và thống kê $W = (W_1, \ldots, W_n)$, $W_j = \sum_i x_i^j$. Theo @thm:smod-full-rank-complete, $W$ là đầy đủ cho nó.

*Các tổng lũy thừa xác định mẫu đã sắp xếp.* Đặt $P(z) = \prod_{i=1}^n (1 - x_i z) = \sum_{j=0}^n c_j z^j$. Với $\lvert z \rvert$ nhỏ, chuỗi hình học cho
$$ \frac{P'(z)}{P(z)} = -\sum_{i=1}^n \frac{x_i}{1 - x_i z} = -\sum_{j \ge 1} W_j \, z^{j - 1} . $$
Nhân với $P(z)$ và so sánh các hệ số của $z^{j-1}$: $c_0 = 1$ và $j c_j = -\sum_{i=1}^{j} W_i \, c_{j-i}$ với $1 \le j \le n$. Vậy $W$ xác định lần lượt $c_1, \ldots, c_n$, do đó nó xác định $P$. Các nghiệm của $P$ là các số $1/x_i$ với $x_i \ne 0$, kể cả bội, và các $x_i$ còn lại bằng $0$. Vậy ánh xạ liên tục từ mẫu đã sắp xếp đến $W$ là đơn ánh trên tập đóng $\{x_1 \le \cdots \le x_n\}$, và theo @lem:smod-inverse, mẫu đã sắp xếp là $G(W)$ với một hàm đo được $G$.

Bây giờ cho $\varphi$ của mẫu đã sắp xếp có kỳ vọng $0$ dưới mọi phân phối trong $\mathcal{P}$. Dưới các phân phối $Q_\eta$, hàm này là $\varphi(G(W))$, và $W$ là đầy đủ. Vậy tập $N \subseteq \mathbb{R}^n$ gồm các mẫu mà $\varphi$ không bằng $0$ là không đáng kể đối với $Q_\eta$. Mật độ đồng thời của một mẫu từ $Q_\eta$ dương trên $\mathbb{R}^n$, nên $N$ có độ đo Lebesgue $0$. Mỗi phân phối trong $\mathcal{P}$ có mật độ, nên $N$ không đáng kể đối với mọi phân phối trong $\mathcal{P}$.
:::

Định lý đúng cho họ mọi phân phối có mật độ, và cũng đúng cho họ mọi phân phối có mật độ và có các mômen hữu hạn.

::: check chk:smod-completeness
1. Cho $X$ nhận các giá trị $-1, 0, 1$ với các xác suất $\theta, 1 - 2\theta, \theta$, với $0 < \theta < \frac12$. Thống kê $X$ có đầy đủ không? Thống kê $\lvert X \rvert$ có đầy đủ không?
2. Chứng minh của @thm:smod-bahadur dùng việc $T$ là đủ ở đâu, và dùng việc $U$ là đủ ở đâu?
3. Với $n = 2$, hãy tìm $x_1 \le x_2$ từ $W_1 = 3$ và $W_2 = 5$ bằng đa thức $P$.
:::
