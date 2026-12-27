---
title: "Phân vị"
source: content/P7-mathematical-statistics/06-delta-method/03-dlth-quantiles.md
source_hash: "56b9a8c2"
translator: agent
reviewed_by: ""
---

Một phân vị mẫu không phải là một hàm của một số hữu hạn các trung bình, nhưng vẫn gần như là một trung bình. Gọi $F_n(x) = P_n \mathbf{1}\{X \le x\}$ là hàm phân phối thực nghiệm.

Với $0 < p < 1$, phân vị mẫu là $\hat q = \inf \{ x : F_n(x) \ge p \}$, tức giá trị có hạng $\lceil np \rceil$ trong mẫu đã sắp xếp. Vậy $\hat q \le x$ khi và chỉ khi $F_n(x) \ge p$. Cho $F(q) = p$. Gần $q$, hàm $F_n$ gần như có hệ số góc $f(q) = F'(q)$. Nếu $F_n(q)$ nhỏ hơn $p$ một lượng $p - F_n(q)$, ta phải đi sang phải một đoạn xấp xỉ bằng lượng này chia cho $f(q)$ (@fig:dlth-quantile-expansion).

::: theorem thm:dlth-bahadur (Biểu diễn Bahadur) {lean="none: không có trong Mathlib"}
Cho $X_1, X_2, \ldots$ độc lập có hàm phân phối $F$. Cho $F(q) = p$ với $0 < p < 1$, và giả sử $F$ có đạo hàm $f(q) > 0$ tại điểm $q$. Cho $p_n \in (0, 1)$ với $\sqrt n \, (p_n - p) \to 0$, và đặt $\hat q_n = \inf \{ x : F_n(x) \ge p_n \}$. Khi đó
$$ \hat q_n = q + \frac{p - F_n(q)}{f(q)} + o_P \big( n^{-1/2} \big) . $$ {#eq:dlth-bahadur}
:::

::: proof
Đặt $A_n = \sqrt n \, (\hat q_n - q)$ và $B_n = \sqrt n \, (p - F_n(q))/f(q)$. Với $t$ thực, đặt $q_t = q + t/\sqrt n$, $Z_n(t) = \sqrt n \, (F(q_t) - F_n(q_t))/f(q)$ và $t_n = \sqrt n \, (F(q_t) - p_n)/f(q)$. Khi đó $A_n \le t$ khi và chỉ khi $F_n(q_t) \ge p_n$, tức là khi và chỉ khi $Z_n(t) \le t_n$. Đạo hàm tại $q$ cho $t_n \to t$.

*Một giá trị của $t$.* Hiệu $f(q) \, (B_n - Z_n(t))/\sqrt n$ là trung bình của $n$ số hạng độc lập $\pm(\mathbf{1}\{X_i \in J\} - P(X_i \in J))$, trong đó $J$ là khoảng giữa $q$ và $q_t$. Vậy $B_n - Z_n(t)$ có kỳ vọng $0$ và có phương sai không vượt quá $\lvert F(q_t) - F(q) \rvert/f(q)^2 \to 0$. Do đó $B_n - Z_n(t) = o_P(1)$. Với mỗi $\varepsilon > 0$, ta suy ra
$$ \begin{aligned} P(A_n \le t , \; B_n \ge t + \varepsilon) &\le P(B_n - Z_n(t) \ge t + \varepsilon - t_n) \to 0 , \\ P(A_n \ge t + \varepsilon , \; B_n \le t) &\to 0 . \end{aligned} $$ {#eq:dlth-ghosh}
Đối với dòng thứ hai, đặt $s = t + \frac\varepsilon2$. Biến cố này là tập con của $\{ Z_n(s) > s_n , \; B_n \le t \}$, và $s_n - t \to \frac\varepsilon2$.

*Mọi giá trị.* Dãy $B_n$ hội tụ theo phân phối, nên $B_n = O_P(1)$. Cho $\eta > 0$, và cho $M$ là một bội của $\varepsilon$ sao cho $P(\lvert B_n \rvert \ge M) \le \eta$ với mọi $n$. Giả sử $\lvert B_n \rvert < M$ và $\lvert A_n - B_n \rvert > 2 \varepsilon$. Lấy số nguyên $j$ sao cho $j \varepsilon \le B_n < (j + 1) \varepsilon$. Khi đó $A_n \ge (j + 2) \varepsilon$ hoặc $A_n \le (j - 1) \varepsilon$. Đây là một trong hữu hạn biến cố có dạng @eq:dlth-ghosh. Vậy $\limsup P(\lvert A_n - B_n \rvert > 2 \varepsilon) \le \eta$, với mỗi $\eta > 0$.
:::

Đây là **biểu diễn Bahadur** của phân vị mẫu. Sai số $o_P(n^{-1/2})$, chỉ dựa vào đạo hàm tại một điểm, là kết quả của J. K. Ghosh [@ghosh1971]. Bahadur dùng các điều kiện mạnh hơn: $F$ có đạo hàm cấp hai bị chặn gần $q$, và $f(q) > 0$. Khi đó, với xác suất $1$, sai số trong @eq:dlth-bahadur nhiều nhất có cấp $n^{-3/4}$ nhân với một lũy thừa của $\ln n$ [@bahadur1966]. Ta phát biểu tốc độ này mà không chứng minh.

Vì $p_n$ được chọn tự do, định lý bao gồm mọi định nghĩa thông thường của phân vị mẫu. Khi $n$ chẵn, hai giá trị ở giữa có cùng một khai triển, nên trung bình của chúng, tức trung vị thông thường, cũng có khai triển này.

::: figure fig:dlth-quantile-expansion {fig=p7-dlth-quantile-expansion width=0.85}
Hàm phân phối thực nghiệm (các bậc thang) của $40$ giá trị từ $N(0, 1)$ gần tứ phân vị $q = 0.6745$, và hàm phân phối $\Phi$ (đường cong mảnh). Đường nét đứt xuất phát từ điểm $(q, F_n(q))$ và có hệ số góc $f(q)$. Đường này đạt độ cao $p = 0.75$ ở gần phân vị mẫu $\hat q$.
:::

::: corollary cor:dlth-quantiles (Nhiều phân vị) {lean="none: không có trong Mathlib"}
Cho $0 < p_1 < \cdots < p_m < 1$, cho $F(q_i) = p_i$, và giả sử $F$ có đạo hàm $f(q_i) > 0$ tại mỗi $q_i$. Khi đó vectơ có các phần tử $\sqrt n \, (\hat q_i - q_i)$ hội tụ theo phân phối tới $N(0, C)$ với
$$ C_{ij} = \frac{p_i (1 - p_j)}{f(q_i) f(q_j)} \qquad \text{với } i \le j . $$ {#eq:dlth-quantile-covariance}
:::

::: proof
Theo @eq:dlth-bahadur, vectơ này là tuyến tính tiệm cận với các hàm $g_i(x) = (p_i - \mathbf{1}\{x \le q_i\})/f(q_i)$. Với $i \le j$, hiệp phương sai của hai hàm chỉ thị là $p_i - p_i p_j$.
:::

Với $m = 1$, hệ quả này chứng minh @prop:sdist-quantile-asymptotic, và chỉ cần đạo hàm tại một điểm $q$, không cần mật độ ở gần điểm đó.

::: example ex:dlth-quartiles (Khoảng tứ phân vị làm ước lượng của sigma)
Các tứ phân vị của $N(\mu, \sigma^2)$ là $\mu \pm 0.6745 \sigma$, nên khoảng tứ phân vị $\hat q_{3/4} - \hat q_{1/4}$ chia cho $1.349$ là một ước lượng của $\sigma$. Mật độ tại các tứ phân vị là $0.3178/\sigma$. Tính theo đơn vị $\sigma^2/0.3178^2$, mỗi giới hạn trong hai giới hạn có phương sai $\frac{3}{16}$, và hiệp phương sai của chúng là $\frac{1}{16}$, theo @eq:dlth-quantile-covariance. Vậy hiệu có phương sai $\frac14$. Sau khi chia cho $1.349^2$, ta được $1.360 \, \sigma^2$.

Đối với độ lệch chuẩn mẫu $S$, phương sai của giới hạn là $\frac12 \sigma^2$, theo @thm:dlth-delta và $\operatorname{Var} (X - \mu)^2 = 2 \sigma^4$. Tỉ số của hai phương sai là $0.368$. Vậy khoảng tứ phân vị của $n$ giá trị chuẩn tốt ngang với $S$ tính từ khoảng $0.37 n$ giá trị. Bù lại, nếu số giá trị sai ít hơn một phần tư dữ liệu, chúng không thể đẩy khoảng tứ phân vị ra vô cùng.
:::

::: check chk:dlth-quantiles
1. Tìm phương sai của phân phối giới hạn của $\sqrt n \, \hat q$ đối với trung vị của phân phối đều trên $(0, 1)$.
2. Cho $F(x) = \frac12$ với mọi $x$ trong $[1, 2]$. Vì sao khi đó trung vị mẫu không có giới hạn theo xác suất?
3. Bước nào của chứng minh cần $f(q) > 0$?
:::
