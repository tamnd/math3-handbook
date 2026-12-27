---
title: "Phép chiếu"
source: content/P7-mathematical-statistics/06-delta-method/04-dlth-projections.md
source_hash: "984e642d"
translator: agent
reviewed_by: ""
---

Nhiều thống kê gần với một tổng. Tổng nào là xấp xỉ tốt nhất, và khi nào xấp xỉ này đủ tốt để cho phân phối giới hạn?

## Tổng tốt nhất

Cho $X_1, \ldots, X_n$ độc lập, không nhất thiết có cùng phân phối. Gọi $\mathcal{S}$ là tập mọi tổng $\sum_i g_i(X_i)$ với $g_i$ đo được và $E g_i(X_i)^2 < \infty$. Với một thống kê $T = T(X_1, \ldots, X_n)$ có $E T^2 < \infty$, đặt
$$ \hat T = \sum_{i=1}^n E(T \mid X_i) - (n - 1) E T . $$ {#eq:dlth-projection}
Tổng này là **phép chiếu Hájek** của $T$.

::: theorem thm:dlth-hajek-projection (Phép chiếu Hájek) {lean="none: không có trong Mathlib"}
1. Với mỗi $S \in \mathcal{S}$, ta có $E (T - \hat T) S = 0$. Vậy, hầu chắc chắn, $\hat T$ là phần tử duy nhất của $\mathcal{S}$ có khoảng cách $E(T - S)^2$ nhỏ nhất. Hơn nữa, $E \hat T = E T$ và
$$ \operatorname{Var} T = \operatorname{Var} \hat T + \operatorname{Var}(T - \hat T) . $$ {#eq:dlth-pythagoras}
2. Với mỗi $n$, cho $T_n$ là một thống kê của $n$ biến độc lập với $0 < \operatorname{Var} T_n < \infty$. Nếu $\operatorname{Var} \hat T_n / \operatorname{Var} T_n \to 1$, thì hiệu của $(T_n - E T_n)/\operatorname{sd} T_n$ và $(\hat T_n - E T_n)/\operatorname{sd} \hat T_n$ tiến tới $0$ trong $L^2$. Vậy nếu một trong hai biến này có một phân phối giới hạn, thì biến kia cũng có phân phối giới hạn đó.
:::

::: proof
1. Với $i \ne j$, các biến $X_i$ và $X_j$ độc lập, nên $E(E(T \mid X_i) \mid X_j) = E T$. Do đó $E(\hat T \mid X_j) = E(T \mid X_j) + (n - 1) E T - (n - 1) E T = E(T \mid X_j)$. Vậy $E(T - \hat T \mid X_j) = 0$ và $E (T - \hat T) g_j(X_j) = 0$ với mỗi $j$. Lấy tổng theo $j$, ta được khẳng định thứ nhất. Vì $\hat T - S \in \mathcal{S}$, ta được $E(T - S)^2 = E(T - \hat T)^2 + E(\hat T - S)^2$. Trường hợp $S$ là hằng số cho đẳng thức của các kỳ vọng và @eq:dlth-pythagoras.
2. Theo phần 1, $\operatorname{Cov}(T_n, \hat T_n) = \operatorname{Var} \hat T_n$. Vậy hiệu này có mômen bậc hai $2 - 2 \operatorname{sd} \hat T_n / \operatorname{sd} T_n \to 0$. Phần còn lại là quy tắc 3 của @lem:dlth-rules.
:::

Một câu hỏi về phân phối giới hạn bây giờ trở thành một câu hỏi về hai phương sai.

## Các thống kê U

Cho $h$ là một [[kernel-of-u-statistic|hạch]] đối xứng bậc $r$, và gọi $U_n$ là trung bình của $h$ trên mọi tập con gồm $r$ dữ liệu (@def:unbi-u-statistic). Đặt $\theta = E \, h(X_1, \ldots, X_r)$. Đặt $h_1(x) = E \, h(x, X_2, \ldots, X_r)$ và $\zeta_1 = \operatorname{Var} h_1(X_1)$. Dữ liệu cũng có thể là các vectơ; định nghĩa và các chứng minh vẫn giữ nguyên.

::: theorem thm:dlth-u-statistics (Phân phối giới hạn của một thống kê U) {lean="none: không có trong Mathlib"}
Cho $X_1, X_2, \ldots$ độc lập có cùng một phân phối, và cho $E \, h(X_1, \ldots, X_r)^2 < \infty$. Khi đó $U_n$ là tuyến tính tiệm cận với hàm $r (h_1 - \theta)$:
$$ \sqrt n \, (U_n - \theta) = \frac{r}{\sqrt n} \sum_{i=1}^n \big( h_1(X_i) - \theta \big) + o_P(1) \Rightarrow N(0, r^2 \zeta_1) . $$ {#eq:dlth-u-statistic}
Với $\zeta_1 = 0$, giới hạn là điểm $0$.
:::

::: proof
Chỉ số $i$ thuộc một tỉ lệ $\frac rn$ của các tập con. Kỳ vọng có điều kiện của giá trị của $h$ khi biết $X_i$ là $h_1(X_i)$ đối với các tập con này và là $\theta$ đối với các tập con khác. Vậy $E(U_n \mid X_i) = \theta + \frac rn (h_1(X_i) - \theta)$, và hình chiếu là $\hat U_n = \theta + \frac rn \sum_i ( h_1(X_i) - \theta )$ với $n \operatorname{Var} \hat U_n = r^2 \zeta_1$. Theo @thm:unbi-u-variance, $n \operatorname{Var} U_n \to r^2 \zeta_1$. Bây giờ @eq:dlth-pythagoras cho $n E (U_n - \hat U_n)^2 \to 0$. Vậy $\sqrt n \, (U_n - \hat U_n) = o_P(1)$, và định lý giới hạn trung tâm áp dụng cho $\hat U_n$ cho ta phân phối giới hạn.
:::

::: example ex:dlth-signed-pairs (Hạch của Wilcoxon)
Cho phân phối có một mật độ đối xứng quanh $0$, và đặt $h(x, y) = \mathbf{1}\{x + y > 0\}$. Khi đó $\theta = \frac12$, và trong @ex:unbi-u-variance ta đã tìm được $h_1 = F$ và $\zeta_1 = \frac1{12}$. Vậy $\sqrt n \, (U_n - \frac12) \Rightarrow N(0, \frac13)$ với mỗi phân phối như vậy. Từ đó ta có một kiểm định cho tính đối xứng quanh $0$: bác bỏ nếu $\sqrt{3n} \, \lvert U_n - \frac12 \rvert > 1.96$. Ngay với $n = 15$, ta đã có $\operatorname{Var} \hat U_n / \operatorname{Var} U_n = \frac{2(n - 1)}{2n - 1} = 0.966$, nên hệ số tương quan của $U_n$ và $\hat U_n$ là $0.983$ (@fig:dlth-projection).
:::

::: figure fig:dlth-projection {fig=p7-dlth-projection width=0.62}
Thống kê $U_n$ của @ex:dlth-signed-pairs (trục đứng) và hình chiếu $\hat U_n$ của nó với $500$ mẫu cỡ $15$ từ $N(0, 1)$. Đường thẳng là $U_n = \hat U_n$.
:::

## Các hạch suy biến

Nếu $\zeta_1 = 0$, tốc độ $\sqrt n$ là quá chậm, như trong @thm:dlth-second-order. Với một phân phối có kỳ vọng $0$ và phương sai $1$, hạch $h(x, y) = xy$ có $h_1 = 0$. Ở đây $n U_n = \frac{n}{n - 1} ( n \bar X^2 - P_n x^2 ) \Rightarrow Z^2 - 1$ với $Z$ chuẩn tắc. Trong trường hợp tổng quát, đặt $h_2(x, y) = E \, h(x, y, X_3, \ldots, X_r)$, và gọi $\lambda_j$ là các trị riêng của ánh xạ $g \mapsto E \big( h_2(x, X) - \theta \big) g(X)$ trên $L^2(P)$. Nếu $\zeta_1 = 0$, thì $n (U_n - \theta) \Rightarrow \binom r2 \sum_j \lambda_j (Z_j^2 - 1)$ với các $Z_j$ độc lập và chuẩn tắc. Ta phát biểu kết quả này mà không chứng minh; xem Chương 12 của [@vandervaart1998]. @exr:dlth-degenerate chứng minh kết quả này khi $r = 2$ và có hữu hạn trị riêng.

::: check chk:dlth-projections
1. Tìm hình chiếu của $X_1 X_2$ với hai biến độc lập có các kỳ vọng $\mu_1$ và $\mu_2$.
2. Đặt $T = \max(X_1, X_2)$ với hai biến độc lập có phân phối đều trên $(0, 1)$. Chỉ ra rằng $E(T \mid X_1) = \frac12 (1 + X_1^2)$.
3. Hình chiếu $\hat U_n$ chứa những đại lượng chưa biết nào?
:::
