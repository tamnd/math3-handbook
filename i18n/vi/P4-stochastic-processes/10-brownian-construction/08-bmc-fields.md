---
title: Trường ngẫu nhiên và các quá trình khác
source: content/P4-stochastic-processes/10-brownian-construction/08-bmc-fields.md
source_hash: "77bc25ac"
translator: agent
reviewed_by: ""
---

Có thể thay thời gian bằng một điểm của một hình vuông hay một hình lập phương. Một họ $(X_t)$ có chỉ số $t \in [0, 1]^d$ thường được gọi là một trường ngẫu nhiên. Khi đó một quỹ đạo là một mặt ngẫu nhiên trên $[0, 1]^d$. Phép xâu chuỗi vẫn như cũ, nhưng một lưới có bước lưới $2^{-n}$ giờ có khoảng $2^{nd}$ bước, và điều kiện mômen phải trả giá cho tất cả các bước đó.

::: theorem thm:bmc-chentsov-fields (Định lý Kolmogorov-Chentsov trên hình lập phương) {lean="none: định lý Kolmogorov-Chentsov trên hình lập phương không có trong Mathlib"}
Cho $(X_t)_{t \in [0, 1]^d}$ là một họ các biến ngẫu nhiên thực, và giả sử có $\alpha, \beta, C > 0$ với
$$ \mathbb{E} \lvert X_t - X_s \rvert^\alpha \le C \lvert t - s \rvert^{d + \beta} \qquad \text{với mọi } s, t \in [0, 1]^d . $$ {#eq:bmc-field-moment}
Khi đó $X$ có một bản sửa đổi $\tilde X$ sao cho mọi quỹ đạo $t \mapsto \tilde X_t$ liên tục Hölder trên $[0, 1]^d$ với mỗi bậc $\gamma \in (0, \beta/\alpha)$.
:::

::: proof
Cho $D_n$ là tập các điểm của $[0, 1]^d$ có các tọa độ là bội của $2^{-n}$, và $D = \bigcup_n D_n$. Gọi hai điểm của $D_n$ là kề nhau nếu chúng chỉ khác nhau ở một tọa độ, và khác nhau một lượng $2^{-n}$. Có nhiều nhất $d (2^n + 1)^d \le d \, 2^{d(n+1)}$ cặp điểm kề nhau. Cho $M_n$ là giá trị lớn nhất của $\lvert X_u - X_v \rvert$ trên các cặp này. Như trong @eq:bmc-max-step,
$$ \mathbb{E}[M_n^\alpha] \le d \, 2^{d(n+1)} \cdot C \, 2^{-n(d + \beta)} = d \, 2^d C \, 2^{-n \beta} . $$
Vậy với $0 < \gamma < \beta/\alpha$, số $K = \sup_n 2^{n \gamma} M_n$ hữu hạn hầu chắc chắn, như trong @eq:bmc-steps.

*Xâu chuỗi.* Cho $K < \infty$, cho $s \ne t$ là các điểm của $D$, và cho $r = \max_i \lvert t_i - s_i \rvert$. Nếu $r < 1$, chọn $m \ge 0$ với $2^{-(m+1)} \le r < 2^{-m}$. Với $n \ge m$, cho $s_n \in D_n$ là điểm có các tọa độ là các tọa độ của $s$ làm tròn xuống bội của $2^{-n}$, và cho $t_n$ là điểm tương tự cho $t$. Mỗi tọa độ của $s_{n+1}$ bằng tọa độ tương ứng của $s_n$ hoặc lớn hơn nó $2^{-(n+1)}$. Thay đổi lần lượt từng tọa độ một. Ta được một chuỗi gồm nhiều nhất $d$ bước giữa các điểm kề nhau của $D_{n+1}$, và chuỗi nằm trong $[0, 1]^d$, nên $\lvert X_{s_{n+1}} - X_{s_n} \rvert \le d M_{n+1}$. Các tọa độ của $s_m$ và $t_m$ khác nhau nhiều nhất $2^{-m}$, vì $r < 2^{-m}$. Vậy $\lvert X_{t_m} - X_{s_m} \rvert \le d M_m$. Vì $s_n = s$ và $t_n = t$ với $n$ lớn,
$$ \lvert X_t - X_s \rvert \le d M_m + 2d \sum_{n > m} M_n \le \frac{2d K}{1 - 2^{-\gamma}} \, 2^{-m \gamma} \le \frac{2^{1 + \gamma} d K}{1 - 2^{-\gamma}} \, \lvert t - s \rvert^\gamma , $$
vì $2^{-m} \le 2r \le 2 \lvert t - s \rvert$. Nếu $r = 1$, đi qua trung điểm của $s$ và $t$, một điểm thuộc $D$.

*Bản sửa đổi.* Các Bước 3 và 4 của chứng minh @thm:bmc-kolmogorov-chentsov không cần thay đổi. Tập $D$ đếm được và trù mật, quỹ đạo trên $D$ mở rộng lên $[0, 1]^d$, và với $\tau_n(t)$ là điểm $t$ làm tròn xuống trên $D_n$, ta có $X_{\tau_n(t)} \to X_t$ theo xác suất.
:::

Không gian tham số chỉ xuất hiện qua số $d$. Số $d$ lớn đòi hỏi các mômen bậc cao. Các quá trình Gauss có mọi mômen, và với chúng chỉ cần một cận cho phương sai của các số gia.

::: corollary cor:bmc-continuous-examples (Các quá trình Gauss liên tục) {lean="none: chứng minh dựa vào định lý Kolmogorov-Chentsov trên hình lập phương, mà Lean chưa có"}
1. Cho $(X_t)_{t \in [0, 1]^d}$ là một quá trình Gauss với kỳ vọng $0$, và giả sử $\mathbb{E}(X_t - X_s)^2 \le c \, \lvert t - s \rvert^{2H}$ với mọi $s, t$, với các hằng số $c > 0$ và $H \in (0, 1]$. Khi đó $X$ có một bản sửa đổi mà các quỹ đạo liên tục Hölder với mỗi bậc nhỏ hơn $H$.
2. Tấm Brown, tức quá trình Gauss trên $[0, 1]^d$ với kỳ vọng $0$ và hiệp phương sai $\prod_i \min(s_i, t_i)$, có một bản sửa đổi có các quỹ đạo liên tục Hölder với mỗi bậc nhỏ hơn $\frac12$.
3. Xét quá trình Ornstein-Uhlenbeck dừng, tức quá trình Gauss trên $[0, \infty)$ với kỳ vọng $0$ và hiệp phương sai $e^{-\lambda \lvert t - s \rvert}$, $\lambda > 0$. Quá trình này có một bản sửa đổi có các quỹ đạo liên tục Hölder trên mỗi $[0, T]$ với mỗi bậc nhỏ hơn $\frac12$.
4. Xét chuyển động Brown phân thứ với chỉ số $H \in (0, 1)$, tức quá trình Gauss trên $[0, \infty)$ với kỳ vọng $0$ và hiệp phương sai $\frac12 (s^{2H} + t^{2H} - \lvert t - s \rvert^{2H})$. Quá trình này có một bản sửa đổi có các quỹ đạo liên tục Hölder trên mỗi $[0, T]$ với mỗi bậc nhỏ hơn $H$.
:::

::: proof
1. Số gia $X_t - X_s$ có phân phối chuẩn với kỳ vọng $0$. Vậy theo @eq:bmc-double-factorial, với mỗi số nguyên $m \ge 1$,
$$ \mathbb{E} \lvert X_t - X_s \rvert^{2m} = (2m - 1)!! \, \big(\mathbb{E} (X_t - X_s)^2\big)^m \le (2m - 1)!! \, c^m \, \lvert t - s \rvert^{2mH} . $$ {#eq:bmc-gauss-moment}
Với $2mH > d$, đây là @eq:bmc-field-moment với $\alpha = 2m$ và $\beta = 2mH - d$. Định lý cho các bậc nhỏ hơn $\beta/\alpha = H - \frac{d}{2m}$, và số này dần tới $H$ khi $m \to \infty$. Các bản sửa đổi với các $m$ khác nhau đều liên tục, nên chúng không phân biệt được. Ngoài một tập có độ đo không, tất cả chúng trùng nhau, và ở đó ta có mọi bậc nhỏ hơn $H$. Trên tập có độ đo không đó, đặt quỹ đạo bằng $0$.

2. Cho $R_t = [0, t_1] \times \cdots \times [0, t_d]$, và cho $\lvert A \rvert$ là thể tích của $A$. Hiệp phương sai là $\lvert R_s \cap R_t \rvert = \int \mathbf{1}_{R_s} \mathbf{1}_{R_t}$, nên nó nửa xác định dương như trong @eq:brown-min-psd, và quá trình tồn tại theo @cor:kext-existence. Các số gia của nó thỏa mãn
$$ \mathbb{E} (X_t - X_s)^2 = \lvert R_t \rvert + \lvert R_s \rvert - 2 \lvert R_s \cap R_t \rvert = \lvert R_s \setminus R_t \rvert + \lvert R_t \setminus R_s \rvert \le \sum_{i=1}^d \lvert t_i - s_i \rvert \le \sqrt d \, \lvert t - s \rvert . $$ {#eq:bmc-sheet-increment}
Thật vậy, một điểm $u$ nằm trong một trong hai hộp mà không nằm trong hộp kia có một tọa độ $u_i$ nào đó nằm giữa $s_i$ và $t_i$. Lớp các điểm như vậy trong $[0, 1]^d$ có thể tích $\lvert t_i - s_i \rvert$. Vậy phần 1 áp dụng được với $H = \frac12$.

3. Phương sai của một số gia là $2 (1 - e^{-\lambda \lvert t - s \rvert}) \le 2 \lambda \lvert t - s \rvert$. Vậy như trong phần 1, điều kiện mômen @eq:bmc-moment đúng với $\alpha = 2m$ và $\beta = m - 1$, trên toàn bộ $[0, \infty)$. Khi đó @thm:bmc-kolmogorov-chentsov áp dụng được với mỗi $m \ge 2$, và ta kết hợp các $m$ như trong phần 1.

4. Phương sai của một số gia là $s^{2H} + t^{2H} - (s^{2H} + t^{2H} - \lvert t - s \rvert^{2H}) = \lvert t - s \rvert^{2H}$. Vậy @eq:bmc-moment đúng với $\alpha = 2m$ và $\beta = 2mH - 1$ với mỗi $m > \frac{1}{2H}$, và $\beta/\alpha = H - \frac{1}{2m} \to H$.
:::

Chương 9 của tập này định nghĩa các quá trình của phần 3 và 4 và chứng minh rằng các hiệp phương sai của chúng nửa xác định dương. Với chỉ số $H$ nhỏ, một mômen bậc thấp không giúp được gì. Với $H = 0.1$, cận phương sai có số mũ $0.2$, và chỉ từ $m = 6$ trở đi @eq:bmc-gauss-moment mới cho một số mũ lớn hơn $1$.

Với $d = 2$, tấm Brown là một mặt ngẫu nhiên, như trong @fig:bmc-sheet.

::: figure fig:bmc-sheet {fig=p4-bmc-sheet width=1.0}
Một tấm Brown mô phỏng $X_{(x, y)}$ trên $[0, 1]^2$ dưới dạng một mặt, với hạt giống numpy $5$, trên một lưới $32 \times 32$ ô. Mỗi ô có diện tích $a$ cộng một biến $N(0, a)$ độc lập vào mọi điểm nằm phía trên và bên phải nó. Mặt bằng $0$ dọc theo hai cạnh $x = 0$ và $y = 0$.
:::

::: example ex:bmc-sheet-sections (Các lát cắt của tấm Brown)
Cho $d = 2$, và cố định $x > 0$. Quá trình $y \mapsto X_{(x, y)}$ là quá trình Gauss với hiệp phương sai $x \min(y, y')$, nên $x^{-1/2} X_{(x, y)}$ là một chuyển động Brown theo $y$. Mỗi lát cắt của mặt song song với một trục là một quỹ đạo Brown đã co giãn. Theo @prop:bmc-not-holder, không thể cải thiện bậc $\frac12$ trong phần 2.
:::

::: check chk:bmc-fields
1. Một trường Gauss trên $[0, 1]^3$ có $\mathbb{E}(X_t - X_s)^2 \le \lvert t - s \rvert$. Từ mômen bậc chẵn nào trở đi thì @thm:bmc-chentsov-fields áp dụng được?
2. Hãy tìm $\operatorname{Var} X_{(1/2, 1/2)}$ và $\operatorname{Cov}(X_{(1/2, 1)}, X_{(1, 1/2)})$ cho tấm Brown trên $[0, 1]^2$.
3. Trong phép xâu chuỗi, vì sao $s_m$ và $t_m$ khác nhau nhiều nhất một bước ở mỗi tọa độ?
:::
