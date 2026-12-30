---
title: "Lấy điều kiện và số ngẫu nhiên chung"
source: content/C13-monte-carlo-methods/03-variance-reduction/07-vred-conditional.md
source_hash: "5c1aa66c"
translator: agent
reviewed_by: ""
---

Mục này có hai phương pháp dùng cấu trúc của mô hình chứ không dùng hình dạng của $f$. Phương pháp thứ nhất thay một đại lượng ngẫu nhiên bằng [[conditional-expectation|kỳ vọng có điều kiện]] của nó, khi ta tính được kỳ vọng đó. Phương pháp thứ hai dùng cùng các số ngẫu nhiên cho hai giá trị ước lượng mà ta muốn biết hiệu của chúng.

## Monte Carlo có điều kiện

::: definition def:vred-conditional-monte-carlo (Monte Carlo có điều kiện) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Cho $Y \in L^2$ với $\theta = \mathbb{E} Y$, và cho $W$ là một phần tử ngẫu nhiên sao cho $\mathbb{E}[Y \mid W] = \psi(W)$ với một hàm Borel $\psi$ mà ta tính được. Cho $W_1, \dots, W_n$ là các bản sao độc lập của $W$. Ước lượng $\frac{1}{n} \sum_{i=1}^{n} \psi(W_i)$ là **Monte Carlo có điều kiện**.
:::

Ước lượng này không chệch, vì $\mathbb{E}\psi(W) = \mathbb{E}\,\mathbb{E}[Y \mid W] = \theta$ theo quy tắc tháp (@thm:cexp-properties).

::: proposition prop:vred-conditional (Lấy điều kiện làm giảm phương sai) {lean="none: Mathlib has the conditional expectation MeasureTheory.condExp, but not this inequality by name"}
Cho $Y \in L^2$ và cho $\mathcal{G}$ là một σ-đại số con. Khi đó

$$ \operatorname{Var} Y = \mathbb{E}\big( Y - \mathbb{E}[Y \mid \mathcal{G}] \big)^2 + \operatorname{Var} \mathbb{E}[Y \mid \mathcal{G}] \ge \operatorname{Var} \mathbb{E}[Y \mid \mathcal{G}] . $$
:::

::: proof
Áp dụng @prop:cexp-best-predictor với $X = Y$ và hằng số $Z = \theta$, là một biến $\mathcal{G}$-đo được. Vế trái là $\mathbb{E}(Y - \theta)^2 = \operatorname{Var} Y$. Số hạng cuối là $\mathbb{E}(\mathbb{E}[Y \mid \mathcal{G}] - \theta)^2$, và nó bằng $\operatorname{Var} \mathbb{E}[Y \mid \mathcal{G}]$ vì $\mathbb{E}\,\mathbb{E}[Y \mid \mathcal{G}] = \theta$.
:::

Đây là công thức phương sai toàn phần ở dạng tổng quát. P1 chứng minh nó trong trường hợp rời rạc và trường hợp có mật độ (@thm:total-variance). Phần lợi của việc lấy điều kiện là phương sai có điều kiện trung bình $\mathbb{E}(Y - \mathbb{E}[Y \mid \mathcal{G}])^2$, tức là phần tính ngẫu nhiên mà việc tính $\psi$ loại bỏ. Cái giá là chi phí tính $\psi$.

*Tổng của hai biến mũ.* Cho $X$ và $Y'$ độc lập, cùng có [[exponential-distribution|phân phối mũ]] với cường độ 1, và đặt $p = \mathbb{P}(X + Y' > t)$. Tổng có phân phối gamma với tham số hình dạng 2, và $p = (1 + t)e^{-t}$. Ước lượng thô lấy trung bình của $\mathbf{1}\{X + Y' > t\}$. Thay vào đó, ta lấy điều kiện theo $X$:

$$ \psi(x) = \mathbb{P}(Y' > t - x) = \min\big(1, e^{-(t - x)}\big) . $$

Để thấy rằng $\mathbb{E}[\mathbf{1}\{X + Y' > t\} \mid X] = \psi(X)$, cho $B$ là một tập Borel. Theo @prop:indep-product-law, cặp này có phân phối tích, và định lý Fubini (@thm:fub-fubini) cho $\mathbb{E}[\mathbf{1}\{X + Y' > t\}\mathbf{1}_B(X)] = \int_B \psi(x)\,\mathbb{P}_X(dx) = \mathbb{E}[\psi(X)\mathbf{1}_B(X)]$. Đây chính là tính chất định nghĩa của kỳ vọng có điều kiện theo $X$.

Phương sai của $\psi(X)$ là $\mathbb{E}\psi(X)^2 - p^2 = 2e^{-t} - e^{-2t} - p^2$, còn phương sai thô là $p(1 - p)$. Với $t = 5$, ta có $p = 0.040428$, phương sai thô là $0.038793$, và phương sai có điều kiện là $0.011796$, tức là hệ số lợi bằng 3.29. Chương trình chạy $10^6$ giá trị ước lượng có điều kiện với hạt giống $(13, 5)$, với trung bình $0.04045 \pm 0.00011$ và phương sai mẫu $0.01182 \pm 0.00009$. Với $t = 10$, hệ số lợi là 5.51. Ở đây việc lấy điều kiện giúp nhiều hơn với các biến cố hiếm hơn, nhưng nó không giải quyết được chi phí của các biến cố hiếm; Chương 4 làm việc đó.

## Số ngẫu nhiên chung

Ta thường muốn tìm một hiệu $\mathbb{E} f(U) - \mathbb{E} g(U)$: sự thay đổi của một giá khi giá thực hiện thay đổi, hoặc phần lợi của một thiết kế so với một thiết kế khác. Hai lần chạy độc lập cho phương sai $(\operatorname{Var} f + \operatorname{Var} g)/n$. Một lần chạy đưa cùng các $U_i$ vào cả hai hàm thường tốt hơn rất nhiều.

::: definition def:vred-common-random-numbers (Số ngẫu nhiên chung) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Cho $U_1, \dots, U_n$ độc lập và đều trên $[0, 1]^d$, và cho $f, g \in L^2[0, 1]^d$. Ước lượng $\frac{1}{n}\sum_{i=1}^{n} (f(U_i) - g(U_i))$ của $\mathbb{E} f(U) - \mathbb{E} g(U)$ dùng **số ngẫu nhiên chung**.
:::

::: proposition prop:vred-common-random-numbers (Số ngẫu nhiên chung cho các hàm đơn điệu) {lean="none: not in Mathlib"}
Cho $f, g : (0, 1)^d \to \mathbb{R}$ là các hàm Borel, bình phương khả tích và không giảm theo từng tọa độ. Cho $U$ và $U'$ độc lập và đều trên $(0, 1)^d$. Khi đó

$$ \operatorname{Var}(f(U) - g(U)) \le \operatorname{Var}(f(U) - g(U')) = \operatorname{Var} f(U) + \operatorname{Var} g(U) . $$
:::

::: proof
Theo @prop:jd-covariance-rules, $\operatorname{Var}(f(U) - g(U)) = \operatorname{Var} f(U) + \operatorname{Var} g(U) - 2\operatorname{Cov}(f(U), g(U))$. Với $f$ và $g$ bị chặn, được mở rộng lên $\mathbb{R}^d$ như trong chứng minh của @thm:vred-antithetic-monotone, @lem:vred-monotone-correlation cho $\operatorname{Cov}(f(U), g(U)) \ge 0$. Với $f$ và $g$ bình phương khả tích, các phép cắt cụt $f_M$ và $g_M$ có hiệp phương sai không âm và hội tụ trong $L^2$, nên giới hạn cũng $\ge 0$. Với $U$ và $U'$ độc lập, hiệp phương sai của $f(U)$ và $g(U')$ bằng 0, và $g(U')$ có cùng phân phối với $g(U)$.
:::

Kết quả vẫn đúng khi $f$ và $g$ cùng không tăng theo một số tọa độ. Điều kiện là chúng thay đổi theo cùng một hướng.

*Hai quyền chọn mua.* Cho $f$ và $g$ là các khoản chi trả đã chiết khấu của các quyền chọn mua của @sec:vred-control với các giá thực hiện $K = 100$ và $K = 105$, xem như các hàm của $u$ qua $Z = \Phi^{-1}(u)$. Cả hai hàm đều không giảm theo $u$. Chương trình tính bằng công thức Simpson:

$$ \begin{aligned} \mathbb{E} f - \mathbb{E} g &= 2.4292 , & \operatorname{Var} f &= 216.661 , & \operatorname{Var} g &= 174.044 , \\ \operatorname{Cov}(f, g) &= 192.709 , & \operatorname{Var}(f - g) &= 5.286 . \end{aligned} $$

Với các lần chạy độc lập, phương sai cho mỗi cặp giá trị là $216.661 + 174.044 = 390.705$. Với số ngẫu nhiên chung, nó là $5.286$, tức là hệ số lợi bằng 73.9. Hai khoản chi trả chỉ khác nhau khi $S_T > 100$, và khi đó chúng khác nhau không quá 5.

::: check chk:vred-conditional

1. Trong ví dụ với hai biến mũ, vì sao việc lấy điều kiện theo $X + Y'$ không thể giúp gì?
2. Cho $f(u) = u$ và $g(u) = 1 - u$. Hãy so sánh phương sai của $f(U) - g(U)$ với số ngẫu nhiên chung và với các số độc lập. Điều kiện nào của mệnh đề không thỏa?
3. Monte Carlo có điều kiện có thể tệ hơn Monte Carlo thô với cùng số mẫu không? Với cùng chi phí thì sao?
:::
