---
title: "Thống kê đủ cực tiểu"
source: content/P7-mathematical-statistics/01-models-sufficiency/04-smod-minimal.md
source_hash: "c77df2b9"
translator: agent
reviewed_by: ""
---

Trong mô hình Poisson, tổng $S$ và cặp $(S, X_1)$ đều là đủ, và cặp này chứa một phần không ai cần đến. Ta tìm một thống kê đủ là hàm của mọi thống kê đủ khác.

::: definition def:smod-minimal (Thống kê đủ cực tiểu)
Cho $S$ là một thống kê đủ nhận giá trị trong $\mathbb{R}^k$ hoặc trong không gian $\mathbb{R}^\mathbb{N}$ các dãy, với σ-đại số sinh bởi các tọa độ. Nó là một **thống kê đủ cực tiểu** nếu với mọi thống kê đủ $T$ có một ánh xạ đo được $H$ với $S = H(T)$ ở ngoài một tập không đáng kể đối với mô hình.
:::

Hai thống kê đủ cực tiểu là hàm của nhau, sai khác một tập không đáng kể.

## Tỉ số của các mật độ

::: theorem thm:smod-minimal-ratio (Các tỉ số là cực tiểu) {lean="none: Mathlib không có thống kê đủ"}
Cho $\mathcal{X}$ là một tập con Borel của $\mathbb{R}^m$.

1. Cho $P_1, P_2, \ldots$ là các độ đo xác suất trên $\mathcal{X}$, và đặt $P^* = \sum_j 2^{-j} P_j$. Dãy $S = \big( \frac{dP_1}{dP^*}, \frac{dP_2}{dP^*}, \ldots \big)$ là một thống kê đủ cực tiểu cho mô hình $\{P_1, P_2, \ldots\}$.
2. Cho $\{P_\theta : \theta \in \Theta\}$ là một mô hình bị trội trên $\mathcal{X}$, và cho $\Theta_0 \subseteq \Theta$ sao cho $\{P_\theta : \theta \in \Theta_0\}$ có cùng các tập không đáng kể với toàn bộ mô hình. Nếu $T$ là đủ cho toàn bộ mô hình và đủ cực tiểu cho họ con của $\Theta_0$, thì $T$ là đủ cực tiểu cho toàn bộ mô hình.
:::

::: proof
1. Thống kê $S$ là một ánh xạ vào $\mathbb{R}^\mathbb{N}$ có các tọa độ đo được, nên nó đo được. Mỗi $\frac{dP_j}{dP^*}$ là một tọa độ của $S$, do đó là một hàm đo được của $S$, và $S$ là đủ theo @lem:smod-star. Cho $T$ là đủ. Cũng theo bổ đề đó, có các hàm đo được $g_j$ với $\frac{dP_j}{dP^*} = g_j(T)$ ở ngoài một tập $P^*$-không đáng kể $N_j$. Đặt $H = (g_1, g_2, \ldots)$. Khi đó $S = H(T)$ ở ngoài $\bigcup_j N_j$, một tập không đáng kể đối với $P^*$ và do đó đối với mọi $P_j$.

2. Cho $T'$ là đủ cho toàn bộ mô hình. Hạch của nó cũng dùng được cho họ con, nên $T'$ là đủ ở đó. Do đó $T = H(T')$ ở ngoài một tập $N$ không đáng kể đối với họ con. Theo giả thiết, $N$ không đáng kể đối với toàn bộ mô hình.
:::

Một họ hữu hạn là trường hợp mà các phần tử của dãy lặp lại.

::: corollary cor:smod-ratio-test (Một tiêu chuẩn cho tính cực tiểu) {lean="none: Mathlib không có thống kê đủ"}
Cho $T$ là đủ, nhận giá trị trong $\mathbb{R}^k$, cho một mô hình bị trội trên một tập con Borel của $\mathbb{R}^m$, và cho $\theta_1, \theta_2, \ldots$ là các tham số mà họ các phân phối tương ứng có cùng các tập không đáng kể với mô hình. Đặt $P^* = \sum_j 2^{-j} P_{\theta_j}$. Nếu $T$ là một hàm đo được của dãy $\big( \frac{dP_{\theta_j}}{dP^*} \big)_j$, sai khác một tập không đáng kể, thì $T$ là đủ cực tiểu. Nếu mọi phân phối của mô hình có cùng các tập không đáng kể, thì chỉ cần $T$ là một hàm đo được của hữu hạn tỉ số $p_{\theta_1}/p_{\theta_0}, \ldots, p_{\theta_J}/p_{\theta_0}$.
:::

::: proof
Gọi $S$ là dãy đó. Với một thống kê đủ $T'$, ta có $S = H(T')$ theo @thm:smod-minimal-ratio, nên $T = G(S) = G(H(T'))$ sai khác các tập không đáng kể. Với phần thứ hai, hãy dùng họ $P_{\theta_0}, \ldots, P_{\theta_J}$. Tỉ số $p_{\theta_j}/p_{\theta_0}$ là thương của các mật độ của $P_{\theta_j}$ và $P_{\theta_0}$ đối với $P^*$, và mật độ thứ hai dương ở ngoài một tập không đáng kể.
:::

::: example ex:smod-normal-curve (Họ $N(\theta, \theta^2)$)
Cho $X_1, \ldots, X_n$ là một mẫu từ $N(\theta, \theta^2)$ với $\theta > 0$ và $n \ge 2$. Khi đó
$$ \ln \frac{p_\theta(x)}{p_1(x)} = \Big( \frac1\theta - 1 \Big) \sum_i x_i - \frac12 \Big( \frac{1}{\theta^2} - 1 \Big) \sum_i x_i^2 - n \ln \theta . $$ {#eq:smod-normal-curve}
Vậy $T = \big( \sum_i X_i, \sum_i X_i^2 \big)$ là đủ. Với $\theta = \frac12$ và $\theta = \frac13$, các tỉ số cho hai số $\sum_i x_i - \frac32 \sum_i x_i^2$ và $2 \sum_i x_i - 4 \sum_i x_i^2$. Hệ phương trình tuyến tính này có định thức $-4 + 3 = -1$, nên nó xác định $T$. Theo @cor:smod-ratio-test, $T$ là cực tiểu: thống kê cực tiểu của họ một tham số này có hai thành phần.
:::

::: example ex:smod-interval-minimal (Giá trị nhỏ nhất và giá trị lớn nhất)
Trong @ex:smod-uniform-interval, gọi $\theta_1, \theta_2, \ldots$ là một cách liệt kê các số hữu tỉ. Với mỗi $x$ có $p_\theta(x) = 1$, khoảng mở $(x_{(n)} - \frac12, x_{(1)} + \frac12)$ chứa $\theta$, nên nó chứa một số hữu tỉ $\theta_j$, và $p_{\theta_j}(x) = 1$. Do đó một tập không đáng kể đối với mọi $P_{\theta_j}$ thì không đáng kể đối với mô hình. Các số $\theta_j$ có mật độ $\frac{dP_{\theta_j}}{dP^*}(x)$ dương là các điểm hữu tỉ của khoảng này, ở ngoài một tập không đáng kể. Cận trên đúng của chúng là $x_{(1)} + \frac12$ và cận dưới đúng của chúng là $x_{(n)} - \frac12$. Vậy $(X_{(1)}, X_{(n)})$ là một hàm đo được của dãy các mật độ, và nó là đủ cực tiểu.
:::

## Khi không thể rút ngắn mẫu đã sắp xếp

Với một số họ, ta chỉ có thể bỏ đi thứ tự. Chứng minh cần một ánh xạ ngược đo được.

::: lemma lem:smod-inverse (Một ánh xạ ngược đo được) {lean="none: Mathlib có kết quả mạnh hơn, MeasurableEmbedding của một đơn ánh liên tục trên một không gian Borel chuẩn"}
Cho $F \subseteq \mathbb{R}^n$ là đóng, và cho $e \colon F \to \mathbb{R}^d$ là một đơn ánh liên tục. Khi đó $e(F)$ là một tập Borel và ánh xạ ngược $e^{-1} \colon e(F) \to F$ đo được Borel.
:::

::: proof
Cho $C \subseteq F$ là đóng. Khi đó $C$ là hợp của các tập compact $C_i = \{x \in C : \lVert x \rVert \le i\}$, và $e(C) = \bigcup_i e(C_i)$ là hợp đếm được của các tập compact, do đó là tập Borel. Với $C = F$, đây là khẳng định thứ nhất. Nghịch ảnh của $C$ qua $e^{-1}$ là $e(C)$, và các tập đóng sinh ra các tập Borel của $F$.
:::

::: example ex:smod-cauchy (Phân phối Cauchy)
Cho mẫu lấy từ mật độ $\frac{1}{\pi (1 + (x - \theta)^2)}$ trên $\mathbb{R}$. Mẫu đã sắp xếp là đủ theo @ex:smod-ordered. Đặt
$$ q_x(\theta) = \prod_{i=1}^n \big( 1 + (x_i - \theta)^2 \big) , \qquad \frac{p_\theta(x)}{p_0(x)} = \frac{q_x(0)}{q_x(\theta)} . $$ {#eq:smod-cauchy}
Lấy $2n$ giá trị khác nhau $\theta_1, \ldots, \theta_{2n}$, tất cả khác $0$. Hàm $r(\theta) = q_x(\theta)/q_x(0)$ là một đa thức bậc $2n$ theo $\theta$ với $r(0) = 1$. Các giá trị của nó tại $2n$ điểm nữa được cho bởi $2n$ tỉ số, nên các tỉ số xác định $r$. Các nghiệm phức của $r$, kể cả bội, là $x_i + \mathrm{i}$ và $x_i - \mathrm{i}$ với $i = 1, \ldots, n$. Phần thực của chúng cho mẫu đã sắp xếp.

Vậy trên tập đóng $\{x_1 \le \cdots \le x_n\}$, ánh xạ từ mẫu đã sắp xếp đến $2n$ tỉ số là đơn ánh, và nó liên tục. Theo @lem:smod-inverse, mẫu đã sắp xếp là một hàm đo được của các tỉ số, và theo @cor:smod-ratio-test, nó là đủ cực tiểu.
:::

::: example ex:smod-logistic (Phân phối logistic)
Mật độ là $e^{-(x - \theta)} / (1 + e^{-(x - \theta)})^2$. Với $y_i = e^{-x_i}$ và $s = e^\theta$, tỉ số $p_\theta(x)/p_0(x)$ là $s^n \prod_i (1 + y_i)^2 / (1 + s y_i)^2$. Vậy các tỉ số với $n$ giá trị khác nhau $\theta \ne 0$ xác định đa thức $r(s) = \prod_i \frac{1 + s y_i}{1 + y_i}$ bậc $n$ với $r(1) = 1$, và các nghiệm $-1/y_i$ của nó. Như trước, mẫu đã sắp xếp là đủ cực tiểu.
:::

@fig:smod-ratio-shapes so sánh phân phối Cauchy với phân phối chuẩn.

::: figure fig:smod-ratio-shapes {fig=p7-smod-ratio-shapes width=0.95 panels=2}
Các hàm hợp lý của bốn mẫu cỡ $3$, mỗi hàm được chia cho giá trị lớn nhất của nó. Các mẫu là $(-2, 1, 4)$, $(4, -2, 1)$, $(0, 1, 2)$ và $(-1, 0, 4)$, và tất cả có trung bình $1$. (a) Với các phân phối $N(\theta, 1)$, cả bốn đường cong trùng nhau. (b) Với các phân phối Cauchy, chỉ hai đường cong đầu trùng nhau, và hai mẫu này có cùng các giá trị theo thứ tự khác nhau. Đường cong dày là của hai mẫu đầu, đường cong liền mảnh là của $(0, 1, 2)$ và đường cong nét đứt là của $(-1, 0, 4)$.
:::

::: pitfall pit:smod-one-number (Ngắn không có nghĩa là ít thành phần)
Số $J(X_{(1)}, \ldots, X_{(n)})$ từ @lem:smod-one-number là một số thực, và nó là đủ cực tiểu cho họ Cauchy. Vậy tính cực tiểu không nói gì về số thành phần.
:::

## Có một thống kê cực tiểu

::: proposition prop:smod-minimal-exists (Sự tồn tại) {lean="none: Mathlib không có thống kê đủ"}
Mọi mô hình bị trội trên một tập con Borel $\mathcal{X}$ của $\mathbb{R}^m$ có một thống kê đủ cực tiểu.
:::

::: proof
Cho $P^*$ như trong @lem:smod-halmos-savage, và đặt $f_\theta = \frac{dP_\theta}{dP^*}$. Trước hết, $L^1(P^*)$ có một tập trù mật đếm được. Gọi $\mathcal{C}$ là đại số đếm được mà các hộp có đỉnh hữu tỉ sinh ra trong $\mathcal{X}$. Các tập $A$ có thể xấp xỉ bởi các tập $C \in \mathcal{C}$, với $P^*(A \mathbin{\triangle} C)$ nhỏ tùy ý, tạo thành một σ-đại số, nên mọi tập Borel đều thuộc loại này. Theo @thm:lsp-dense, các hàm đơn giản là trù mật, và khi đó các tổ hợp với hệ số hữu tỉ của các hàm chỉ thị $\mathbf{1}_C$, $C \in \mathcal{C}$, cũng vậy.

Một tập con của một không gian mêtric có tập trù mật đếm được cũng có một tập trù mật đếm được. Vậy có một dãy $\theta_1, \theta_2, \ldots$ trong $\Theta$ sao cho mỗi $f_\theta$ là một giới hạn trong $L^1(P^*)$ của các phần tử của $(f_{\theta_j})$. Với mọi $N$ và $j$
$$ P_\theta(N) \le P_{\theta_j}(N) + \int \lvert f_\theta - f_{\theta_j} \rvert \, dP^* . $$ {#eq:smod-l1-null}
Nếu $N$ không đáng kể đối với mọi $P_{\theta_j}$ thì vế phải nhỏ tùy ý, nên $P_\theta(N) = 0$. Họ con có cùng các tập không đáng kể với mô hình.

Đặt $Q^* = \sum_j 2^{-j} P_{\theta_j}$, và gọi $S$ là dãy các mật độ $s_j = \frac{dP_{\theta_j}}{dQ^*}$. Theo phần 1 của @thm:smod-minimal-ratio, nó là đủ cực tiểu cho họ con. Với $\theta \in \Theta$, chọn các chỉ số với $f_{\theta_{j_i}} \to f_\theta$ trong $L^1(P^*)$. Theo quy tắc dây chuyền, $\int \lvert s_{j_i} - \frac{dP_\theta}{dQ^*} \rvert \, dQ^*$ là chính tích phân trong @eq:smod-l1-null, nên nó tiến đến $0$. Theo bất đẳng thức Markov, đây là hội tụ theo độ đo, và theo @prop:lsp-riesz-subsequence, một dãy con hội tụ $Q^*$-hầu chắc chắn. Giới hạn của nó là một hàm đo được của các tọa độ của $S$. Vậy $\frac{dP_\theta}{dQ^*} = g_\theta(S)$ $Q^*$-hầu chắc chắn, và $S$ là đủ cho toàn bộ mô hình theo @lem:smod-star với $Q^*$ thay cho $P^*$. Theo phần 2 của @thm:smod-minimal-ratio, nó là cực tiểu.
:::

::: check chk:smod-minimal
1. Với mười số đếm Poisson có trung bình $\lambda > 0$, hãy dùng các giá trị $\lambda = 1$ và $\lambda = 2$ để chứng minh rằng tổng là đủ cực tiểu.
2. Tổng $S$ và cặp $(S, X_1)$ là đủ trong mô hình Poisson. Tổng $S$ có phải là một hàm của cặp đó không? Cặp đó có phải là một hàm của $S$ không?
3. Bước nào trong chứng minh của @prop:smod-minimal-exists không đúng với mô hình của @ex:smod-not-dominated?
:::
