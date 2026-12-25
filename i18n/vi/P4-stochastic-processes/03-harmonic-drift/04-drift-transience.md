---
title: Tính tạm thời qua hàm thử
source: content/P4-stochastic-processes/03-harmonic-drift/04-drift-transience.md
source_hash: "363104c2"
translator: agent
reviewed_by: ""
---

Để chứng minh tính tạm thời bằng @thm:drift-recurrence-superharmonic, ta cần một hàm siêu điều hòa tại mọi trạng thái. Sẽ dễ hơn nếu chỉ kiểm tra một bất đẳng thức ở xa và bỏ qua một tập hữu hạn các trạng thái gần gốc. Mục này chứng tỏ rằng một tập hữu hạn không gây hại gì.

::: proposition prop:drift-transience-criterion (Tính tạm thời qua một hàm thử) {lean="none: chứng minh dựa vào hàm siêu điều hòa dọc theo một quỹ đạo, mà Lean chưa có"}
Cho $P$ tối giản. Xích này tạm thời khi và chỉ khi có một tập hữu hạn khác rỗng $F \subseteq S$ và một hàm bị chặn $f : S \to \mathbb{R}$ siêu điều hòa trên $S \setminus F$, với $f(x_0) < \min_F f$ tại một $x_0 \notin F$ nào đó.
:::

::: proof
Cho $F$, $f$ và $x_0$ như trên, và giả sử $P$ hồi quy. Cho $|f| \le M$ và $V = f + M \ge 0$. Theo tính hồi quy, $\tau_F < \infty$ hầu chắc chắn dưới $\mathbb{P}_{x_0}$. Vậy @eq:drift-stopped cho
$$ \min_F V \le \mathbb{E}_{x_0}\big[V(X_{\tau_F})\big] \le V(x_0) < \min_F V , $$
một mâu thuẫn.

Ngược lại, cho $P$ tạm thời. Cố định một trạng thái $a$, và đặt $F = \{a\}$ và $f(x) = \mathbb{P}_x(\tau_a < \infty)$. Hàm $f$ này bị chặn và điều hòa ngoài $a$, với $f(a) = 1$. Nếu $f = 1$ thì $\mathbb{P}_a(\tau_a^+ < \infty) = Pf(a) = 1$, và $a$ hồi quy. Vậy $f(x_0) < 1$ tại một $x_0 \ne a$ nào đó.
:::

Với $f \ge 0$, bất đẳng thức @eq:drift-stopped cho nhiều hơn, một cận cho xác suất đi đến $F$ từ một trạng thái bất kỳ:
$$ \mathbb{P}_x(\tau_F < \infty) \le \frac{f(x)}{\min_F f} . $$ {#eq:drift-escape}

## Bước ngẫu nhiên trong không gian

P1 đã chứng minh rằng bước ngẫu nhiên đơn giản trên $\mathbb{Z}^3$ là tạm thời, bằng các cận cho số đường đi với mỗi độ dài (@thm:polya-recurrence). Trong @fig:drift-zd, tỉ lệ các bước ngẫu nhiên mô phỏng đã quay lại $0$ chững lại khi $d = 3$. Một hàm thử chứng minh điều này mà không cần đếm, và cho mọi số chiều $d \ge 3$ cùng một lúc.

::: figure fig:drift-zd {fig=p4-drift-zd width=1.0}
Tỉ lệ trong $20\,000$ bước ngẫu nhiên đơn giản trên $\mathbb{Z}^d$ từ $0$ đã quay lại $0$ tính đến thời điểm $n$, với $d = 1$, $2$ và $3$, từ hạt giống numpy $11$. Tại $n = 10^4$, các tỉ lệ là $0.99$, $0.74$ và $0.34$. Đường nét đứt là xác suất quay lại $0.3405$ trong không gian (P1, Mục 12.5).
:::

Hàm đó từ đâu ra? Với bước ngẫu nhiên trên $\mathbb{Z}^d$,
$$ Pf(x) - f(x) = \frac{1}{2d} \sum_{i=1}^{d} \big( f(x + e_i) + f(x - e_i) - 2 f(x) \big) , $$ {#eq:drift-discrete-laplacian}
trong đó $e_1, \ldots, e_d$ là các vectơ đơn vị. Mỗi số hạng là một sai phân cấp hai, gần với $\partial_i^2 f(x)$ khi $f$ thay đổi chậm. Vậy $Pf - f$ gần với $\frac{1}{2d}$ lần toán tử Laplace của $f$. Với $g(z) = |z|^{-\alpha}$ trên $\mathbb{R}^d \setminus \{0\}$ ta có
$$ \partial_i^2 g(z) = -\alpha |z|^{-\alpha - 2} + \alpha (\alpha + 2) z_i^2 |z|^{-\alpha - 4} , \qquad \sum_{i=1}^{d} \partial_i^2 g(z) = \alpha (\alpha + 2 - d) |z|^{-\alpha - 2} . $$ {#eq:drift-power-laplacian}
Với $0 < \alpha < d - 2$, tổng này âm, và còn chỗ cho sai số của phép xấp xỉ.

::: proposition prop:drift-zd (Bước ngẫu nhiên đơn giản trên lưới) {lean="none: chứng minh cần một ước lượng Taylor của một lũy thừa của chuẩn dọc theo bước ngẫu nhiên đơn giản trên lưới, một ước lượng dài mà Lean chưa có"}
Cho $d \ge 3$ và $0 < \alpha < d - 2$, chẳng hạn $\alpha = (d - 2)/2$. Đặt $f(x) = |x|^{-\alpha}$ với $x \in \mathbb{Z}^d$, $x \ne 0$, và $f(0) = 1$. Có một số $R$ sao cho $f$ siêu điều hòa trên $\{x : |x| \ge R\}$ đối với bước ngẫu nhiên đơn giản. Nói riêng, bước ngẫu nhiên này là tạm thời.
:::

::: proof
Cho $|x| \ge 2$ và cố định $i$. Các điểm $x + te_i$ với $|t| \le 1$ thỏa mãn $|x + te_i| \ge |x| - 1 \ge |x|/2$. Đặt $\phi(t) = g(x + te_i) + g(x - te_i)$. Khi đó $\phi'(0) = 0$, nên công thức Taylor cho một $\theta \in (0, 1)$ với
$$ f(x + e_i) + f(x - e_i) - 2 f(x) = \phi(1) - \phi(0) = \tfrac12 \phi''(\theta) = \tfrac12 \big( \partial_i^2 g(x + \theta e_i) + \partial_i^2 g(x - \theta e_i) \big) . $$
Các đạo hàm cấp ba của $g$ liên tục ngoài $0$ và thuần nhất bậc $-\alpha - 3$. Vậy giá trị tuyệt đối của chúng không vượt quá $C |z|^{-\alpha - 3}$, trong đó $C$ là giá trị tuyệt đối lớn nhất của chúng trên mặt cầu đơn vị. Theo định lý giá trị trung bình, vế phải khác $\partial_i^2 g(x)$ không quá $C (|x|/2)^{-\alpha - 3}$. Ta lấy tổng theo $i$ và dùng @eq:drift-power-laplacian:
$$ Pf(x) - f(x) = \frac{1}{2d} \Big( \alpha (\alpha + 2 - d) |x|^{-\alpha - 2} + \varepsilon(x) \Big) , \qquad |\varepsilon(x)| \le d \, C \, 2^{\alpha + 3} |x|^{-\alpha - 3} . $$
Số hạng thứ nhất âm, và tỉ số $|\varepsilon(x)| / |x|^{-\alpha - 2}$ tiến đến $0$ khi $|x| \to \infty$. Vậy $Pf(x) < f(x)$ khi $|x| \ge R$ với một $R \ge 2$ đủ lớn.

Đặt $F = \{x \in \mathbb{Z}^d : |x| < R\}$. Tập này hữu hạn và chứa $0$. Ta có $0 < f \le 1$, và $\min_F f \ge R^{-\alpha} > 0$. Vì $f(x) \to 0$ khi $|x| \to \infty$, có một $x_0 \notin F$ với $f(x_0) < \min_F f$. Theo @prop:drift-transience-criterion, bước ngẫu nhiên là tạm thời.
:::

Giá trị $f(0) = 1$ là một lựa chọn. Nó chỉ thay đổi độ trôi tại $0$ và tại $2d$ điểm lân cận của nó, và các điểm này nằm trong $F$. Với $d = 3$ và $\alpha = \frac12$, hàm Go `Drift` của Mục 3.5 cho thấy $Pf < f$ tại mỗi điểm với $|x_i| \le 40$, trừ tại $0$ và tại sáu điểm $\pm 2 e_i$. Tại $0$ ta có $Pf = f$, và tại $\pm 2 e_i$ hiệu $Pf - f$ xấp xỉ $0.0016$ (@fig:drift-test-function).

::: figure fig:drift-test-function {fig=p4-drift-test-function width=1.0 panels=2}
Các hàm thử cho bước ngẫu nhiên trên $\mathbb{Z}^3$. (a) Hàm $|x|^{-1/2}$ với $f(0) = 1$, trên các điểm $(x_1, x_2, 0)$. Nó siêu điều hòa trừ tại các điểm $\pm 2 e_i$, và các chấm đánh dấu $0$ và ba trong số các điểm đó. (b) Với $|x|^{-1}$, dấu của $Pf - f$ thay đổi từ vùng này sang vùng khác: một chấm đặc ở nơi nó dương, một vòng tròn rỗng ở nơi nó âm, và một vòng tròn rỗng ở tâm, nơi nó bằng $0$.
:::

::: pitfall pit:drift-critical-power (Lũy thừa điều hòa)
Hàm $|z|^{2 - d}$ điều hòa trên $\mathbb{R}^d \setminus \{0\}$, và nó trông như lựa chọn tự nhiên. Nhưng với $\alpha = d - 2$, số hạng chính trong chứng minh bằng $0$, và dấu của $Pf - f$ là dấu của sai số. Với $d = 3$, hiệu này xấp xỉ $0.00058$ tại $(4, 0, 0)$ và $-0.00074$ tại $(2, 2, 2)$. Trên trục tọa độ, nó dương tại mọi $n \ge 2$, vì
$$ \frac{1}{n + 1} + \frac{1}{n - 1} + \frac{4}{\sqrt{n^2 + 1}} \ge \frac2n \Big( 1 + \frac{1}{n^2} + \frac{1}{n^4} \Big) + \frac4n \Big( 1 - \frac{1}{2 n^2} \Big) > \frac6n . $$
Vậy $|x|^{-1}$ không siêu điều hòa ngoài bất kỳ tập hữu hạn nào (@fig:drift-test-function (b)), và chứng minh cần $\alpha < d - 2$.
:::

::: check chk:drift-transience
1. Bước ngẫu nhiên trên $\mathbb{N}$ với $p = 0.6$ là tạm thời. Hãy cho một tập $F$ và một hàm $f$ dùng được trong @prop:drift-transience-criterion.
2. Chứng minh của @prop:drift-zd thất bại ở đâu khi $d = 2$?
3. Vì sao điều kiện $f(x_0) < \min_F f$ phải có trong @prop:drift-transience-criterion?
:::
