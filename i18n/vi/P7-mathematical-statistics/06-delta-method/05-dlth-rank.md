---
title: "Thống kê hạng"
source: content/P7-mathematical-statistics/06-delta-method/05-dlth-rank.md
source_hash: "810b722b"
translator: agent
reviewed_by: ""
---

Các hạng phụ thuộc lẫn nhau, vì tổng của chúng cố định. Nhưng khi các phân phối bằng nhau, một thống kê của các hạng gần như là một tổng của các số hạng độc lập.

## Thống kê hạng tuyến tính

Cho $X_1, \ldots, X_n$ độc lập có cùng một hàm phân phối liên tục $F$, và gọi $R_i$ là hạng của $X_i$. Với xác suất $1$, không có giá trị bằng nhau. Cho $c_i$ và $a(i)$ là các số cố định có thể phụ thuộc vào $n$; các số $a(i)$ là các *điểm số* (score). Khi đó $T_n = \sum_i c_i \, a(R_i)$ là một **thống kê hạng tuyến tính**. Với hai mẫu, đặt $c_i = 1$ cho mẫu thứ hai và $c_i = 0$ cho mẫu thứ nhất. Khi đó $a(i) = i$ cho [[rank-sum-test|tổng hạng]] của Wilcoxon.

Các biến $U_i = F(X_i)$ có phân phối đều trên $(0, 1)$ và có cùng các hạng đó. Gọi $U_{(1)} < \cdots < U_{(n)}$ là các giá trị đã sắp xếp. Ta lấy các điểm số từ một hàm $\varphi$ trên $(0, 1)$.

::: theorem thm:dlth-rank (Thống kê hạng tuyến tính khi các phân phối bằng nhau) {lean="none: không có trong Mathlib"}
Cho $\varphi$ bình phương khả tích trên $(0, 1)$ và không phải là hằng số hầu khắp nơi, với kỳ vọng $\bar\varphi$ và phương sai $\sigma_\varphi^2$ dưới phân phối đều. Gọi $\bar c$ là trung bình của các $c_i$, đặt $C_n^2 = \sum_i (c_i - \bar c)^2 > 0$, và giả sử
$$ \max_i \, (c_i - \bar c)^2 / C_n^2 \to 0 . $$ {#eq:dlth-noether}
Với các điểm số $a(i) = E \varphi(U_{(i)})$, ta có $E T_n = n \bar c \, \bar\varphi$ và
$$ \frac{T_n - E T_n}{C_n} = \frac{1}{C_n} \sum_{i=1}^n (c_i - \bar c) \, \varphi(U_i) + o_P(1) \Rightarrow N(0, \sigma_\varphi^2) . $$ {#eq:dlth-rank}
Các hệ thức @eq:dlth-rank cũng đúng với các điểm số $\varphi \big( \frac{i}{n + 1} \big)$ nếu $\varphi$ liên tục trên $[0, 1]$ hoặc đơn điệu.
:::

::: proof
Đặt $d_i = c_i - \bar c$, nên $\sum_i d_i = 0$. Với các điểm số $b$ tùy ý, tổng $\sum_i b(R_i)$ là cố định, nên $T_n - E T_n = \sum_i d_i \, b(R_i)$ đối với thống kê có các điểm số này. Với $b = a$, tổng của mọi điểm số là $E \sum_i \varphi(U_i) = n \bar\varphi$, và từ đó suy ra $E T_n$.

*Một cận.* Đặt $D_i = \varphi(U_i) - b(R_i)$. Phân phối của $(D_1, \ldots, D_n)$ không đổi khi ta hoán vị các chỉ số. Tổng của $d_i d_j$ trên $i \ne j$ là $-C_n^2$, và $E(\sum_i D_i)^2 \ge 0$ cho $- E D_1 D_2 \le E D_1^2/(n - 1)$. Vậy $E (\sum_i d_i D_i)^2 = C_n^2 \, (E D_1^2 - E D_1 D_2) \le \frac{n}{n - 1} C_n^2 \, E D_1^2$. Ta còn phải chỉ ra rằng $E D_1^2 \to 0$ với các điểm số của định lý.

*Các điểm số $a$.* Do tính đối xứng, các giá trị đã sắp xếp độc lập với các hạng. Vậy $a(R_1) = E(\varphi(U_1) \mid R_1, \ldots, R_n)$, và đây là xấp xỉ tốt nhất của $\varphi(U_1)$ bằng một hàm của các hạng. Cho $\varepsilon > 0$ và cho $\psi$ liên tục trên $[0, 1]$ với $\int_0^1 (\varphi - \psi)^2 < \varepsilon$ (@thm:lsp-dense). Với $V = \frac{R_1}{n + 1}$, ta được $E D_1^2 \le E(\varphi(U_1) - \psi(V))^2 \le 2 \varepsilon + 2 E(\psi(U_1) - \psi(V))^2$. Khi biết $R_1 = i$, biến $U_1 = U_{(i)}$ có kỳ vọng $\frac{i}{n + 1}$ và có phương sai không vượt quá $\frac{1}{4(n + 2)}$. Vì $\psi$ bị chặn và liên tục đều, kỳ vọng cuối cùng tiến tới $0$. Điều này đúng với mỗi $\varepsilon$.

*Các điểm số $\varphi(\frac{i}{n+1})$.* Nếu $\varphi$ liên tục trên $[0, 1]$, lấy $\psi = \varphi$. Bây giờ cho $\varphi$ không giảm; với $\varphi$ không tăng, ta dùng $-\varphi$. Với một hàm $g$, gọi $M_i(g)$ là trung bình của $g$ trên khoảng từ $\frac{i - 1}{n + 1}$ đến $\frac{i}{n + 1}$. Khi đó $M_i(\varphi) \le \varphi(\frac{i}{n + 1}) \le M_{i+1}(\varphi)$ với $1 \le i \le n$. Vậy chỉ cần chỉ ra rằng $E D_1^2 \to 0$ với các điểm số $M_i(\varphi)$ và với các điểm số $M_{i+1}(\varphi)$. Với hàm liên tục $\psi$, điều này đúng như trên. Việc chuyển từ $\psi$ sang $\varphi$ chỉ thêm một sai số nhỏ, vì $\frac1n \sum_i M_i(\varphi - \psi)^2 \le \frac{n + 1}{n} \varepsilon$ khi lấy tổng trên $1 \le i \le n + 1$.

*Giới hạn.* Đặt $Y_i = (\varphi(U_i) - \bar\varphi)/\sigma_\varphi$. Các biến $d_i Y_i/C_n$ độc lập, và tổng các phương sai của chúng là $1$. Đặt $m_n = \max_i \lvert d_i \rvert / C_n$. Tổng Lindeberg không vượt quá $E \, Y_1^2 \mathbf{1}\{ m_n \lvert Y_1 \rvert > \varepsilon \}$. Cận này tiến tới $0$ vì $m_n \to 0$. Vậy ta áp dụng được @thm:lind-lindeberg-feller.
:::

::: example ex:dlth-two-scores (Hai loại điểm số cho hai mẫu)
Cho hai mẫu có cỡ $m$ và $n$, và đặt $N = m + n$. Khi đó $C_N^2 = mn/N$, và giá trị lớn nhất trong @eq:dlth-noether không vượt quá $1/\min(m, n)$. Vậy chỉ cần cả hai cỡ mẫu tiến tới vô cùng.

*Wilcoxon.* Đặt $\varphi(u) = u$, nên $\sigma_\varphi^2 = \frac1{12}$. Định lý cho phương sai $\frac{mn}{12N}$ đối với tổng hạng chia cho $N + 1$. Giá trị chính xác là $\frac{mn}{12(N + 1)}$ (@prop:perm-rank-sum-moments).

*Điểm số chuẩn.* Đặt $\varphi = \Phi^{-1}$, nên $\sigma_\varphi^2 = 1$. Hàm này đơn điệu và bình phương khả tích. Vậy tổng của $\Phi^{-1}(\frac{R_j}{N + 1})$ trên mẫu thứ hai, chia cho $\sqrt{mn/N}$, có phân phối giới hạn $N(0, 1)$.
:::

## Thống kê Wilcoxon với hai phân phối bất kỳ

Dưới hai phân phối khác nhau, các hạng mất tính đối xứng, nhưng phép chiếu vẫn dùng được. Cho $X_1, \ldots, X_m$ có phân phối $P$ và $Y_1, \ldots, Y_n$ có phân phối $Q$, tất cả độc lập. Có thể có các giá trị bằng nhau. Đặt $k(x, y)$ bằng $1$ khi $x < y$, bằng $\frac12$ khi $x = y$ và bằng $0$ khi $x > y$. Đặt $\theta = E \, k(X_1, Y_1)$, và gọi $\hat\theta$ là trung bình của $mn$ số $k(X_i, Y_j)$. Khi không có giá trị bằng nhau, $mn \hat\theta$ là thống kê Mann-Whitney (@prop:perm-u-pairs). Đặt $P^\circ(y) = E \, k(X_1, y)$ và $Q^\circ(x) = E \, k(Y_1, x)$. Với các phân phối liên tục, đây là hai hàm phân phối.

::: proposition prop:dlth-wilcoxon-projection (Hình chiếu của thống kê Wilcoxon) {lean="none: không có trong Mathlib"}
1. Với hai phân phối bất kỳ,
$$ \begin{aligned} \hat\theta - \theta &= \frac1n \sum_{j=1}^n \big( P^\circ(Y_j) - \theta \big) \\ &\quad - \frac1m \sum_{i=1}^m \big( Q^\circ(X_i) - (1 - \theta) \big) + \rho_{mn} , \end{aligned} $$ {#eq:dlth-wilcoxon}
trong đó $E \rho_{mn} = 0$ và $E \rho_{mn}^2 \le \frac{1}{4mn}$.
2. Cho $N = m + n \to \infty$ với $m/N \to \lambda \in (0, 1)$. Khi đó
$$ \sqrt N \, (\hat\theta - \theta) \Rightarrow N \Big( 0, \, \frac{\operatorname{Var} Q^\circ(X_1)}{\lambda} + \frac{\operatorname{Var} P^\circ(Y_1)}{1 - \lambda} \Big) . $$
3. Phương sai này bằng $0$ chỉ khi $\hat\theta$ hầu chắc chắn là hằng số: $X_1 < Y_1$ hầu chắc chắn, hoặc $X_1 > Y_1$ hầu chắc chắn, hoặc cả hai phân phối là cùng một khối lượng điểm.
:::

::: proof
1. Ta có $k(x, y) + k(y, x) = 1$, nên $E(k(X_1, Y_1) \mid X_1) = 1 - Q^\circ(X_1)$. Tổng trong @eq:dlth-wilcoxon là $\hat T - \theta$ với $\hat T$ là hình chiếu của $\hat\theta$. Phần còn lại $\rho_{mn}$ là trung bình của $mn$ biến $w(X_i, Y_j)$ với $w(x, y) = k(x, y) - P^\circ(y) + Q^\circ(x) - 1 + \theta$. Ở đây $E(w \mid X_i) = 0 = E(w \mid Y_j)$, nên hai số hạng khác nhau có hiệp phương sai $0$. Theo @eq:dlth-pythagoras áp dụng cho $k(X_1, Y_1) \in [0, 1]$, phương sai của $w(X_1, Y_1)$ không vượt quá $\operatorname{Var} k(X_1, Y_1) \le \frac14$.
2. Ta có $N E \rho_{mn}^2 \to 0$. Hai tổng độc lập, và định lý giới hạn trung tâm đúng với mỗi tổng.
3. Giả sử cả hai phương sai bằng $0$, nên $P^\circ(Y_1) = \theta$ và $Q^\circ(X_1) = 1 - \theta$ hầu chắc chắn. Với $\theta = 0$ hoặc $\theta = 1$, ta có hai trường hợp đầu. Cho $0 < \theta < 1$, và gọi $A$ là tập mọi $x$ với $Q^\circ(x) = 1 - \theta$, nên $P(A) = 1$. Nếu $x < x'$ thuộc $A$, thì $Q([x, x']) = 0$. Giả sử $A$ có hai điểm. Khi đó $Y_1$ hầu chắc chắn nhỏ hơn mọi điểm của $A$ hoặc lớn hơn mọi điểm của $A$. Vậy $P^\circ(Y_1)$ là $0$ hoặc $1$, mâu thuẫn với $P^\circ(Y_1) = \theta$. Do đó $P$ là một khối lượng điểm, và do tính đối xứng, $Q$ cũng là một khối lượng điểm. Bây giờ $0 < \theta < 1$ cho thấy hai điểm này trùng nhau.
:::

Với hai phân phối liên tục bằng nhau, cả hai phương sai là $\frac{1}{12}$, và giới hạn có phương sai $\frac{1}{12 \lambda (1 - \lambda)}$, như trong @thm:dlth-rank. Với hai phân phối không bằng nhau, phương sai này có thể là một số khác. Vậy một kiểm định của $\theta = \frac12$ phải ước lượng cả hai phương sai.

::: check chk:dlth-rank
1. Tính $C_N^2$ với các hệ số $0$ ($m$ lần) và $1$ ($n$ lần).
2. Cho $c_1 = 1$ và $c_i = 0$ với mọi chỉ số $i$ còn lại. Với $a(i) = i/(n + 1)$, thống kê $T_n$ có phân phối nào? Điều kiện nào không đúng?
3. Với dữ liệu nhận các giá trị $0$ và $1$, đại lượng $\rho_{mn}$ lớn bao nhiêu? Dùng $k(x, y) = \frac12 (1 + y - x)$.
:::
