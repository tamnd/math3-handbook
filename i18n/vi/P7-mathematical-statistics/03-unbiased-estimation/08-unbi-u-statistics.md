---
title: "Các thống kê U"
source: content/P7-mathematical-statistics/03-unbiased-estimation/08-unbi-u-statistics.md
source_hash: "8825c1e2"
translator: agent
reviewed_by: ""
---

Bây giờ ta chỉ biết rằng phân phối $P$ của dữ liệu có một mật độ. Một số đại lượng $\psi(P)$ vẫn có ước lượng không chệch tốt nhất.

## Một trung bình trên các tập con

::: definition def:unbi-u-statistic (Thống kê U)
Cho $h \colon \mathbb{R}^r \to \mathbb{R}$ đo được và đối xứng theo $r$ đối số của nó, và cho $n \ge r$. **Thống kê U** với hạch $h$ cho dữ liệu $X_1, \ldots, X_n$ là trung bình của $h$ trên mọi tập con có $r$ phần tử,
$$ U_n = \binom nr^{-1} \sum_{1 \le i_1 < \cdots < i_r \le n} h(X_{i_1}, \ldots, X_{i_r}) . $$ {#eq:unbi-u-statistic}
Trong vai trò này $h$ là **hạch của thống kê U**.
:::

Nếu các $X_i$ độc lập có phân phối $P$, và $\psi(P) = E_P h(X_1, \ldots, X_r)$ tồn tại, thì $E_P U_n = \psi(P)$. Hoeffding nghiên cứu các thống kê này vào năm 1948 [@hoeffding1948].

- Hạch $h(x) = x$ cho trung bình mẫu.
- Hạch $\frac12 (x - y)^2$ cho phương sai mẫu $S^2$, vì $\sum_{i < j} (X_i - X_j)^2 = n \sum_i (X_i - \bar X)^2$.
- Hạch $\lvert x - y \rvert$ cho độ sai khác trung bình của Corrado Gini. Với $2, 3, 5, 8, 12$, nó là $\frac{50}{10} = 5$.
- Hạch $\mathbf{1}\{x + y > 0\}$ ước lượng $P(X_1 + X_2 > 0)$. Cho phân phối có một mật độ. Khi đó [[wilcoxon-signed-rank-test|thống kê hạng có dấu]] $W^+$ của Wilcoxon hầu chắc chắn là số các cặp $i \le j$ với $X_i + X_j > 0$. Ta đếm mỗi cặp tại phần tử có giá trị tuyệt đối lớn hơn, và phần tử này phải dương. Vậy $W^+ = \binom n2 U_n + \lvert \{i : X_i > 0\} \rvert$.

::: theorem thm:unbi-u-best (Các thống kê U là không chệch tốt nhất) {lean="none: Mathlib không có thống kê đầy đủ"}
Cho $\mathcal{P}$ là một tập các phân phối trên $\mathbb{R}$ có mật độ đối với độ đo Lebesgue. Cho $\mathcal{P}$ chứa mọi phân phối $Q_\eta$ của @eq:smod-power-family với cỡ mẫu $n$. Cho $h$ là một hạch đối xứng với $E_P h(X_1, \ldots, X_r)^2 < \infty$ với mọi $P \in \mathcal{P}$. Khi đó $U_n$ là ước lượng không chệch tốt nhất của $\psi(P) = E_P h$ với một mẫu cỡ $n$ từ một $P \in \mathcal{P}$ chưa biết.
:::

::: proof
Thống kê $U_n$ là một hàm đối xứng của dữ liệu, nên nó là một hàm đo được của mẫu đã sắp xếp. Nó không chệch, và phương sai của nó hữu hạn dưới mỗi $P \in \mathcal{P}$. Mẫu đã sắp xếp là đủ và đầy đủ cho $\mathcal{P}$ theo @thm:smod-order-complete. Vậy @thm:unbi-convex-loss, với tổn thất bình phương, cho khẳng định.
:::

Nếu $\lvert h(x) \rvert \le C (1 + \lvert x_1 \rvert^q + \cdots + \lvert x_r \rvert^q)$, thì mọi phân phối $Q_\eta$ thỏa mãn điều kiện, vì mật độ của chúng giảm nhanh hơn mọi lũy thừa. Vậy $\mathcal{P}$ có thể là tập mọi phân phối có mật độ và có mômen cấp $2q$ hữu hạn.

## Phương sai

Với $1 \le c \le r$, đặt $h_c(x_1, \ldots, x_c) = E \, h(x_1, \ldots, x_c, X_{c + 1}, \ldots, X_r)$, trung bình của hạch khi $c$ đối số đã biết. Đặt $\zeta_c = \operatorname{Var} h_c(X_1, \ldots, X_c)$.

::: theorem thm:unbi-u-variance (Công thức Hoeffding) {lean="none: Mathlib không có thống kê U"}
Cho $X_1, \ldots, X_n$ độc lập có cùng phân phối, và cho $E \, h(X_1, \ldots, X_r)^2 < \infty$. Khi đó
$$ \operatorname{Var} U_n = \binom nr^{-1} \sum_{c=1}^r \binom rc \binom{n - r}{r - c} \zeta_c . $$ {#eq:unbi-u-variance}
Khi $n \to \infty$, ta có $n \operatorname{Var} U_n \to r^2 \zeta_1$. Nếu $\zeta_1 = 0$, thì $n^2 \operatorname{Var} U_n \to \frac12 r^2 (r - 1)^2 \zeta_2$ với $r \ge 2$.
:::

::: proof
Theo @thm:fub-fubini, $h_c$ xác định hầu khắp nơi, và $h_c(X_1, \ldots, X_c)$ là kỳ vọng có điều kiện của $h(X_1, \ldots, X_r)$ khi biết $X_1, \ldots, X_c$. Vậy $\zeta_c \le \zeta_r < \infty$.

Với một tập $A$ gồm $r$ chỉ số, viết $h(X_A)$. Cho $A$ và $B$ có $c$ chỉ số chung. Khi biết $c$ biến chung đó, $h(X_A)$ và $h(X_B)$ độc lập với cùng một kỳ vọng có điều kiện $h_c$. Vậy $E \, h(X_A) h(X_B) = E \, h_c^2$, và hiệp phương sai là $\zeta_c$. Với $c = 0$, nó là $0$. Có $\binom nr$ cách chọn $A$, rồi có $\binom rc \binom{n - r}{r - c}$ cách chọn $B$ với $\lvert A \cap B \rvert = c$. Tổng của mọi hiệp phương sai, chia cho $\binom nr^2$, là @eq:unbi-u-variance.

Với $r$ và $c$ cố định, ta có $n^c \binom{n - r}{r - c} / \binom nr \to \frac{r!}{(r - c)!}$. Vậy số hạng thứ nhất nhân với $n$ tiến đến $r^2 \zeta_1$, và số hạng thứ hai nhân với $n^2$ tiến đến $\binom r2 \, r (r - 1) \zeta_2$. Các số hạng khác nhỏ hơn.
:::

::: example ex:unbi-u-variance (Hai hạch)
*Phương sai mẫu.* Cho $X$ có trung bình $0$, phương sai $\sigma^2$ và mômen cấp bốn $\mu_4$. Khi đó $h_1(x) = \frac12 (x^2 + \sigma^2)$, nên $\zeta_1 = \frac14 (\mu_4 - \sigma^4)$. Ta cũng có $\zeta_2 = \frac14 (2 \mu_4 + 6 \sigma^4) - \sigma^4 = \frac12 (\mu_4 + \sigma^4)$. Do đó
$$ \operatorname{Var} S^2 = \frac{4(n - 2) \zeta_1 + 2 \zeta_2}{n(n - 1)} = \frac1n \Big( \mu_4 - \frac{n - 3}{n - 1} \sigma^4 \Big) . $$ {#eq:unbi-variance-of-variance}
Với một phân phối chuẩn, $\mu_4 = 3 \sigma^4$, và phương sai này là $\frac{2 \sigma^4}{n - 1}$. Nếu $X = \pm 1$, mỗi giá trị với xác suất $\frac12$, thì $\mu_4 = \sigma^4 = 1$. Vậy $\zeta_1 = 0$, và phương sai chỉ là $\frac{2}{n(n - 1)}$.

*Hạch của Wilcoxon.* Cho phân phối có một mật độ đối xứng qua $0$, với hàm phân phối $F$. Khi đó $h_1(x) = P(X_2 > -x) = F(x)$. Biến $F(X_1)$ có phân phối đều trên $(0, 1)$, nên $\zeta_1 = \frac{1}{12}$. Hàm chỉ thị có $\zeta_2 = \frac14$. Vậy $\operatorname{Var} U_n = \frac{2n - 1}{6n(n - 1)}$ với mọi phân phối như vậy, và $n \operatorname{Var} U_n \to \frac13$.
:::

Nếu $\zeta_1 > 0$, phân phối của $U_n$ gần với phân phối chuẩn khi $n$ lớn (Mục 6.4). Trường hợp $\zeta_1 = 0$ được gọi là suy biến, và phân phối giới hạn là một phân phối khác.

::: check chk:unbi-u-statistics
1. Viết $\binom n2^{-1} \sum_{i < j} X_i X_j$ thành một hàm của $\bar X$ và $S^2$. Nó ước lượng đại lượng nào? Khi nào $\zeta_1 = 0$?
2. Hạch nào cho một ước lượng không chệch của $F(t)$ với một $t$ cố định? Tính phương sai của nó bằng @eq:unbi-u-variance.
3. Ba giá trị là $-1, 2, 4$. Tính thống kê hạng có dấu $W^+$ theo hạng và theo các cặp.
:::
